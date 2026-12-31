import glob,os,csv,openpyxl,pickle,unicodedata,re
def nm(s):
    s=unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode().lower(); s=re.sub(r'[^a-z ]','',s.replace('-',' ')); return ' '.join(s.split())
