"""Publish manually translated, source-aligned rhythm blocks; never infer completeness from files."""
from pathlib import Path
from collections import Counter
from urllib.parse import quote, unquote, urlsplit
from datetime import datetime, timezone
import hashlib, json, re, os

ROOT=Path(__file__).resolve().parents[1]
REPORTS=ROOT/'_reports'
INDEX=ROOT/'05-節奏篇/00-台灣華語翻譯目錄.md'

def digest(text): return hashlib.sha256(text.encode('utf-8')).hexdigest()
def rel(origin,target): return quote(os.path.relpath(target,origin.parent).replace('\\','/'),safe='/.-_')
def save(path,data): path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def load_items():
    items=json.loads((REPORTS/'rhythm-manifest.json').read_text(encoding='utf-8'))
    for i in items:
        n=i['unit']
        i.update(source_unit=n,source_id='rhythm',source_body=f'_sources/rhythm/{n:02d}-body.md',plan_path=f'_translations/rhythm/{n:02d}.json')
    return items

def main():
    items=load_items()
    inventory_path=REPORTS/'rhythm-all-chapters-inventory.json'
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
            # Keep reviewed image notes separate from the prose review payload.
            for caption in plan.get('image_annotations',{}).get(str(k),[]):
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
        nav=[f'[節奏篇翻譯目錄]({rel(dest,INDEX)})',f'[日文對照]({rel(dest,ROOT/item["ja"])})',f'[網站原文]({item["url"]})']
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
        save(REPORTS/f'rhythm-{n:02d}-translation.json',entry);results.append(entry)
    index=INDEX
    by_unit={r['unit']:r for r in results}
    rows=[dict(unit=i['unit'],title_ja=i['title_ja'],source_body=i['source_body'],plan_path=i['plan_path'],zh_TW=by_unit.get(i['unit'],{}).get('path'),status='full_text_translated' if i['unit'] in by_unit else 'pending') for i in items]
    pending=[i['unit'] for i in rows if i['status']=='pending']
    progress=dict(updated_utc=datetime.now(timezone.utc).isoformat(),scope=13,full_text_translated=len(results),agent_full_text_reviewed=sum(r['agent_full_text_reviewed'] for r in results),human_reviewed=0,next_unit=pending[0] if pending else None,status='in_progress' if pending else 'translated_awaiting_human_review',units=rows)
    save(ROOT/'_reports/rhythm-translation-progress.json',progress)
    lines=['# 節奏篇｜台灣華語翻譯目錄','',f'全文已譯 {len(results)}/13；助理逐段原文校訂 {progress["agent_full_text_reviewed"]}/13；獨立人工審校 0/13。','', '[日文原文目錄](00-節奏篇目錄.md)','','| 單元 | 原文 | 台灣華語全文 |','| --- | --- | --- |']
    for i in items:
        n=i['unit'];r=by_unit.get(n)
        translated=f'[{r["title"]}]({rel(index,ROOT/r["path"])})' if r else '待翻譯'
        lines.append(f'| {n} | [{i["title_ja"]}]({rel(index,ROOT/i["ja"])}) | {translated} |')
    index.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    original=ROOT/'05-節奏篇/00-節奏篇目錄.md';text=original.read_text(encoding='utf-8')
    text=re.sub(r'\n> 台灣華語翻譯：[^\n]*','',text)
    text=text.replace('兩章共 13 單元；保留原網站編號，尚未進行繁中翻譯。',f'兩章共 13 單元；保留原網站編號，台灣華語全文已譯 {len(results)}/13，待人工審校。')
    text=re.sub(r'台灣華語全文已譯 \d+/13，待人工審校。',f'台灣華語全文已譯 {len(results)}/13，待人工審校。',text)
    original.write_text(text.rstrip()+f'\n\n> 台灣華語翻譯：[翻譯目錄](00-台灣華語翻譯目錄.md)，全文已譯 {len(results)}/13，待人工審校。\n',encoding='utf-8')
    home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
    text=re.sub(r'^\| \[05 節奏篇\].*$',f'| [05 節奏篇](05-節奏篇/00-節奏篇目錄.md) | 日文全文 13 篇；[台灣華語翻譯](05-節奏篇/00-台灣華語翻譯目錄.md) {len(results)}/13 篇全文已譯，助理校訂 {progress["agent_full_text_reviewed"]}/13，待人工審校 |',text,flags=re.M)
    home.write_text(text,encoding='utf-8')
    checkpoint=ROOT/'_reports/節奏篇全文在地化續作斷點.md'
    next_note=f'下一單元：{progress["next_unit"]}。其餘單元尚未翻譯，不視為完成。' if pending else '第 1～13 單元全文翻譯均已發布，沒有待譯單元；獨立人工審校待辦。'
    image_units=[i['unit'] for i in items if plans.get(i['unit'],{}).get('image_annotations') or plans.get(i['unit'],{}).get('image_annotation_review')=='no_translatable_text']
    image_note=f'圖片處理：保留原圖，於圖下補入台灣華語譯註；已處理 {len(image_units)}/13 單元。詳見 [圖片譯註進度](節奏篇圖片台灣華語譯註進度.md)。' if image_units else '圖片內文字待盤點；依使用者決定，保留原圖並於圖下加台灣華語譯註，不重製圖片。'
    checkpoint.write_text(f'''# 節奏篇全文在地化續作斷點

全文已發布 {len(results)}/13；助理逐段原文校訂 {progress['agent_full_text_reviewed']}/13；獨立人工審校 0/13。
{next_note}

原文：`_sources/rhythm/NN-body.md`；逐段譯稿：`_translations/rhythm/NN.json`。
原始 HTML 保存在 `_sources/rhythm`；13 單元共 22 個原網站分頁。
正文、註腳、引文須全文翻譯；書目保留可查核原名。
{image_note}
媒體與註腳、原有錨點及連結目的地必須保留；結構驗證不等同獨立人工語意審校。

發布：`python scripts/publish_rhythm_translation.py`
驗證：`python scripts/verify_rhythm_translation.py`

[翻譯目錄](../05-節奏篇/00-台灣華語翻譯目錄.md)
''',encoding='utf-8')
    print(json.dumps({k:v for k,v in progress.items() if k!='units'},ensure_ascii=False))

if __name__=='__main__':main()
