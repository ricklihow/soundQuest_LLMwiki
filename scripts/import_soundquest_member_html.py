"""Import user-saved authenticated HTML without reading browser profiles or cookies."""
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
import json,re,shutil
import build_chord_advanced as b
ROOT=b.ROOT
def normalized(url):
 p=urlsplit(url);return p.netloc.lower(),re.sub('/+','/',p.path).rstrip('/')
def missing_unlinked(soup):
 return sum('not-for-guest' in (x.get('data-src') or x.get('src','')) and not x.find_parent('a',href=True) for x in soup.select('article .post-content img'))
def main():
 gaps=b.read(b.REPORTS/'chord-member-media-gaps.json',{})
 expected={p['html_filename']:p for p in gaps.get('pages',[])}
 if not expected:
  print('No pending member pages; existing import provenance is retained.');return
 imported=[];waiting=[]
 for name,p in expected.items():
  incoming=ROOT/'_imports/soundquest-member'/name
  if not incoming.exists():waiting.append(name);continue
  content=incoming.read_text(encoding='utf-8-sig');soup=BeautifulSoup(content,'html.parser')
  if soup.select_one('article .post-content') is None:raise ValueError(f'{name}: missing article content')
  canonical=soup.select_one('link[rel="canonical"][href]')
  if canonical is None or normalized(canonical['href'])!=normalized(p['url']):raise ValueError(f'{name}: canonical URL does not match requested page')
  target=ROOT/next(r['source_html'] for r in gaps['rows'] if r['source_url']==p['url'])
  old=BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser')
  before=missing_unlinked(old);after=missing_unlinked(soup)
  if after>=before:raise ValueError(f'{name}: member placeholders were not reduced ({before} -> {after}); save the logged-in page as HTML only')
  backup=ROOT/'_sources/chord-advanced/guest-before-member'/target.relative_to(ROOT/'_sources')
  backup.parent.mkdir(parents=True,exist_ok=True)
  if not backup.exists():shutil.copy2(target,backup)
  temp=target.with_suffix('.member.tmp');temp.write_text(content,encoding='utf-8');temp.replace(target)
  unit_id=p['unit_id'];item=next(i for i in b.all_items() if i['id']==unit_id)
  report=b.REPORTS/f'{item["section"]}-{item["unit"]:02d}-capture.json';cap=b.read(report,{})
  cap['advanced_pipeline_version']=0;cap['authenticated_html_imported']=True;b.save(report,cap)
  imported.append({'unit_id':unit_id,'page':p['page'],'before':before,'after':after,'source_html':target.relative_to(ROOT).as_posix()})
 b.save(b.REPORTS/'soundquest-member-html-import.json',{'imported':imported,'waiting':waiting})
 print(json.dumps({'imported_pages':len(imported),'remaining_pages':len(waiting),'imported':imported},ensure_ascii=False,indent=2))
 if imported:print('Next: python scripts/build_chord_advanced.py, then audit_chord_member_gaps.py and verify_chord.py --advanced ...')
if __name__=='__main__':main()
