"""Publish only complete melody drafts, validate them, and checkpoint each unit."""
from pathlib import Path
from urllib.parse import quote,unquote,urlsplit
from collections import Counter
import json,re,os,hashlib
from bs4 import BeautifulSoup
import melody_progress

ROOT=Path(__file__).resolve().parents[1]
BASE=ROOT/'_sources/melody'
FOLDER='03-旋律篇'
INDEX=f'{FOLDER}/00-旋律篇目錄.md'
def link(origin,dest,fragment=''):
    rel=os.path.relpath(ROOT/dest,(ROOT/origin).parent).replace('\\','/')
    return quote(rel,safe='/.-_')+('#'+quote(fragment,safe='-_.') if fragment else '')
def headings(s):return list(re.finditer(r'^(#{2,6}) (.+)$',s,re.M))
def plain(s):return re.sub(r'[*_`]|<[^>]*>','',s).strip()
def media(s):
    return Counter(re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s)+[x['src'] for x in BeautifulSoup(s,'html.parser').select('img[src]')])
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    items=json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8'))
    ready={};maps={};issues={}
    for item in items:
        i=item['unit'];draft=BASE/f'{i:02d}-zh-draft.md';source=BASE/f'{i:02d}-body.md';protected=BASE/f'{i:02d}-protected.json'
        if not (draft.exists() and source.exists() and protected.exists()):continue
        try:
            ja=source.read_text(encoding='utf-8');zh=draft.read_text(encoding='utf-8')
            tokens=lambda s:Counter(re.findall(r'SQPROTECTED\d+TOKEN',s))
            template=(BASE/f'{i:02d}-translation-template.md').read_text(encoding='utf-8')
            if tokens(zh)!=tokens(template):raise ValueError('Protected elements differ')
            if [h[1] for h in headings(ja)]!=[h[1] for h in headings(zh)]:raise ValueError('Heading structure differs')
            for key,value in json.loads(protected.read_text(encoding='utf-8')).items():zh=zh.replace(key,value)
            if media(ja)!=media(zh):raise ValueError('Media references differ')
            refs=lambda s:Counter(re.findall(r'\[\^sq-\d+\]',s))
            if refs(ja)!=refs(zh):raise ValueError('Footnotes differ')
            urls=lambda s:Counter(re.findall(r'https?://[^\s)"<>]+',s))
            if urls(ja)!=urls(zh):raise ValueError('Source URLs differ')
            ready[i]={'ja':ja,'zh':zh};amap={};hs=headings(ja);ht=headings(zh)
            for a in re.finditer(r'<a id="([^"]+)"></a>',ja):
                if re.match(r'\s*#{2,6} ',ja[a.end():]):
                    n=next(n for n,h in enumerate(hs) if h.start()>=a.end())
                    amap[unquote(a[1])]={'ja':plain(hs[n][2]),'zh':plain(ht[n][2])}
            maps[i]=amap
        except Exception as e:issues[i]=str(e)
    aliases={};external_maps={};all_items=list(items)
    for key in ['intro','prerequisite']:
        m=ROOT/f'_reports/{key}-manifest.json';a=ROOT/f'_reports/{key}-anchor-map.json'
        if m.exists():all_items.extend(json.loads(m.read_text(encoding='utf-8')))
        if a.exists():external_maps[key]=json.loads(a.read_text(encoding='utf-8'))
    for item in all_items:
        for u in item.get('pages',[item['url']]):aliases[urlsplit(u).path.rstrip('/')]=item
    def rewrite(text,item,lang):
        def change(m):
            u=m[0];p=urlsplit(u);other=aliases.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
            if not other:return u
            section=other.get('section','intro')
            if not (ROOT/other[lang]).exists() and not (section=='melody' and other['unit'] in ready):return u
            amap=maps.get(other['unit'],{}) if section=='melody' else external_maps.get(section,{}).get(str(other['unit']),{})
            fragment=''
            if p.fragment:
                mapped=amap.get(unquote(p.fragment))
                if not mapped:return u
                fragment=mapped[lang]
            elif p.path.rstrip('/')!=urlsplit(other['url']).path.rstrip('/'):
                # Preserve specific source-page semantics until its heading can be mapped.
                return u
            return link(item[lang],other[lang],fragment)
        return re.sub(r'https?://[^\s)"<>]+',change,text)
    for pos,item in enumerate(items):
        i=item['unit']
        if i not in ready:continue
        try:
            cap=json.loads((ROOT/f'_reports/melody-{i:02d}-capture.json').read_text(encoding='utf-8'))
            if cap['failures'] or cap['missing_text_fragments']:raise ValueError('Capture checks failed')
            if sum(media(ready[i]['ja']).values())!=sum(cap['counts'].get(k,0) for k in ['img','audio','video']):raise ValueError('Capture media count mismatch')
            for a in cap['assets'].values():
                p=ROOT/a['path']
                if not p.exists() or digest(p)!=a['sha256']:raise ValueError('Invalid asset: '+a['path'])
            for lang,code in [('ja','ja'),('zh','zh-TW')]:
                title=item['title_ja'] if lang=='ja' else item['title_zh'];opposite='zh' if lang=='ja' else 'ja'
                chapter_index=str(Path(item[lang]).parent.parent/'00-章目錄.md').replace('\\','/')
                nav=[f'[旋律篇目錄]({link(item[lang],INDEX)})',f'[本章目錄]({link(item[lang],chapter_index)})',f'[{"日文原文" if lang=="zh" else "繁體中文"}]({link(item[lang],item[opposite])})',f'[網站原文]({item["url"]})']
                for offset,arrow in [(-1,'←'),(1,'→')]:
                    n=pos+offset
                    if 0<=n<len(items):
                        other=items[n]
                        dest=link(item[lang],other[lang]) if other['unit'] in ready else other['url']
                        label=f'{arrow} {other["unit"]}. {other["title_zh"] if lang=="zh" else other["title_ja"]}'+('（原網站）' if other['unit'] not in ready else '')
                        nav.append(f'[{label}]({dest})')
                if pos==0:
                    prior=next(x for x in all_items if x.get('section')=='prerequisite' and x['unit']==11)
                    nav.append(f'[← 準備篇最後一課]({link(item[lang],prior[lang])})')
                body=rewrite(ready[i][lang],item,lang)
                if lang=='zh':
                    body=re.sub(r'!\[([^\]]*)\]',lambda m:'![原文圖解]' if re.search(r'[\u3040-\u30ff]',m[1]) else m[0],body)
                    body=re.sub(r'(?<=\s)"([^"\n]*[\u3040-\u30ff][^"\n]*)"(?=\))','"原文圖解"',body)
                front='---\n'+f'title: {json.dumps(title,ensure_ascii=False)}\noriginal_title: {json.dumps(item["title_ja"],ensure_ascii=False)}\nsource: {item["url"]}\nlanguage: {code}\nsection: melody\nchapter: {item["chapter"]}\nunit: {i}\nsource_page_count: {len(item["pages"])}\n'+('translation_status: draft-reviewed\n' if lang=='zh' else '')+'---\n\n'
                p=ROOT/item[lang];p.parent.mkdir(parents=True,exist_ok=True)
                p.write_text(front+f'# {i}. {title}\n\n'+' · '.join(nav)+'\n\n'+body.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n',encoding='utf-8')
            check={'unit':i,'passed':False,'pending':'local path checks after index creation','source_sha256':digest(BASE/f'{i:02d}-body.md'),'draft_sha256':digest(BASE/f'{i:02d}-zh-draft.md'),'zh_sha256':digest(ROOT/item['zh']),'ja_sha256':digest(ROOT/item['ja']),'capture':{'pages':len(cap['pages']),'counts':cap['counts'],'footnotes':cap['footnotes'],'assets':len(cap['assets'])},'checks':['protected elements','heading levels','media paths and counts','footnotes','URLs before rewriting','source text fragments','asset SHA-256'],'limitations':['No Obsidian UI or playback check','No independent translation review','Image lettering unchanged']}
            (ROOT/f'_reports/melody-{i:02d}-verification.json').write_text(json.dumps(check,ensure_ascii=False,indent=2),encoding='utf-8')
            print(f'Published unit {i:02d}; validating local paths next',flush=True)
        except Exception as e:issues[i]=str(e)
        finally:melody_progress.refresh()
    # Indexes list pending units without creating broken local links.
    intro='# 旋律篇｜五章、51 個單元\n\n[回總目錄](../00-自由派音樂理論.md) · [任務進度](../_reports/旋律篇任務進度.md)\n\n'
    for chapter in range(1,6):
        group=[x for x in items if x['chapter']==chapter];first=group[0]
        index=str(Path(first['ja']).parent.parent/'00-章目錄.md').replace('\\','/')
        text=f'# 第 {chapter} 章｜{first["chapter_title"]}\n\n[旋律篇目錄]({link(index,INDEX)})\n\n| 單元 | 繁體中文 | 日文原文 | 狀態 |\n| --- | --- | --- | --- |\n'
        for item in group:
            i=item['unit'];zh=f'[{item["title_zh"]}]({link(index,item["zh"])})' if i in ready and (ROOT/item['zh']).exists() else item['title_zh']
            ja=f'[{item["title_ja"]}]({link(index,item["ja"])})' if (ROOT/item['ja']).exists() else f'[原網站]({item["url"]})'
            text+=f'| {i} | {zh} | {ja} | {"已輸出，見進度檔驗證狀態" if i in ready else "翻譯待完成"} |\n'
        p=ROOT/index;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf-8')
        intro+=f'- [第 {chapter} 章：{first["chapter_title"]}（{group[0]["unit"]}～{group[-1]["unit"]}）]({link(INDEX,index)})\n'
    intro+='\n未編號的 Gateway 測驗保留原網站入口，不列入 51 單元：\n\n'
    for url,title in json.loads((ROOT/'_reports/melody-extras.json').read_text(encoding='utf-8')).items():intro+=f'- [{title}]({url})\n'
    (ROOT/INDEX).write_text(intro,encoding='utf-8')
    home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
    row=f'| [03 旋律篇]({INDEX}) | 五章 51 單元，建立中；見任務進度 |'
    text=re.sub(r'^\| (?:03 旋律篇|\[03 旋律篇\].*?) \|.*?\|$',lambda m:row,text,flags=re.M)
    home.write_text(text,encoding='utf-8')
    (ROOT/'_reports/melody-anchor-map.json').write_text(json.dumps(maps,ensure_ascii=False,indent=2),encoding='utf-8')
    for item in items:
        i=item['unit'];report=ROOT/f'_reports/melody-{i:02d}-verification.json'
        if i not in ready or not report.exists():continue
        errors=[];count=0
        for lang in ['ja','zh']:
            origin=ROOT/item[lang]
            if not origin.exists():errors.append('Missing note '+item[lang]);continue
            text=origin.read_text(encoding='utf-8')
            paths=re.findall(r'\]\(([^)\s]+)',text)+[x['src'] for x in BeautifulSoup(text,'html.parser').select('img[src]')]
            for path in paths:
                if path.startswith(('http:','https:','mailto:','data:')):continue
                filename,_,fragment=path.partition('#');dest=(origin.parent/unquote(filename)).resolve() if filename else origin
                count+=1
                if not dest.exists():errors.append('Missing '+path)
                elif fragment and dest.suffix=='.md':
                    hs=[plain(h) for h in re.findall(r'^#{1,6} (.+)$',dest.read_text(encoding='utf-8'),re.M)]
                    if unquote(fragment) not in hs:errors.append('Missing heading '+path)
        r=json.loads(report.read_text(encoding='utf-8'));r.pop('pending',None)
        r['local_references_checked']=count;r['local_path_errors']=errors;r['passed']=not errors
        if 'local paths and heading fragments' not in r['checks']:r['checks'].append('local paths and heading fragments')
        report.write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8')
        if errors:issues[i]='; '.join(errors)
    (ROOT/'_reports/melody-publish-issues.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2),encoding='utf-8')
    if not issues and len(ready)==51:
        text=home.read_text(encoding='utf-8').replace('五章 51 單元，建立中；見任務進度','五章 51 單元，繁中與日文對照')
        home.write_text(text,encoding='utf-8')
        first=items[0]
        for lang in ['ja','zh']:
            prior=next(x for x in all_items if x.get('section')=='prerequisite' and x['unit']==11)
            p=ROOT/prior[lang];body=p.read_text(encoding='utf-8')
            if '03-' not in unquote(body):
                body+='\n[旋律篇第一課 →]('+link(prior[lang],first[lang])+')\n'
                p.write_text(body,encoding='utf-8')
    melody_progress.refresh()
    if issues:raise SystemExit('Publication issues: '+json.dumps(issues))
if __name__=='__main__':main()
