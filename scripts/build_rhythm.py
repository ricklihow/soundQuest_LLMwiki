"""Capture all 13 rhythm lessons, retaining full text, pagination and media."""
from pathlib import Path
from urllib.parse import urljoin,urlsplit,quote
from datetime import datetime,timezone
from bs4 import BeautifulSoup
import json,re,os,hashlib,sys,traceback
import build_intro as c
from build_chord_advanced import extras
ROOT=c.ROOT;SOURCE=ROOT/'_sources/rhythm';R=ROOT/'_reports';INDEX=ROOT/'05-節奏篇/00-節奏篇目錄.md'
GROUPS=[(1,8,'01-節奏基礎','I章：リズムの基本'),(9,13,'02-節奏進階','II章：リズムの発展')]
URL='https://soundquest.jp/category-archive-rhythm/'
def read(p,default=None):return json.loads(p.read_text(encoding='utf-8')) if p.exists() else default
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def rel(p,t):return quote(os.path.relpath(t,p.parent).replace('\\','/'),safe='/.-_')
def checkpoint(items=None):
 items=items or read(R/'rhythm-manifest.json',[]);audit=read(R/'rhythm-verification.json',{});checks={x['unit']:x for x in audit.get('units',[])};rows=[]
 for i in items:
  n=i['unit'];cap=read(R/f'rhythm-{n:02d}-capture.json',{});body=SOURCE/f'{n:02d}-body.md';note=ROOT/i['ja'];ch=checks.get(n,{})
  captured=bool(cap) and not cap.get('failures') and not cap.get('missing_text_fragments') and body.exists() and note.exists() and not (R/f'rhythm-{n:02d}-error.txt').exists()
  verified=bool(audit.get('passed')) and captured and hashlib.sha256(body.read_text(encoding='utf-8').encode()).hexdigest()==ch.get('body_sha256') and hashlib.sha256(note.read_bytes()).hexdigest()==ch.get('published_sha256')
  rows.append({'unit':n,'title':i['title_ja'],'captured':bool(captured),'verified':bool(verified),'path':i['ja']})
 result={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':13,'captured':sum(x['captured'] for x in rows),'verified':sum(x['verified'] for x in rows),'status':'complete' if len(rows)==13 and all(x['verified'] for x in rows) else 'in_progress','next_uncaptured':next((x['unit'] for x in rows if not x['captured']),None),'next_unverified':next((x['unit'] for x in rows if not x['verified']),None),'translation_status':'not_started','units':rows}
 save(R/'rhythm-progress.json',result)
 lines=['# 節奏篇｜原文擷取進度','',f'範圍：I 章 1～8、II 章 9～13，共 13 篇。已擷取 {result["captured"]}/13；已驗證 {result["verified"]}/13。','',f'下一個未擷取：{result["next_uncaptured"]}；下一個未驗證：{result["next_unverified"]}。','','續作：`python scripts/build_rhythm.py`。檢查：`python scripts/verify_rhythm.py`。本階段僅擷取日文原文，繁中翻譯尚未開始。','','| 單元 | 原文 | 擷取 | 驗證 |','| --- | --- | --- | --- |']
 lines += [f'| {x["unit"]} | [{x["title"]}](../{x["path"]}) | {"完成" if x["captured"] else "待處理"} | {"通過" if x["verified"] else "待驗證"} |' for x in rows]
 (R/'節奏篇擷取進度.md').write_text('\n'.join(lines)+'\n',encoding='utf-8');return result
def discover():
 SOURCE.mkdir(parents=True,exist_ok=True);soup=BeautifulSoup(c.cached_html(URL,SOURCE/'category-index.html'),'html.parser');found={};old={i['unit']:i for i in read(R/'rhythm-manifest.json',[])}
 for a in soup.select('a[href]'):
  u=urljoin(URL,a['href']).rstrip('/')+'/'
  if '/quest/rhythm/' not in u:continue
  m=re.match(r'^(\d+)\s*(.+)',a.get_text(' ',strip=True))
  if m:found[int(m[1])]=(u,m[2])
 if set(found)!=set(range(1,14)):raise RuntimeError(f'Catalog mismatch: {sorted(found)}')
 items=[]
 for n,(u,t) in sorted(found.items()):
  start,end,folder,title=next(g for g in GROUPS if g[0]<=n<=g[1]);i={'unit':n,'section':'rhythm','chapter':1 if n<=8 else 2,'chapter_title':title,'url':old.get(n,{}).get('url',u),'source_url':u,'title_ja':t,'ja':f'05-節奏篇/{folder}/ja/{n:02d}.md'}
  for k in ['pages','counts','footnotes','heading_count']:
   if k in old.get(n,{}):i[k]=old[n][k]
  items.append(i)
 save(R/'rhythm-manifest.json',items);checkpoint(items);return items
def publish(items):
 aliases={}
 for key in ['intro','prerequisite','melody','chord','chord-jazz','chord-classical','chord-cross-school','rhythm']:
  for i in read(R/f'{key}-manifest.json',[]):
   for u in [i['url'],i.get('source_url',i['url'])]:aliases[urlsplit(u).path.rstrip('/')]=i
 for pos,i in enumerate(items):
  body=SOURCE/f'{i["unit"]:02d}-body.md'
  if not body.exists():continue
  note=ROOT/i['ja'];note.parent.mkdir(parents=True,exist_ok=True)
  def rewrite(m):
   u=m[0];p=urlsplit(u);other=aliases.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
   return rel(note,ROOT/other['ja']) if other and not p.fragment and (ROOT/other['ja']).exists() else u
  content=re.sub(r'https?://[^\s)"<>]+',rewrite,body.read_text(encoding='utf-8'));nav=[f'[節奏篇目錄]({rel(note,INDEX)})',f'[網站原文]({i["url"]})']
  for offset,label in [(-1,'←'),(1,'→')]:
   j=pos+offset
   if 0<=j<len(items) and (ROOT/items[j]['ja']).exists():nav.append(f'[{label} {items[j]["unit"]}. {items[j]["title_ja"]}]({rel(note,ROOT/items[j]["ja"])})')
  front=f'---\ntitle: {json.dumps(i["title_ja"],ensure_ascii=False)}\nsource: {i["url"]}\nlanguage: ja\nsection: rhythm\nunit: {i["unit"]}\nsource_page_count: {len(i.get("pages",[]))}\ntranslation_status: not-started\n---\n\n'
  note.write_text(front+f'# {i["unit"]}. {i["title_ja"]}\n\n'+' · '.join(nav)+'\n\n'+content.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n',encoding='utf-8')
 lines=['# 節奏篇｜日文原文擷取','','[回總目錄](../00-自由派音樂理論.md) · [擷取進度](../_reports/節奏篇擷取進度.md)','','兩章共 13 單元；保留原網站編號，尚未進行繁中翻譯。','']
 for start,end,folder,title in GROUPS:
  index=ROOT/f'05-節奏篇/{folder}/00-章目錄.md';index.parent.mkdir(parents=True,exist_ok=True);chapter=[f'# {title}','',f'[節奏篇目錄]({rel(index,INDEX)})','','| 單元 | 日文原文 | 原網站頁數 |','| --- | --- | ---: |']
  for i in items:
   if start<=i['unit']<=end:
    link=f'[{i["title_ja"]}]({rel(index,ROOT/i["ja"])})' if (ROOT/i['ja']).exists() else i['title_ja']+'（待擷取）'
    chapter.append(f'| {i["unit"]} | {link} | {len(i.get("pages",[]))} |')
  index.write_text('\n'.join(chapter)+'\n',encoding='utf-8');lines.append(f'- [{title}（{start}～{end}）]({rel(INDEX,index)})')
 INDEX.parent.mkdir(parents=True,exist_ok=True);INDEX.write_text('\n'.join(lines)+'\n',encoding='utf-8')
def main():
 c.SECTION_KEY='rhythm';c.SOURCES=SOURCE;c.PRESERVE_DEFINITION_CONTENT=True;c.SEPARATE_CHORD_SYMBOLS=True;c.PRESERVE_ALL_IMAGES=True;c.RESOLVE_LINKED_IMAGE_PLACEHOLDERS=True
 items=discover();lo=int(sys.argv[1]) if len(sys.argv)>1 else 1;hi=int(sys.argv[2]) if len(sys.argv)>2 else 13
 for i in items:
  if not lo<=i['unit']<=hi:continue
  n=i['unit'];rp=R/f'rhythm-{n:02d}-capture.json';error=R/f'rhythm-{n:02d}-error.txt'
  try:
   cap=read(rp,{})
   valid=cap.get('rhythm_pipeline_version')==1 and not cap.get('failures') and not cap.get('missing_text_fragments') and (SOURCE/f'{n:02d}-body.md').exists() and all((ROOT/a['path']).exists() and hashlib.sha256((ROOT/a['path']).read_bytes()).hexdigest()==a['sha256'] for a in cap.get('assets',{}).values())
   print(f'{n:02d} '+('SKIP' if valid else 'CAPTURE'),flush=True)
   if not valid:c.capture(i,items);cap=read(rp,{});cap['rhythm_pipeline_version']=1;save(rp,cap)
   extras(i)
   if error.exists():error.unlink()
  except Exception:error.write_text(traceback.format_exc(),encoding='utf-8');print(f'ERROR {n}: '+traceback.format_exc().splitlines()[-1],flush=True)
  finally:save(R/'rhythm-manifest.json',items);publish(items);checkpoint(items)
 publish(items);checkpoint(items)
if __name__=='__main__':main()
