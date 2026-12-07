"""Publish bilingual introduction notes and validate every local reference."""
from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
from collections import Counter
import re,json,os,hashlib,sys

ROOT=Path(__file__).resolve().parents[1]
SECTION_KEY=sys.argv[1] if len(sys.argv)>1 else 'intro'
if SECTION_KEY not in ['intro','prerequisite']:raise ValueError('Unknown section')
FOLDER,LABEL=('01-序論','序論') if SECTION_KEY=='intro' else ('02-準備篇','準備篇')
BASE=ROOT/'_sources'/SECTION_KEY
ITEMS=json.loads((ROOT/f'_reports/{SECTION_KEY}-manifest.json').read_text(encoding='utf-8'))
SECTION=ROOT/FOLDER
INDEX_PATH=f'{FOLDER}/00-{LABEL}目錄.md'

def heading_list(text):
    return list(re.finditer(r'^(#{2,6}) (.+)$',text,re.M))

def plain_heading(text):
    return re.sub(r'[*_`]|<[^>]*>','',text).strip()

def local_link(from_file,to_file,fragment=''):
    rel=os.path.relpath(ROOT/to_file,(ROOT/from_file).parent).replace('\\','/')
    return quote(rel,safe='/.-_')+('#'+quote(fragment,safe='-_.') if fragment else '')

def main():
    bodies={};anchors={};checks=[]
    for item in ITEMS:
        i=item['unit'];source=(BASE/f'{i:02d}-body.md').read_text(encoding='utf-8')
        draft=BASE/f'{i:02d}-zh-draft.md'
        if not draft.exists():
            draft.write_text((ROOT/item['zh']).read_text(encoding='utf-8'),encoding='utf-8')
        translated=draft.read_text(encoding='utf-8')
        translated=re.sub(r'^# .+\n+','',translated,count=1)
        mapping=json.loads((BASE/f'{i:02d}-protected.json').read_text(encoding='utf-8'))
        expected=Counter(re.findall(r'SQPROTECTED\d+TOKEN',(BASE/f'{i:02d}-translation-template.md').read_text(encoding='utf-8')))
        actual=Counter(re.findall(r'SQPROTECTED\d+TOKEN',translated))
        if actual:
            if actual!=expected:raise RuntimeError(f'Unit {i} protected elements differ: missing {expected-actual}; extra {actual-expected}')
            for key,value in mapping.items():translated=translated.replace(key,value)
        hs=heading_list(source);ht=heading_list(translated)
        if [m[1] for m in hs]!=[m[1] for m in ht]:raise RuntimeError(f'Unit {i} heading structure differs: {len(hs)} vs {len(ht)}')
        amap={}
        for n,a in enumerate(re.finditer(r'<a id="([^"]+)"></a>',source)):
            original=unquote(a[1]);remaining=source[a.end():]
            next_heading=re.match(r'\s*(#{2,6}) (.+)',remaining)
            if next_heading:
                idx=next(k for k,h in enumerate(hs) if h.start()>=a.end())
                amap[original]={'ja':plain_heading(hs[idx][2]),'zh':plain_heading(ht[idx][2])}
        anchors[i]=amap
        # Original-language anchors remain in the source for provenance; native
        # Obsidian heading links are generated below, including translated headings.
        bodies[(i,'ja')]=source
        bodies[(i,'zh')]=translated
    alias={};all_items=list(ITEMS);external_anchors={}
    for key in ['intro','prerequisite']:
        if key==SECTION_KEY:continue
        manifest=ROOT/f'_reports/{key}-manifest.json'
        if manifest.exists():
            all_items.extend(json.loads(manifest.read_text(encoding='utf-8')))
        anchorfile=ROOT/f'_reports/{key}-anchor-map.json'
        if anchorfile.exists():external_anchors[key]=json.loads(anchorfile.read_text(encoding='utf-8'))
    for item in all_items:
        for url in item['pages']:
            alias[urlsplit(url).path.rstrip('/')]=item
    def rewrite(text,item,lang):
        def replace(m):
            url=m[0];p=urlsplit(url)
            other=alias.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
            if not other:return url
            other_key=other.get('section','intro')
            other_anchors=anchors.get(other['unit'],{}) if other_key==SECTION_KEY else external_anchors.get(other_key,{}).get(str(other['unit']),{})
            fragment=''
            if p.fragment:
                mapped=other_anchors.get(unquote(p.fragment))
                if not mapped:
                    return url # Keep unresolved web anchors valid at source.
                fragment=mapped[lang]
            elif p.path.rstrip('/')!=urlsplit(other['url']).path.rstrip('/'):
                # A page-specific link should land on the first heading of that page.
                page_html=ROOT/'_sources'/other_key/f"{other['unit']:02d}-{p.path.rstrip('/').split('/')[-1]}.html"
                if page_html.exists():
                    from bs4 import BeautifulSoup
                    page=BeautifulSoup(page_html.read_text(encoding='utf-8'),'html.parser')
                    head=page.select_one('article .post-content h2,article .post-content h3')
                    if head:
                        span=head.select_one('[id]')
                        key=unquote((span or head).get('id',''))
                        fragment=other_anchors.get(key,{}).get(lang,'')
            return local_link(item[lang],other[lang],fragment)
        return re.sub(r'https?://[^\s)"<>]+',replace,text)
    for idx,item in enumerate(ITEMS):
        i=item['unit']
        for lang,code in [('ja','ja'),('zh','zh-TW')]:
            title=item['title_ja'] if lang=='ja' else item['title_zh']
            opposite='zh' if lang=='ja' else 'ja'
            body=rewrite(bodies[(i,lang)],item,lang)
            # Defer image-internal lettering to a later graphics translation pass.
            if lang=='zh':
                # Generic accessible labels avoid presenting Japanese UI text as translated prose.
                body=re.sub(r'!\[([^\]]*)\]',lambda m:'![原文圖解]' if re.search(r'[\u3040-\u30ff]',m[1]) else m[0],body)
                body=re.sub(r'(?<=\s)"([^"\n]*[\u3040-\u30ff][^"\n]*)"(?=\))','"原文圖解"',body)
            front='---\n'+f'title: {json.dumps(title,ensure_ascii=False)}\noriginal_title: {json.dumps(item["title_ja"],ensure_ascii=False)}\nsource: {item["url"]}\nlanguage: {code}\nsection: {SECTION_KEY}\nunit: {i}\nsource_page_count: {len(item["pages"])}\n'+('translation_status: draft-reviewed\n' if lang=='zh' else '')+'---\n\n'
            pair_label='日文原文' if lang=='zh' else '繁體中文'
            nav=[f'[{LABEL}目錄]({local_link(item[lang],INDEX_PATH)})',f'[{pair_label}]({local_link(item[lang],item[opposite])})',f'[網站原文]({item["url"]})']
            previous=ITEMS[idx-1] if idx else None;following=ITEMS[idx+1] if idx+1<len(ITEMS) else None
            if previous:nav.append(f'[← {previous["unit"]}. {previous["title_zh"] if lang=="zh" else previous["title_ja"]}]({local_link(item[lang],previous[lang])})')
            if following:nav.append(f'[{following["unit"]}. {following["title_zh"] if lang=="zh" else following["title_ja"]} →]({local_link(item[lang],following[lang])})')
            if SECTION_KEY=='prerequisite' and idx==0:
                preceding=next(x for x in all_items if x.get('section','intro')=='intro' and x['unit']==6)
                nav.append(f'[← 序論最後一課]({local_link(item[lang],preceding[lang])})')
            if SECTION_KEY=='intro' and idx==len(ITEMS)-1:
                next_chapter=next((x for x in all_items if x.get('section')=='prerequisite' and x['unit']==1),None)
                if next_chapter and (ROOT/next_chapter[lang]).exists():
                    nav.append(f'[下一篇：準備篇 1. 開始準備]({local_link(item[lang],next_chapter[lang])})')
            notice=''
            if SECTION_KEY=='intro' and i==0 and lang=='zh':notice='> [!note] 本機閱讀說明\n> 下文介紹原網站的功能。這份筆記保留圖文與本機音訊；網站的彈出說明、會員設定等互動功能仍需開啟原網站。外部媒體需連線，圖片內的文字保留原樣。\n\n'
            text=front+f'# {i}. {title}\n\n'+' · '.join(nav)+'\n\n'+notice+body.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n'
            file=ROOT/item[lang];file.parent.mkdir(parents=True,exist_ok=True);file.write_text(text,encoding='utf-8')
    index=f'# {LABEL}｜{ITEMS[0]["unit"]}～{ITEMS[-1]["unit"]} 單元\n\n[回總目錄](../00-自由派音樂理論.md)\n\n每個單元分別保存繁體中文譯文與日文原文，兩者共用本機附件。\n\n| 單元 | 繁體中文 | 日文原文 | 原網站頁數 |\n| --- | --- | --- | ---: |\n'
    for item in ITEMS:
        index+=f'| {item["unit"]} | [{item["title_zh"]}]({local_link(INDEX_PATH,item["zh"])}) | [{item["title_ja"]}]({local_link(INDEX_PATH,item["ja"])}) | {len(item["pages"])} |\n'
    if SECTION_KEY=='intro':index+='\n第 2 單元合併原網站 4 個分頁。正文保留原網站的節次編號，並非檔名編號；因此可能從第 4 節、第 6 節等開始。\n'
    else:index+='\n第 4、10、11 單元各合併原網站 2 個分頁。第 10 單元的 5 支教學影片已下載為本機 MP4；第三方媒體仍需連線。正文節次照原網站保留。\n'
    (ROOT/INDEX_PATH).write_text(index,encoding='utf-8')
    home=ROOT/'00-自由派音樂理論.md'
    if SECTION_KEY=='prerequisite':
        text=home.read_text(encoding='utf-8')
        text=text.replace('| 02 準備篇 | 尚未建立 |','| [02 準備篇](02-準備篇/00-準備篇目錄.md) | 1～11 單元，繁中與日文對照 |')
        home.write_text(text,encoding='utf-8')
    (ROOT/f'_reports/{SECTION_KEY}-anchor-map.json').write_text(json.dumps(anchors,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f'Published {len(ITEMS)} bilingual lessons and {LABEL} index.')

if __name__=='__main__':main()
