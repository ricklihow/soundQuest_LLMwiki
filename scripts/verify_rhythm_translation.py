"""Check published rhythm translations against their saved source-block alignment."""
from pathlib import Path
from urllib.parse import unquote,urlsplit
from collections import Counter
import json,re,hashlib

ROOT=Path(__file__).resolve().parents[1]
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()

def main():
    progress=json.loads((ROOT/'_reports/rhythm-translation-progress.json').read_text(encoding='utf-8'))
    checked=[];links=0;errors=[]
    for item in progress['units']:
        if not item['zh_TW']:continue
        n=item['unit'];note=ROOT/item['zh_TW'];text=note.read_text(encoding='utf-8')
        report=json.loads((ROOT/f'_reports/rhythm-{n:02d}-translation.json').read_text(encoding='utf-8'))
        source=(ROOT/report.get('source_body',f'_sources/rhythm/{n:02d}-body.md')).read_text(encoding='utf-8').strip()
        blocks=source.split('\n\n')
        if sha(source)!=report['source_sha256']:errors.append(f'{n}: changed source')
        if sha(text)!=report['published_sha256']:errors.append(f'{n}: changed translation')
        if len(blocks)!=report['source_blocks'] or len(report['alignment'])!=len(blocks):errors.append(f'{n}: block coverage')
        plan=json.loads((ROOT/report['plan_path']).read_text(encoding='utf-8'))
        review=plan.get('semantic_review',{})
        payload=json.dumps({'title':plan['title'],'blocks':plan['blocks'],'image_labels':plan.get('image_labels',{})},ensure_ascii=False,sort_keys=True)
        if report.get('agent_full_text_reviewed') and (review.get('source_sha256')!=sha(source) or review.get('translation_sha256')!=sha(payload)):
            errors.append(f'{n}: stale assistant review')
        for k,b in enumerate(blocks):
            if report['alignment'][k]['source_sha256']!=sha(b):errors.append(f'{n}: source block {k}')
        for pattern in [r'!\[[^\]]*\]\(([^\s)]+)',r'\bsrc="([^"]+)"',r'\[\^sq-\d+\]']:
            if Counter(re.findall(pattern,source))!=Counter(re.findall(pattern,text)):errors.append(f'{n}: media/footnotes {pattern}')
        for url in re.findall(r'\]\(([^\s)]+)',text)+re.findall(r'\bsrc="([^"]+)"',text):
            if urlsplit(url).scheme or url.startswith('#'):continue
            links+=1
            if not (note.parent/unquote(url.split('#')[0])).exists():errors.append(f'{n}: broken local link {url}')
        checked.append({'unit':n,'source_blocks':len(blocks),'translated_blocks':report['translated_blocks'],'preserved_blocks':report['preserved_blocks']})
    indexes=[ROOT/'05-節奏篇/00-台灣華語翻譯目錄.md',ROOT/'05-節奏篇/00-節奏篇目錄.md',ROOT/'_reports/節奏篇全文在地化續作斷點.md']
    indexes.extend((ROOT/'05-節奏篇').glob('*/00-章目錄.md'))
    for p in indexes:
        for url in re.findall(r'\]\(([^\s)]+)',p.read_text(encoding='utf-8')):
            if urlsplit(url).scheme or url.startswith('#'):continue
            links+=1
            if not (p.parent/unquote(url.split('#')[0])).exists():errors.append(f'index: {url}')
    result={'passed':not errors,'scope':progress['scope'],'translated':len(checked),'next_unit':progress['next_unit'],'local_references_checked':links,'units':checked,'errors':errors,'limits':'Structure and source alignment only; independent human semantic review is pending.'}
    (ROOT/'_reports/rhythm-translation-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if errors:raise SystemExit(1)

if __name__=='__main__':main()
