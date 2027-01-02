"""Pull a Splash One and Done contest: standings and every entry's picks.

Run on Jon's own computer (Splash blocks cloud computers). Nothing to install.
  python splash_pull.py [contest id or URL]
Uses SPLASH_TOKEN if it is set, otherwise asks. The token is never saved.
Writes one file, splash_<first 8 of id>.json.gz. Stopped halfway? Run it again and it carries on.

The addresses are the ones the survivor tool uses. Standings work. The picks address does not:
it answers for golf with no golfers in it, so the right one is still needed.
"""
import getpass, gzip, json, os, re, sys, time, urllib.error, urllib.request

CONTEST = '9cc72a54-6906-48b0-b5e9-5b4e6bcc917f'          # RickRunGood 2026
API = os.environ.get('SPLASH_API', 'https://api.splashsports.com')
PRIVATE = re.compile(r'e-?mail|phone|address|birth|token|password|first_?name|last_?name', re.I)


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

    notes = []
    info, err = step('contest', '/contests-service/api/contests/' + c)
    if err:
        sys.exit('Could not read the contest: ' + err)
    sl = slates(info)
    print('Contest found, %d events listed.' % len(sl))

    base = '/leaderboards-service/api/contests/' + c
    tries = [('overall', base)] + [('event_%s' % s['id'][:8], base + '/slates/' + s['id']) for s in sl[-2:][::-1]]
    entries, used = {}, None
    for name, path in tries:
        off = 0
        while True:
            page, err = step('%s_%06d' % (name, off), '%s?limit=150&offset=%d&followingOnly=false' % (path, off))
            if err:
                notes.append('%s at %d: %s' % (name, off, err))
                break
            got, before = rows(page), len(entries)
            if off == 0 and not got:
                notes.append('%s: no entries in the answer, which had %s' % (name, str(page)[:300]))
            for r in got:
                entries[eid(r)] = r
            print('\r  standings: %d entries' % len(entries), end='', flush=True)
            if len(got) < 150 or len(entries) == before:
                break
            off += 150
        if entries:
            used = name
            break
    print()
    short = err
    if short:
        print('The standings stopped early: %s' % short)

    ids, picks = list(entries), {}
    for i in range(0, len(ids), 100):
        want = ids[i:i + 100]
        got, err = step('picks_%05d' % (i // 100), '/contests-service/api/team-picks', {'entryIds': want})
        found = (got.get('teams') if isinstance(got, dict) and isinstance(got.get('teams'), dict) else got) if not err else None
        hit = {k: v for k, v in found.items() if k in entries} if isinstance(found, dict) else {}
        if not hit:
            notes.append('picks batch %d: %s' % (i // 100, err or 'no entries in the answer, which had ' + str(got)[:300]))
            break
        picks.update(hit)
        print('\r  picks: %d of %d entries' % (len(picks), len(ids)), end='', flush=True)
    print()

    out = 'splash_%s.json.gz' % c[:8]
    with gzip.open(out, 'wt', encoding='utf-8') as f:
        json.dump(dict(contest=info, standings_from=used, entries=list(entries.values()), picks=picks, notes=notes), f)
    golfers = sum(1 for p in picks.values() if p.get('picks') or any(x.get('picks') for x in p.get('slates', {}).values()))
    full = entries and golfers == len(entries) and not short
    print('%s: %d entries, golfers found for %d.' % ('DONE' if full else 'PARTLY DONE', len(entries), golfers))
    for n in notes:
        print('  note:', n[:250])
    print('Send Claude this file either way:', os.path.abspath(out))


if __name__ == '__main__':
    main()
