"""Pull a Splash One and Done contest: final standings and every entry's pick and score, week by week.

Run on Jon's own computer (Splash blocks cloud computers). Nothing to install.
  python splash_pull.py [contest id or URL]
Uses SPLASH_TOKEN if it is set, otherwise asks. The token is never saved.
Writes one file, splash_<first 8 of id>.json.gz. Stopped halfway? Run it again and it carries on.
Takes about 10 to 20 minutes for 5,500 entries and 31 events.
"""
import getpass, gzip, json, os, re, sys, time, urllib.error, urllib.request

CONTEST = '9cc72a54-6906-48b0-b5e9-5b4e6bcc917f'          # RickRunGood 2026
API = os.environ.get('SPLASH_API', 'https://api.splashsports.com')
PRIVATE = re.compile(r'e-?mail|phone|address|birth|token|password|first_?name|last_?name', re.I)


DROP = {'id', 'contestId', 'createdAt', 'avatarUrl', 'handle', 'autoPayoutFailedAt', 'readyForPayout', 'paidOutAt', 'payoutFormat'}


def clean(o):
    """Drop private fields before anything is written."""
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items() if not PRIVATE.search(k)}
    return [clean(x) for x in o] if isinstance(o, list) else o


def call(path, token, body=None):
    """(answer, None), or (None, what went wrong)."""
    head = {'accept': 'application/json', 'authorization': 'Bearer ' + token, 'content-type': 'application/json',
            'origin': 'https://app.splashsports.com', 'referer': 'https://app.splashsports.com/',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
            'x-app-platform': 'web', 'x-app-version': '1.259.2'}
    for wait in (1, 3, 8, 0):
        time.sleep(.25)
        try:
            r = urllib.request.Request(API + path, json.dumps(body).encode() if body else None, head)
            with urllib.request.urlopen(r, timeout=60) as f:
                return clean(json.load(f)), None
        except urllib.error.HTTPError as e:
            err = 'HTTP %d: %s' % (e.code, e.read()[:200].decode('utf-8', 'replace'))
            if e.code == 401:
                sys.exit('Your token has expired. Get a fresh one and run this again; it carries on where it stopped.')
            if e.code == 403:
                sys.exit('Splash refused (403). Turn off any VPN and run this again.')
            if e.code not in (429, 502, 503, 504):
                return None, err
        except (urllib.error.URLError, TimeoutError, ValueError) as e:
            err = str(e)
        time.sleep(wait)
    return None, err


def lists(o):
    if isinstance(o, list):
        if o and all(isinstance(x, dict) for x in o):
            yield o
        for x in o:
            yield from lists(x)
    elif isinstance(o, dict):
        for v in o.values():
            yield from lists(v)


def eid(r):
    return r.get('entryId') or r.get('id')


def rows(o):
    """The entry list in a standings page."""
    ok = [x for x in lists(o) if all('entryId' in r or ('id' in r and ('entryName' in r or 'username' in r)) for r in x)]
    return max(ok, key=len, default=[])


def has_pick(r):
    return any('pick' in k.lower() and v not in (None, [], {}) and not isinstance(v, (bool, int)) for k, v in r.items())


def slates(o):
    ok = [x for x in lists(o) if all('id' in r and 'start_date' in r for r in x)]
    return sorted(max(ok, key=len, default=[]), key=lambda r: str(r['start_date']))


def main():
    m = re.search(r'[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}', sys.argv[1] if len(sys.argv) > 1 else CONTEST)
    if not m:
        sys.exit('That does not hold a contest id.')
    c = m.group(0)
    token = os.environ.get('SPLASH_TOKEN', '').strip() or getpass.getpass('Splash token (it will not show): ').strip()
    token = re.sub(r'^bearer\s+', '', token, flags=re.I)
    if token.count('.') != 2:
        sys.exit('That does not look like a full token.')
    part = 'splash_%s_parts' % c[:8]
    os.makedirs(part, exist_ok=True)

    def step(name, path, body=None):
        f = os.path.join(part, name + '.json')
        if os.path.exists(f):
            return json.load(open(f, encoding='utf-8')), None
        got, err = call(path, token, body)
        if err is None:
            with open(f + '.tmp', 'w', encoding='utf-8') as h:
                json.dump(got, h)
            os.replace(f + '.tmp', f)
        return got, err

    info, err = step('contest', '/contests-service/api/contests/' + c)
    if err:
        sys.exit('Could not read the contest: ' + err)
    sl = [x for x in slates(info) if x.get('status') in (None, 'SETTLED') or x.get('allGamesDecided')]
    print('Contest found, %d finished events.' % len(sl))

    def board(name, sid, extra, label):
        """Every row of one standings list, and what went wrong if it stopped early."""
        got, off = {}, 0
        while True:
            page, err = step('%s_%06d' % (name, off), '/leaderboards-service/api/contests/%s/slates/%s?limit=150&offset=%d%s&followingOnly=false' % (c, sid, off, extra))
            if err:
                return got, err
            r, before = rows(page), len(got)
            got.update((eid(x), {k: v for k, v in x.items() if k not in DROP}) for x in r)
            print('\r  %s: %d entries   ' % (label, len(got)), end='', flush=True)
            if len(r) < 150 or len(got) == before:
                return got, None
            off += 150

    notes, weeks = [], {}
    final, err = board('event_%s' % sl[-1]['id'][:8], sl[-1]['id'], '', 'final standings')
    print()
    if err:
        notes.append('final standings: ' + err)
    for n, x in enumerate(sl, 1):
        label = '%d of %d, %s' % (n, len(sl), x.get('name'))
        got, err = board('week_%s' % x['id'][:8], x['id'], '&picksSlateId=%s&leaderboardType=SLATE' % x['id'], label)
        print()
        weeks[x['id']] = list(got.values())
        if err:
            notes.append('%s: %s' % (label, err))
        if n == 1 and not any(has_pick(r) for r in got.values()):
            notes.append('no golfers in the first event; its first row was %s' % str(next(iter(got.values()), None))[:600])
            break

    total, golfers = {}, 0
    for w in weeks.values():
        for r in w:
            total[eid(r)] = total.get(eid(r), 0) + (r.get('score') or 0)
            golfers += has_pick(r)
    match = sum(abs(total.get(k, 0) - (r.get('score') or 0)) < 1 for k, r in final.items())
    out = 'splash_%s.json.gz' % c[:8]
    with gzip.open(out, 'wt', encoding='utf-8') as f:
        json.dump(dict(contest=info, entries=list(final.values()), weeks=weeks, notes=notes), f)
    full = final and len(weeks) == len(sl) and match == len(final) and not notes
    print('%s: %d entries, %d golfer picks found.' % ('DONE' if full else 'PARTLY DONE', len(final), golfers))
    print('Weekly scores add up to the final score for %d of %d entries.' % (match, len(final)))
    for n in notes:
        print('  note:', n[:700])
    print('Send Claude this file either way: %s (%.1f MB)' % (os.path.abspath(out), os.path.getsize(out) / 1e6))


if __name__ == '__main__':
    main()
