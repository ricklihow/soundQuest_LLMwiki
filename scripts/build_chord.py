"""Capture chord phase 1 (29 lessons), preserve full Japanese bodies, checkpoint each unit."""
from pathlib import Path
from urllib.parse import urljoin,unquote,quote,urlsplit
from datetime import datetime,timezone
import json,re,sys,traceback,os,hashlib
from bs4 import BeautifulSoup
import build_intro as c
ROOT=c.ROOT;SOURCE=ROOT/'_sources/chord';REPORTS=ROOT/'_reports'
c.SECTION_KEY='chord';c.SOURCES=SOURCE
c.PRESERVE_DEFINITION_CONTENT=True;c.SEPARATE_CHORD_SYMBOLS=True
GROUPS=[(1,14,'01-基本體系','I章：基本の体系'),(15,23,'02-連接系理論','接続系理論'),(24,29,'03-擴充與借用','II章：拡張と借用'),(30,43,'04-和弦種類總覽','III章：コード種の網羅'),(44,54,'05-流行音樂技法','IV章：ポップスの技法'),(55,61,'06-近代技法','V章：近代の技法')]
INDEX='04-和弦篇/00-和弦篇目錄.md'
PHASE=1;FIRST=1;LAST=29;REPORT_KEY='chord';PROGRESS_TITLE='和弦篇第一階段進度.md'
def configure_phase2():
    global PHASE,FIRST,LAST,REPORT_KEY,PROGRESS_TITLE,GROUPS
    PHASE=2;FIRST=30;LAST=61;REPORT_KEY='chord-phase2';PROGRESS_TITLE='和弦篇第二階段進度.md'
    GROUPS=GROUPS[:3]+[(30,43,'04-和弦種類總覽','III章：コード種の網羅'),(44,54,'05-流行音樂技法','IV章：ポップスの技法'),(55,61,'06-近代技法','V章：近代の技法')]
def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
def rel(origin,dest):return quote(os.path.relpath(ROOT/dest,(ROOT/origin).parent).replace('\\','/'),safe='/.-_')
def localize_download_links(items):
    for i in items:
        body=SOURCE/f'{i["unit"]:02d}-body.md';rp=REPORTS/f'chord-{i["unit"]:02d}-capture.json'
        if not body.exists() or not rp.exists():continue
        report=json.loads(rp.read_text(encoding='utf-8'));text=body.read_text(encoding='utf-8')
        urls=set(re.findall(r'https?://[^\s)"<>]+',text))
        for u in urls:
            p=urlsplit(u)
            if p.netloc!='soundquest.jp':continue
            if re.search(r'\.(?:mid|midi)$',p.path,re.I) and u not in report['assets']:
                path=ROOT/'_assets/chord'/f'{i["unit"]:02d}'/'downloads'/(hashlib.sha256(u.encode()).hexdigest()[:10]+'-'+Path(p.path).name)
                if not path.exists():
                    data=c.fetch(u).content
                    if not data.startswith(b'MThd'):raise ValueError('Invalid MIDI: '+u)
                    path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
                data=path.read_bytes()
                report['assets'][u]={'path':path.relative_to(ROOT).as_posix(),'relative':os.path.relpath(path,(ROOT/i['ja']).parent).replace('\\','/'),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'kind':'download'}
            if u in report['assets']:text=text.replace(u,report['assets'][u]['relative'])
        body.write_text(text,encoding='utf-8');save(rp,report)
def checkpoint(items):
    items=[i for i in items if FIRST<=i['unit']<=LAST];scope=LAST-FIRST+1
    audit_path=REPORTS/f'{REPORT_KEY}-verification.json'
    audit=json.loads(audit_path.read_text(encoding='utf-8')) if audit_path.exists() else {}
    checks={x['unit']:x for x in audit.get('units',[])}
    rows=[]
    for i in items:
        p=REPORTS/f'chord-{i["unit"]:02d}-capture.json'
        r=json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
        ok=bool(r) and not r.get('failures') and not r.get('missing_text_fragments') and (ROOT/i['ja']).exists()
        body=SOURCE/f'{i["unit"]:02d}-body.md';note=ROOT/i['ja'];check=checks.get(i['unit'],{})
        verified=bool(audit.get('passed')) and body.exists() and note.exists() and hashlib.sha256(body.read_text(encoding='utf-8').encode('utf-8')).hexdigest()==check.get('body_sha256') and hashlib.sha256(note.read_bytes()).hexdigest()==check.get('published_sha256')
        rows.append({'unit':i['unit'],'title':i['title_ja'],'captured':ok,'verified':bool(verified),'error_file':f'chord-{i["unit"]:02d}-error.txt' if (REPORTS/f'chord-{i["unit"]:02d}-error.txt').exists() else None})
    pending=[x['unit'] for x in rows if not x['captured']]
    verified_count=sum(x['verified'] for x in rows)
    result={'updated_utc':datetime.now(timezone.utc).isoformat(),'phase':PHASE,'scope':scope,'captured':len(rows)-len(pending),'verified':verified_count,'status':'complete' if verified_count==scope else 'in_progress','next_uncaptured_unit':pending[0] if pending else None,'next_unfinished_unit':next((x['unit'] for x in rows if not x['verified']),None),'translation_status':'not_started','units':rows}
    save(REPORTS/f'{REPORT_KEY}-progress.json',result)
    next_label=str(result['next_unfinished_unit']) if result['next_unfinished_unit'] else '無（本階段已完成）'
    args=' --phase2' if PHASE==2 else ''
    lines=[f'# 和弦篇第 {PHASE} 階段｜任務進度','',f'範圍：{FIRST}～{LAST}，共 {scope} 單元。此階段擷取日文全文，尚未翻譯。','',f'已擷取：{result["captured"]}/{scope}；已驗證：{verified_count}/{scope}；下一個未完成單元：{next_label}。','',f'續作：`python scripts/build_chord.py{args}`（重用 HTML 與附件快取）。完整性檢查：`python scripts/verify_chord.py{args}`。修改原文檔後須重新驗證，不能只依檔案存在判定完成。','','| 單元 | 原文標題 | 擷取 | 驗證 |','| --- | --- | --- | --- |']
    lines += [f'| {x["unit"]} | {x["title"]} | {"完成" if x["captured"] else "待處理"} | {"通過" if x["verified"] else "待驗證"} |' for x in rows]
    (REPORTS/PROGRESS_TITLE).write_text('\n'.join(lines)+'\n',encoding='utf-8')
def publish(items):
    aliases={}
    for section in ['intro','prerequisite','melody','chord']:
        m=REPORTS/f'{section}-manifest.json'
        if not m.exists():continue
        for i in json.loads(m.read_text(encoding='utf-8')):
            for u in [i['url'],i.get('source_url',i['url'])]:aliases[urlsplit(u).path.rstrip('/')]=i
    for pos,i in enumerate(items):
        body=SOURCE/f'{i["unit"]:02d}-body.md'
        if not body.exists():continue
        def rewrite(m):
            u=m[0];p=urlsplit(u);other=aliases.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
            if p.fragment or not other or not (ROOT/other['ja']).exists():return u
            return rel(i['ja'],other['ja'])
        content=re.sub(r'https?://[^\s)"<>]+',rewrite,body.read_text(encoding='utf-8'))
        nav=[f'[和弦篇目錄]({rel(i["ja"],INDEX)})',f'[網站原文]({i["url"]})']
        for offset,label in [(-1,'←'),(1,'→')]:
            n=pos+offset
            if 0<=n<len(items) and (ROOT/items[n]['ja']).exists():nav.append(f'[{label} {items[n]["unit"]}. {items[n]["title_ja"]}]({rel(i["ja"],items[n]["ja"])})')
        front=f'---\ntitle: {json.dumps(i["title_ja"],ensure_ascii=False)}\nsource: {i["url"]}\nlanguage: ja\nsection: chord\nunit: {i["unit"]}\nsource_page_count: {len(i.get("pages",[]))}\ntranslation_status: not-started\n---\n\n'
        (ROOT/i['ja']).write_text(front+f'# {i["unit"]}. {i["title_ja"]}\n\n'+' · '.join(nav)+'\n\n'+content.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n',encoding='utf-8')
    maximum=max(i['unit'] for i in items)
    text=f'# 和弦篇｜日文原文擷取\n\n[回總目錄](../00-自由派音樂理論.md) · [第一階段進度](../_reports/和弦篇第一階段進度.md)'+(' · [第二階段進度](../_reports/和弦篇第二階段進度.md)' if maximum>29 else '')+f'\n\n目前範圍 1～{maximum} 單元，尚未建立繁中譯文。\n\n'
    for start,end,folder,title in GROUPS:
        if start>maximum:continue
        index=f'04-和弦篇/{folder}/00-章目錄.md'
        chapter=f'# {title}\n\n[和弦篇目錄]({rel(index,INDEX)})\n\n| 單元 | 日文原文 |\n| --- | --- |\n'
        for i in items:
            if start<=i['unit']<=end:
                titlelink=f'[{i["title_ja"]}]({rel(index,i["ja"])})' if (ROOT/i['ja']).exists() else i['title_ja']+'（待擷取）'
                chapter+=f'| {i["unit"]} | {titlelink} |\n'
        p=ROOT/index;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(chapter,encoding='utf-8')
        text+=f'- [{title}（{start}～{end}）]({rel(INDEX,index)})\n'
    text+='\n未編號 Gateway 為線上測驗，保留於來源目錄，不列入單元數。'+('VI 章以後尚未擷取。' if maximum>29 else 'III 章以後尚未擷取。')+'\n'
    (ROOT/INDEX).write_text(text,encoding='utf-8')
def main():
    if '--phase2' in sys.argv:
        configure_phase2();sys.argv.remove('--phase2')
    SOURCE.mkdir(parents=True,exist_ok=True);REPORTS.mkdir(exist_ok=True)
    url='https://soundquest.jp/category-archive-chord/'
    soup=BeautifulSoup(c.cached_html(url,SOURCE/'category-index.html'),'html.parser');found={}
    for a in soup.select('a[href]'):
        u=urljoin(url,a['href']).rstrip('/')+'/'
        if not any(x in u for x in [f'/quest/chord/chord-mv{n}/' for n in range(1,6)]+['/quest/chord/nexus-system/','/quest/nexus-system/']):continue
        m=re.match(r'^(\d+)\s*(.+)',a.get_text(' ',strip=True))
        if m and 1<=int(m[1])<=LAST:found[int(m[1])]=(u,m[2])
    if set(found)!=set(range(1,LAST+1)):raise RuntimeError(f'Catalog mismatch: {sorted(found)}')
    manifest=REPORTS/'chord-manifest.json';old={i['unit']:i for i in json.loads(manifest.read_text(encoding='utf-8'))} if manifest.exists() else {};items=[]
    for n in range(1,LAST+1):
        start,end,folder,title=next(g for g in GROUPS if g[0]<=n<=g[1]);u,t=found[n]
        item={'unit':n,'section':'chord','phase':1 if n<=29 else 2,'chapter_title':title,'source_url':u,'url':u.replace('/quest/chord/nexus-system/','/quest/nexus-system/'),'title_ja':t,'ja':f'04-和弦篇/{folder}/ja/{n:02d}.md'}
        if old.get(n,{}).get('pages'):item['url']=old[n]['url']
        for k in ['pages','counts','footnotes','heading_count']:
            if k in old.get(n,{}):item[k]=old[n][k]
        items.append(item)
    save(manifest,items);checkpoint(items)
    # Preserve already catalogued later phases if phase 1 is rerun.
    items+= [i for n,i in sorted(old.items()) if n>LAST]
    start=int(sys.argv[1]) if len(sys.argv)>1 else FIRST;end=int(sys.argv[2]) if len(sys.argv)>2 else LAST
    for i in items:
        if not start<=i['unit']<=end:continue
        rp=REPORTS/f'chord-{i["unit"]:02d}-capture.json';error=REPORTS/f'chord-{i["unit"]:02d}-error.txt'
        try:
            r=json.loads(rp.read_text(encoding='utf-8')) if rp.exists() else {}
            valid=bool(r) and r.get('chord_pipeline_version')==1 and not r['failures'] and not r['missing_text_fragments'] and (SOURCE/f'{i["unit"]:02d}-body.md').exists() and all((ROOT/a['path']).exists() and hashlib.sha256((ROOT/a['path']).read_bytes()).hexdigest()==a['sha256'] for a in r['assets'].values())
            if valid:print(f'SKIP {i["unit"]:02d}',flush=True)
            else:
                c.capture(i,items);r=json.loads(rp.read_text(encoding='utf-8'));r['chord_pipeline_version']=1;save(rp,r)
            if error.exists():error.unlink()
        except Exception:
            error.write_text(traceback.format_exc(),encoding='utf-8');print(f'ERROR {i["unit"]:02d}: '+traceback.format_exc().splitlines()[-1],flush=True)
        finally:save(manifest,items);checkpoint(items)
    localize_download_links(items);publish(items);checkpoint(items)
if __name__=='__main__':main()
