"""Publish manually translated, source-aligned chord blocks; never infer completeness from files."""
from pathlib import Path
from collections import Counter
from urllib.parse import quote, unquote, urlsplit
from datetime import datetime, timezone
import hashlib, json, re, os
from chord_translation_catalog import load_items

ROOT=Path(__file__).resolve().parents[1]
REPORTS=ROOT/'_reports'
INDEX=ROOT/'04-和弦篇/00-台灣華語翻譯目錄.md'

def digest(text): return hashlib.sha256(text.encode('utf-8')).hexdigest()
def rel(origin,target): return quote(os.path.relpath(target,origin.parent).replace('\\','/'),safe='/.-_')
def save(path,data): path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def main():
    items=load_items()
    inventory_path=REPORTS/'chord-all-chapters-inventory.json'
    global_scope=json.loads(inventory_path.read_text(encoding='utf-8')).get('japanese_units',len(items)) if inventory_path.exists() else len(items)
    plans={i['unit']:json.loads((ROOT/i['plan_path']).read_text(encoding='utf-8')) for i in items if (ROOT/i['plan_path']).exists()}
    destinations={i['unit']:ROOT/str(Path(i['ja'].replace('/ja/','/zh-TW/')).with_name(f'{i["source_unit"]:02d}-{plans[i["unit"]]["title"]}.md')) for i in items if i['unit'] in plans}
    planned_paths={p.resolve() for p in destinations.values()} | {INDEX.resolve()}
    results=[]
    for item in items:
        n=item['unit']
        if n not in plans: continue
        plan=plans[n];source=(ROOT/item['source_body']).read_text(encoding='utf-8').strip()
        if 'この記事の続きを読むには、ログインが必要' in source:
            raise ValueError(f'{n}: source stops at a login gate; import authenticated HTML before publishing')
        blocks=source.split('\n\n');mapping={int(k):v for k,v in plan['blocks'].items()}
        if any(k>=len(blocks) for k in mapping): raise ValueError(f'{n}: invalid source block')
        out=[];alignment=[]
        for k,block in enumerate(blocks):
            # Japanese in URLs, anchor IDs and image labels is handled separately.
            visible=block
            for ja,zh in plan.get('image_labels',{}).items():
                visible=visible.replace(f'![{ja}]',f'![{zh}]').replace(f'"{ja}"',f'"{zh}"')
            visible=re.sub(r'<[^>]+>', '',visible)
            visible=re.sub(r'!?\[[^\]]*\]\([^)]*\)', '',visible)
            if re.search('[\u3040-\u30ff]',visible) and k not in mapping:
                raise ValueError(f'{n}: untranslated block {k}: {visible[:90]}')
            translated=mapping.get(k,block)
            if isinstance(translated,dict):
                replacements=translated['replace'];translated=block
                for old,new in sorted(replacements.items(),key=lambda pair:len(pair[0]),reverse=True):
                    if old not in translated: raise ValueError(f'{n}: missing replacement in block {k}: {old}')
                    translated=translated.replace(old,new)
            for ja,zh in plan.get('image_labels',{}).items():
                translated=translated.replace(f'![{ja}]',f'![{zh}]').replace(f'"{ja}"',f'"{zh}"')
            # Separately reviewed image captions survive every rebuild without
            # changing the source-aligned prose translation or its review hash.
            captions=plan.get('image_annotations',{}).get(str(k),[])
            for caption in captions:
                assert caption.startswith('> [!note] 圖內文字譯註｜'), (n,k)
                assert '\n\n' not in caption and '](' not in caption and 'src=' not in caption, (n,k)
                translated+='\n\n'+caption
            # Extraction can retain a whitespace-only layout spacer. Preserve
            # it, but never allow nonempty source content to become empty.
            if block.strip() and not translated.strip(): raise ValueError(f'{n}: empty block {k}')
            out.append(translated)
            alignment.append({'block':k,'action':'translated' if k in mapping else 'preserved','source_sha256':digest(block),'target_sha256':digest(translated)})
        target='\n\n'.join(out)
        # Verify all media destinations, links, heading levels, footnotes, lists and anchors.
        urls=lambda s:Counter(re.findall(r'\]\(([^\s)]+)',s))
        assert urls(source)==urls(target), f'{n}: link/media changed'
        assert Counter(re.findall(r'\bsrc="([^"]+)"',source))==Counter(re.findall(r'\bsrc="([^"]+)"',target)), f'{n}: HTML media changed'
        for pattern in [r'^#{1,6} ', r'^- ', r'\[\^sq-\d+\]',r'<a id="[^"]+"></a>']:
            assert Counter(re.findall(pattern,source,re.M))==Counter(re.findall(pattern,target,re.M)),(n,pattern)
        dest=destinations[n];dest.parent.mkdir(parents=True,exist_ok=True)
        # Translate links to available local translations; otherwise explicitly keep Japanese.
        aliases={}
        for other in items:
            if other['unit'] not in destinations:continue
            for u in (other['url'],other.get('source_url',other['url'])):
                aliases[urlsplit(u).path.rstrip('/')]=other['unit']
        def local_article(match):
            u=match[0];parts=urlsplit(u)
            other=aliases.get(parts.path.rstrip('/')) if parts.netloc=='soundquest.jp' else None
            if other is None or parts.query:return u
            return rel(dest,destinations[other])+('#'+parts.fragment if parts.fragment else '')
        target=re.sub(r'https?://[^\s)"<>]+',local_article,target)
        nav=[f'[和弦篇翻譯目錄]({rel(dest,INDEX)})',f'[日文對照]({rel(dest,ROOT/item["ja"])})',f'[網站原文]({item["url"]})']
        for step,label in [(-1,'←'),(1,'→')]:
            other=n+step
            if other in destinations:nav.append(f'[{label} {other}. {plans[other]["title"]}]({rel(dest,destinations[other])})')
        review=plan.get('semantic_review',{})
        review_payload=json.dumps({'title':plan['title'],'blocks':plan['blocks'],'image_labels':plan.get('image_labels',{})},ensure_ascii=False,sort_keys=True)
        agent_reviewed=bool(review) and review.get('source_sha256')==digest(source) and review.get('translation_sha256')==digest(review_payload)
        status='agent-full-text-reviewed' if agent_reviewed else 'full-text-translated-awaiting-human-review'
        header=f'---\ntitle: {json.dumps(plan["title"],ensure_ascii=False)}\nsource: {item["url"]}\nlanguage: zh-TW\nsection: {item["section"]}\nunit: {n}\nsource_unit: {item["source_unit"]}\nsource_id: {item["source_id"]}\ntranslation_status: {status}\nsource_body_sha256: {digest(source)}\n---\n\n'
        note=header+f'# {n}. {plan["title"]}\n\n'+' · '.join(nav)+'\n\n'+target+'\n\n---\n\n'+' · '.join(nav)+'\n'
        dest.write_text(note,encoding='utf-8')
        for url in re.findall(r'\]\(([^\s)]+)',note):
            if urlsplit(url).scheme or url.startswith('#'):continue
            linked=dest.parent/unquote(url.split('#')[0])
            assert linked.resolve() in planned_paths or linked.exists(),(n,url)
        entry={'unit':n,'title':plan['title'],'status':'full_text_translated','human_review':'pending','path':dest.relative_to(ROOT).as_posix(),'source_blocks':len(blocks),'translated_blocks':len(mapping),'preserved_blocks':len(blocks)-len(mapping),'source_sha256':digest(source),'published_sha256':digest(note),'alignment':alignment}
        entry.update(source_body=item['source_body'],source_id=item['source_id'],source_unit=item['source_unit'],plan_path=item['plan_path'])
        entry['agent_full_text_reviewed']=agent_reviewed
        if agent_reviewed:entry['semantic_review']=review
        save(REPORTS/f'chord-{n:02d}-translation.json',entry);results.append(entry)
    rows=[]
    for i in items:
        n=i['unit'];r=next((v for v in results if v['unit']==n),None)
        rows.append({'unit':n,'source_id':i['source_id'],'source_unit':i['source_unit'],'source_body':i['source_body'],'plan_path':i['plan_path'],'title_ja':i['title_ja'],'status':'full_text_translated' if r else 'pending','zh_TW':r['path'] if r else None})
    pending=[r['unit'] for r in rows if r['status']=='pending']
    progress={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':len(items),'full_text_translated':len(results),'human_reviewed':0,'next_unit':pending[0] if pending else None,'status':'in_progress' if pending else 'translated_awaiting_human_review','units':rows}
    progress.update(global_scope=global_scope,global_remaining=global_scope-len(results),agent_full_text_reviewed=sum(r['agent_full_text_reviewed'] for r in results))
    review_pending=[r['unit'] for r in results if not r['agent_full_text_reviewed']]
    progress.update(agent_review_pending=review_pending,next_review_unit=review_pending[0] if review_pending else None)
    save(REPORTS/'chord-translation-progress.json',progress)
    if inventory_path.exists():
        inventory=json.loads(inventory_path.read_text(encoding='utf-8'))
        inventory.update(translated_units=len(results),updated_utc=progress['updated_utc'],agent_full_text_reviewed_units=progress['agent_full_text_reviewed'])
        save(inventory_path,inventory)
    lines=['# 和弦篇｜台灣華語翻譯目錄','','[日文原文目錄](00-和弦篇目錄.md) · [翻譯進度](../_reports/和弦篇台灣華語翻譯進度.md)','','採逐段全文翻譯；保留原文範例、註腳與媒體。已譯篇章仍待人工審校；圖內日文尚未重製。','','| 單元 | 台灣華語譯文 | 日文原文 |','| --- | --- | --- |']
    for i in items:
        n=i['unit'];zh=f'[{plans[n]["title"]}]({rel(INDEX,destinations[n])})' if n in plans else '待翻譯'
        lines.append(f'| {n}（{i["source_id"]}） | {zh} | [{i["title_ja"]}]({rel(INDEX,ROOT/i["ja"])}) |')
    lines.insert(6,f'全篇 {global_scope} 單元，已譯 {len(results)} 篇；本表依閱讀順序列出全部 {len(items)} 篇（爵士等章保留章內編號）。助理逐段原文校訂：{progress["agent_full_text_reviewed"]} 篇。\n')
    INDEX.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    # Keep the existing Japanese capture index intact and add a durable translation entry.
    original_index=ROOT/'04-和弦篇/00-和弦篇目錄.md'
    original_text=original_index.read_text(encoding='utf-8')
    original_text=re.sub(r'目前範圍 1～61 單元，尚未建立繁中譯文。', '目前範圍 1～61 單元；台灣華語翻譯進行中，請見翻譯目錄。',original_text)
    original_text=re.sub(r'\n> 台灣華語翻譯：.*\n', '\n',original_text)
    original_index.write_text(original_text.rstrip()+f'\n\n> 台灣華語翻譯：[翻譯目錄](00-台灣華語翻譯目錄.md)；已逐段全文翻譯 {len(results)}/{global_scope}，待人工審校；目前翻譯目錄列出前 {len(items)} 篇進度。\n',encoding='utf-8')
    for chapter in (ROOT/'04-和弦篇').glob('*/00-章目錄.md'):
        text=chapter.read_text(encoding='utf-8')
        chapter_items=[i for i in items if (ROOT/i['ja']).parents[1]==chapter.parent]
        if chapter_items:
            translated=sum(i['unit'] in plans for i in chapter_items)
            text=re.sub(r'日文全文擷取；保留網站原編號 ([^\n]+?)，尚未翻譯。',
                        lambda m:f'保留網站原編號 {m[1]}；台灣華語全文翻譯 {translated}/{len(chapter_items)} 篇，待人工審校。',text)
            text=re.sub(r'台灣華語全文翻譯 \d+/\d+ 篇，待人工審校。',
                        f'台灣華語全文翻譯 {translated}/{len(chapter_items)} 篇，待人工審校。',text)
        if '00-台灣華語翻譯目錄.md' not in text:
            text=text.rstrip()+'\n\n[台灣華語翻譯目錄](../00-台灣華語翻譯目錄.md)\n'
        chapter.write_text(text,encoding='utf-8')
    home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
    text=re.sub(r'^\| \[04 和弦篇\].*$',f'| [04 和弦篇](04-和弦篇/00-和弦篇目錄.md) | 日文原文共 {global_scope} 篇；[台灣華語翻譯](04-和弦篇/00-台灣華語翻譯目錄.md) {len(results)}/{global_scope} 篇全文已譯，待人工審校 |',text,flags=re.M)
    home.write_text(text,encoding='utf-8')
    readme=ROOT/'README.md';text=readme.read_text(encoding='utf-8')
    text=text.replace('和弦篇已完成前兩階段 1～61 單元的日文原文擷取與驗證，繁中翻譯未開始。',f'和弦篇已完成 1～61 單元的日文擷取與驗證；[台灣華語翻譯](04-和弦篇/00-台灣華語翻譯目錄.md)進行中，實際篇數見翻譯進度。')
    readme.write_text(text,encoding='utf-8')
    next_unit=progress['next_unit']
    report=['# 和弦篇｜台灣華語翻譯進度','',f'範圍：1～61。已逐段全文翻譯 {len(results)}/61；人工審校 0/61；下一篇：{next_unit}。','','[翻譯目錄](../04-和弦篇/00-台灣華語翻譯目錄.md)','','## 翻譯與驗證方式','','以 `_sources/chord/NN-body.md` 為基準，每個空行分隔區塊都有一筆對照紀錄。正文、定義、條列、引文與註腳逐段翻譯，不以摘要代替。音訊、圖片、外部媒體、來源連結與原有錨點保留。圖像內文字未重製。程式核對段落覆蓋、標題層級、條列數、註腳、媒體目的地與本機路徑；結構通過不代表已完成獨立人工語意審校。','','## 續作斷點','',f'下一篇為閱讀序號 {next_unit}。原文與譯稿路徑依 `chord-translation-progress.json` 的 source_body、plan_path 欄位，避免跨章重複編號。逐段翻譯後，執行 `python scripts/publish_chord_translation.py` 發布並更新進度。不要把尚未有譯文的篇章標成完成。','','| 單元 | 已譯區塊 | 保留結構／媒體區塊 | 狀態 |','| --- | ---: | ---: | --- |']
    report += [f'| {r["unit"]} | {r["translated_blocks"]} | {r["preserved_blocks"]} | 全文已譯，待人工審校 |' for r in results]
    translation_next=f'下一待譯篇：{next_unit}。' if next_unit is not None else '沒有待譯篇目。'
    report[2]=f'全篇 {global_scope} 單元，已逐段全文翻譯 {len(results)}/{global_scope}；剩餘 {global_scope-len(results)}。本表列出全部 {len(items)} 篇閱讀順序；source_id 保留章節與章內編號。獨立人工審校 0/{global_scope}；{translation_next}'
    review_note=f'尚待重新逐段原文校訂的閱讀序號：{", ".join(map(str,review_pending))}；下一篇：{progress["next_review_unit"]}。' if review_pending else '全部篇目均已完成助理逐段原文校訂；獨立人工審校仍待進行。'
    report.insert(3,f'\n助理逐段原文校訂：{progress["agent_full_text_reviewed"]} 篇。{review_note}')
    report[report.index('## 續作斷點')+2]=f'{translation_next} {review_note} 原文與譯稿路徑依 `chord-translation-progress.json` 的 source_body、plan_path 欄位。須實際逐段比對並修正後，才可更新 semantic_review；執行發布與驗證。'
    (REPORTS/'和弦篇台灣華語翻譯進度.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in progress.items() if k!='units'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
