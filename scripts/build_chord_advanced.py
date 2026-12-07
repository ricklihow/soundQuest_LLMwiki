"""Resumable full capture of chord VI, VII and VIII with chapter-scoped numbering."""
from pathlib import Path
from urllib.parse import urljoin,urlsplit,quote,unquote
from datetime import datetime,timezone
from bs4 import BeautifulSoup
import json,re,hashlib,os,sys,traceback
import build_intro as c
ROOT=c.ROOT;REPORTS=ROOT/'_reports';CATALOG='https://soundquest.jp/category-archive-chord/'
SPECS={
 'jazz':{'key':'chord-jazz','chapter':'VI','title':'VI章：ジャズの世界','folder':'07-爵士樂的世界','first':1,'last':19,'mv':6},
 'classical':{'key':'chord-classical','chapter':'VII','title':'VII章：古典の世界','folder':'08-古典派的世界','first':1,'last':16,'mv':7},
 'cross-school':{'key':'chord-cross-school','chapter':'VIII','title':'VIII章：超流派の世界','folder':'09-跨流派的世界','first':62,'last':74,'mv':8}}
INDEX=ROOT/'04-和弦篇/00-和弦篇目錄.md'
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def read(p,default=None):return json.loads(p.read_text(encoding='utf-8')) if p.exists() else default
def rel(origin,target):return quote(os.path.relpath(target,origin.parent).replace('\\','/'),safe='/.-_')
def all_items():return [i for s in SPECS.values() for i in read(REPORTS/f'{s["key"]}-manifest.json',[])]
def checkpoint():
 rows=[];gaps=read(REPORTS/'chord-member-media-gaps.json',{});pending={}
 for gap in gaps.get('rows',[]):pending[gap['unit_id']]=pending.get(gap['unit_id'],0)+1
 for s in SPECS.values():
  audit=read(REPORTS/f'{s["key"]}-verification.json',{});checks={x['unit']:x for x in audit.get('units',[])}
  for i in read(REPORTS/f'{s["key"]}-manifest.json',[]):
   n=i['unit'];cap=read(REPORTS/f'{s["key"]}-{n:02d}-capture.json',{});body=ROOT/f'_sources/{s["key"]}/{n:02d}-body.md';note=ROOT/i['ja'];ch=checks.get(n,{})
   captured=bool(cap) and not cap.get('failures') and not cap.get('missing_text_fragments') and body.exists() and note.exists() and not (REPORTS/f'{s["key"]}-{n:02d}-error.txt').exists()
   verified=(bool(audit.get('passed')) or (bool(ch.get('passed')) and bool(audit.get('local_references_passed')))) and captured and hashlib.sha256(body.read_text(encoding='utf-8').encode()).hexdigest()==ch.get('body_sha256') and hashlib.sha256(note.read_bytes()).hexdigest()==ch.get('published_sha256')
   rows.append({'id':i['id'],'chapter':s['chapter'],'unit':n,'title':i['title_ja'],'captured':bool(captured),'verified':bool(verified),'member_media_pending':pending.get(i['id'],0),'path':i['ja']})
 result={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':48,'captured':sum(x['captured'] for x in rows),'verified':sum(x['verified'] for x in rows),'status':'complete' if len(rows)==48 and all(x['verified'] for x in rows) else 'in_progress','next_uncaptured':next((x['id'] for x in rows if not x['captured']),None),'next_unverified':next((x['id'] for x in rows if not x['verified']),None),'translation_status':'not_started_for_these_48','translation_resume':'Main chord unit 19; units 1-18 translated awaiting human review','units':rows}
 if pending:
  result.update(status='waiting_for_authenticated_html',member_media_pending_occurrences=sum(pending.values()),units_with_member_media_gaps=len(pending),member_pages_needed=gaps.get('source_pages_needed'),next_action='Save authenticated Firefox pages as HTML only to _imports/soundquest-member; see member media gap report.')
 save(REPORTS/'chord-advanced-progress.json',result)
 lines=['# 和弦篇第三階段｜VI～VIII 原文擷取進度','',f'範圍 48 篇；已擷取 {result["captured"]}/48，已驗證 {result["verified"]}/48。','',f'下一個尚未擷取：{result["next_uncaptured"]}；下一個尚未驗證：{result["next_unverified"]}。','','VI 章編號 1～19（包含後半「コードスケール理論」），VII 章 1～16，VIII 章 62～74；以章節命名空間區分同號單元。原文與附件各自位於 `_sources/chord-jazz`、`_sources/chord-classical`、`_sources/chord-cross-school` 及同名 `_assets` 目錄。','','續作：`python scripts/build_chord_advanced.py`；只重抓一篇：加上章名與編號，例如 `jazz 1 1`。原文擷取與翻譯分開記錄，翻譯仍從第 19 單元續作。','','| 章／單元 | 原文 | 擷取 | 驗證 |','| --- | --- | --- | --- |']
 if pending:lines[1:1]=['',f'> 尚未整批完成：{len(pending)} 篇含 {sum(pending.values())} 處會員媒體占位（含跨分頁重複），需要登入後 HTML。見[缺漏位置與匯入方式](和弦篇會員媒體待補清單.md)。','']
 lines += [f'| {x["id"]} | [{x["title"]}](../{x["path"]}) | {"完成" if x["captured"] else "待處理"} | {"通過" if x["verified"] else "待驗證"} |' for x in rows]
 (REPORTS/'和弦篇第三階段進度.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 return result
def discover():
 source=ROOT/'_sources/chord-advanced';source.mkdir(parents=True,exist_ok=True)
 soup=BeautifulSoup(c.cached_html(CATALOG,source/'category-index.html'),'html.parser')
 for s in SPECS.values():
  old={i['unit']:i for i in read(REPORTS/f'{s["key"]}-manifest.json',[])};found={}
  for a in soup.select('a[href]'):
   u=urljoin(CATALOG,a['href']).rstrip('/')+'/'
   if f'/quest/chord/chord-mv{s["mv"]}/' not in u:continue
   m=re.match(r'^(\d+)\s*(.+)',a.get_text(' ',strip=True))
   if m:found[int(m[1])]=(u,m[2])
  if set(found)!=set(range(s['first'],s['last']+1)):raise RuntimeError(f'Catalog mismatch {s["chapter"]}: {sorted(found)}')
  items=[]
  for n,(u,t) in sorted(found.items()):
   i={'unit':n,'id':f'{s["chapter"]}-{n:02d}','section':s['key'],'chapter':s['chapter'],'chapter_title':s['title'],'source_url':u,'url':u,'title_ja':t,'ja':f'04-和弦篇/{s["folder"]}/ja/{n:02d}.md'}
   if old.get(n,{}).get('pages'):i['url']=old[n]['url']
   for k in ['pages','counts','footnotes','heading_count']:
    if k in old.get(n,{}):i[k]=old[n][k]
   items.append(i)
  save(REPORTS/f'{s["key"]}-manifest.json',items)
 save(REPORTS/'chord-advanced-manifest.json',all_items());checkpoint()
def extras(i):
 key=i['section'];n=i['unit'];body=ROOT/f'_sources/{key}/{n:02d}-body.md';rp=REPORTS/f'{key}-{n:02d}-capture.json'
 if not body.exists() or not rp.exists():return
 text=body.read_text(encoding='utf-8');cap=read(rp,{})
 for u in set(re.findall(r'https?://[^\s)"<>]+',text)):
  p=urlsplit(u)
  if p.netloc!='soundquest.jp':continue
  if re.search(r'\.(?:mid|midi|pdf|zip)$',p.path,re.I) and u not in cap['assets']:
   name=hashlib.sha256(u.encode()).hexdigest()[:10]+'-'+re.sub(r'[^A-Za-z0-9._-]','_',unquote(Path(p.path).name));path=ROOT/f'_assets/{key}/{n:02d}/downloads'/name
   if not path.exists():
    data=c.fetch(u).content
    if not data or data.lstrip().lower().startswith((b'<!doctype html',b'<html')):raise ValueError(f'Invalid download {u}')
    if path.suffix.lower() in ['.mid','.midi'] and not data.startswith(b'MThd'):raise ValueError('Invalid MIDI')
    if path.suffix.lower()=='.pdf' and not data.startswith(b'%PDF'):raise ValueError('Invalid PDF')
    path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
   data=path.read_bytes();cap['assets'][u]={'path':path.relative_to(ROOT).as_posix(),'relative':os.path.relpath(path,(ROOT/i['ja']).parent).replace('\\','/'),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'kind':'download'}
  if u in cap['assets']:text=text.replace(u,cap['assets'][u]['relative'])
 body.write_text(text,encoding='utf-8');save(rp,cap)
def publish():
 items=all_items();aliases={}
 gaps=read(REPORTS/'chord-member-media-gaps.json',{});pending={}
 for row in gaps.get('rows',[]):pending[row['unit_id']]=pending.get(row['unit_id'],0)+1
 for key in ['intro','prerequisite','melody','chord']+[s['key'] for s in SPECS.values()]:
  for i in read(REPORTS/f'{key}-manifest.json',[]):
   for u in [i['url'],i.get('source_url',i['url'])]:aliases[urlsplit(u).path.rstrip('/')]=i
 for pos,i in enumerate(items):
  body=ROOT/f'_sources/{i["section"]}/{i["unit"]:02d}-body.md'
  if not body.exists():continue
  note=ROOT/i['ja'];note.parent.mkdir(parents=True,exist_ok=True)
  def rewrite(m):
   u=m[0];p=urlsplit(u);other=aliases.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
   if not other or p.fragment or not (ROOT/other['ja']).exists():return u
   return rel(note,ROOT/other['ja'])
  content=re.sub(r'https?://[^\s)"<>]+',rewrite,body.read_text(encoding='utf-8'))
  nav=[f'[和弦篇目錄]({rel(note,INDEX)})',f'[章目錄]({rel(note,note.parents[1]/"00-章目錄.md")})',f'[網站原文]({i["url"]})']
  for offset,label in [(-1,'←'),(1,'→')]:
   j=pos+offset
   if 0<=j<len(items) and (ROOT/items[j]['ja']).exists():nav.append(f'[{label} {items[j]["id"]}. {items[j]["title_ja"]}]({rel(note,ROOT/items[j]["ja"])})')
  pending_count=pending.get(i['id'],0);status='member-media-pending' if pending_count else 'captured'
  front=f'---\ntitle: {json.dumps(i["title_ja"],ensure_ascii=False)}\nsource: {i["url"]}\nlanguage: ja\nsection: {i["section"]}\nchapter: {i["chapter"]}\nunit: {i["unit"]}\ncapture_id: {i["id"]}\nsource_page_count: {len(i.get("pages",[]))}\ncapture_status: {status}\nmember_media_pending: {pending_count}\ntranslation_status: not-started\n---\n\n'
  banner=f'> 擷取狀態：正文已保存，仍有 {pending_count} 處會員圖片／影片待補。[缺漏位置]({rel(note,REPORTS/"和弦篇會員媒體待補清單.md")})\n\n' if pending_count else ''
  note.write_text(front+f'# {i["unit"]}. {i["title_ja"]}\n\n'+' · '.join(nav)+'\n\n'+banner+content.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n',encoding='utf-8')
 for s in SPECS.values():
  chapter=ROOT/f'04-和弦篇/{s["folder"]}/00-章目錄.md';chapter.parent.mkdir(parents=True,exist_ok=True)
  lines=[f'# {s["title"]}','',f'[和弦篇目錄]({rel(chapter,INDEX)}) · [第三階段進度]({rel(chapter,REPORTS/"和弦篇第三階段進度.md")})','',f'日文全文擷取；保留網站原編號 {s["first"]}～{s["last"]}，尚未翻譯。']
  if s['chapter']=='VI':lines+=['','第 11～19 單元為本章後半「コードスケール理論」。']
  lines+=['','| 單元 | 日文原文 |','| --- | --- |']
  for i in items:
   if i['section']==s['key']:lines.append(f'| {i["unit"]} | [{i["title_ja"]}]({rel(chapter,ROOT/i["ja"])}) |' if (ROOT/i['ja']).exists() else f'| {i["unit"]} | {i["title_ja"]}（待擷取） |')
  chapter.write_text('\n'.join(lines)+'\n',encoding='utf-8')
 text=INDEX.read_text(encoding='utf-8');text=text.split('\n<!-- advanced-capture -->')[0].rstrip();text=text.replace('VI 章以後尚未擷取。','VI～VIII 章見下方第三階段目錄。')
 text+='\n\n<!-- advanced-capture -->\n\n## VI～VIII 章｜第三階段\n\n[擷取進度](../_reports/和弦篇第三階段進度.md)\n\n'
 if pending:text+=f'正文已保存；仍有 {len(pending)} 篇包含會員媒體待補，尚未整批完成。[缺漏清單](../_reports/和弦篇會員媒體待補清單.md)\n\n'
 for s in SPECS.values():
  chapter_path=ROOT/'04-和弦篇'/s['folder']/'00-章目錄.md'
  text+=f'- [{s["title"]}（{s["first"]}～{s["last"]}）]({rel(INDEX,chapter_path)})\n'
 INDEX.write_text(text,encoding='utf-8')
def main():
 discover();selected=[sys.argv[1]] if len(sys.argv)>1 else list(SPECS);lo=int(sys.argv[2]) if len(sys.argv)>2 else None;hi=int(sys.argv[3]) if len(sys.argv)>3 else lo
 c.PRESERVE_DEFINITION_CONTENT=True;c.SEPARATE_CHORD_SYMBOLS=True;c.PRESERVE_ALL_IMAGES=True;c.RESOLVE_LINKED_IMAGE_PLACEHOLDERS=True
 for name in selected:
  s=SPECS[name];c.SECTION_KEY=s['key'];c.SOURCES=ROOT/f'_sources/{s["key"]}';c.SOURCES.mkdir(parents=True,exist_ok=True)
  items=read(REPORTS/f'{s["key"]}-manifest.json',[])
  for i in items:
   if lo is not None and not lo<=i['unit']<=hi:continue
   rp=REPORTS/f'{s["key"]}-{i["unit"]:02d}-capture.json';error=REPORTS/f'{s["key"]}-{i["unit"]:02d}-error.txt'
   try:
    cap=read(rp,{})
    valid=cap.get('advanced_pipeline_version')==2 and not cap.get('failures') and not cap.get('missing_text_fragments') and (c.SOURCES/f'{i["unit"]:02d}-body.md').exists() and all((ROOT/a['path']).exists() and hashlib.sha256((ROOT/a['path']).read_bytes()).hexdigest()==a['sha256'] for a in cap.get('assets',{}).values())
    print(i['id']+(' SKIP' if valid else ' CAPTURE'),flush=True)
    if not valid:
     c.capture(i,items);cap=read(rp,{});cap['advanced_pipeline_version']=2;save(rp,cap)
    extras(i)
    if error.exists():error.unlink()
   except Exception:
    error.write_text(traceback.format_exc(),encoding='utf-8');print('ERROR '+i['id']+': '+traceback.format_exc().splitlines()[-1],flush=True)
   finally:
    save(REPORTS/f'{s["key"]}-manifest.json',items);save(REPORTS/'chord-advanced-manifest.json',all_items());publish();checkpoint()
 # Republish after all targets exist, so forward article links can become local too.
 publish();checkpoint()
if __name__=='__main__':main()
