"""Audit downloaded bytes, bilingual structure, footnotes, and local paths."""
from pathlib import Path
from collections import Counter
from urllib.parse import unquote,urlsplit
import re,json,hashlib,sys
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
SECTION_KEY=sys.argv[1] if len(sys.argv)>1 else 'intro'
if SECTION_KEY not in ['intro','prerequisite','melody']:raise ValueError('Unknown section')
ITEMS=json.loads((ROOT/f'_reports/{SECTION_KEY}-manifest.json').read_text(encoding='utf-8'))

def media(text):
    # Markdown image titles may be localized; compare the file URL, not its title.
    result=[x.split(' "',1)[0] for x in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',text)]
    result.extend(x['src'] for x in BeautifulSoup(text,'html.parser').select('img[src]'))
    return Counter(result)

def verify():
    errors=[];lessons=[]
    files=[ROOT/'00-自由派音樂理論.md',ROOT/'README.md',ROOT/'01-序論/00-序論目錄.md']
    if (ROOT/'02-準備篇/00-準備篇目錄.md').exists():files.append(ROOT/'02-準備篇/00-準備篇目錄.md')
    if SECTION_KEY=='melody':files.extend(sorted((ROOT/'03-旋律篇').rglob('00-*.md')))
    for item in ITEMS:
        i=item['unit'];cap=json.loads((ROOT/f'_reports/{SECTION_KEY}-{i:02d}-capture.json').read_text(encoding='utf-8'))
        source=(ROOT/f'_sources/{SECTION_KEY}/{i:02d}-body.md').read_text(encoding='utf-8')
        translated=(ROOT/item['zh']).read_text(encoding='utf-8')
        ja=(ROOT/item['ja']).read_text(encoding='utf-8')
        if media(source)!=media(translated):errors.append(f'Unit {i}: media mismatch')
        if media(source)!=media(ja):errors.append(f'Unit {i}: source media mismatch')
        if sum(media(source).values())!=cap['counts']['img']+cap['counts']['audio']+cap['counts'].get('video',0):errors.append(f'Unit {i}: capture media count mismatch')
        refs=lambda t:Counter(re.findall(r'\[\^sq-\d+\]',t))
        if refs(source)!=refs(translated):errors.append(f'Unit {i}: footnote mismatch')
        defs=re.findall(r'^\[\^(sq-\d+)\]:',translated,re.M)
        if len(defs)!=len(set(defs)) or len(defs)!=cap['footnotes']:errors.append(f'Unit {i}: footnote definition mismatch')
        headings=lambda t:Counter(len(h) for h in re.findall(r'^(#{2,6}) ',t,re.M))
        if headings(source)!=headings(translated):errors.append(f'Unit {i}: heading mismatch')
        if re.search(r'SQ(?:PROTECTED|KEEP|FOOTNOTE|AUDIO)\w*TOKEN',translated+ja):errors.append(f'Unit {i}: unresolved token')
        if cap['missing_text_fragments'] or cap['failures']:errors.append(f'Unit {i}: capture checks failed')
        for url,asset in cap['assets'].items():
            path=ROOT/asset['path']
            if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest()!=asset['sha256']:errors.append(f'Invalid asset: {path}')
        # Check URL preservation before language-specific internal-link rewriting.
        draft=(ROOT/f'_sources/{SECTION_KEY}/{i:02d}-zh-draft.md').read_text(encoding='utf-8')
        protected=json.loads((ROOT/f'_sources/{SECTION_KEY}/{i:02d}-protected.json').read_text(encoding='utf-8'))
        for key,value in protected.items():draft=draft.replace(key,value)
        urls=lambda t:Counter(re.findall(r'https?://[^\s)"<>]+',t))
        if urls(source)!=urls(draft):errors.append(f'Unit {i}: source URLs not preserved')
        lessons.append({'unit':i,'source_pages':len(cap['pages']),'image_references':cap['counts']['img'],'audio_references':cap['counts']['audio'],'video_references':cap['counts'].get('video',0),'external_media':cap['counts']['iframe'],'unique_asset_files':len(cap['assets']),'footnotes':cap['footnotes'],'source_text_fragments_checked':cap['text_fragments_checked'],'heading_count':cap['headings']})
        files.extend([ROOT/item['zh'],ROOT/item['ja']])
    checked=0;internal_fragments=0
    for file in files:
        if not file.exists():errors.append(f'Missing note: {file}');continue
        text=file.read_text(encoding='utf-8')
        paths=re.findall(r'\]\(([^)\s]+)',text)
        paths.extend(x['src'] for x in BeautifulSoup(text,'html.parser').select('img[src]'))
        for link in paths:
            if link.startswith(('http:','https:','mailto:','data:')):continue
            path,_,fragment=link.partition('#')
            target=(file.parent/unquote(path)).resolve() if path else file
            checked+=1
            if not target.exists():errors.append(f'Broken reference: {file.relative_to(ROOT)} -> {link}')
            elif fragment and target.suffix=='.md':
                internal_fragments+=1
                target_text=target.read_text(encoding='utf-8')
                heads=[re.sub(r'[*_`]|<[^>]*>','',h).strip() for h in re.findall(r'^#{1,6} (.+)$',target_text,re.M)]
                if unquote(fragment) not in heads:errors.append(f'Broken heading: {link}')
    total=lambda key:sum(x[key] for x in lessons)
    report={'passed':not errors,'section':SECTION_KEY,'lessons':lessons,'totals':{key:total(key) for key in ['source_pages','image_references','audio_references','video_references','external_media','unique_asset_files','footnotes','source_text_fragments_checked','heading_count']},'local_references_checked':checked,'local_heading_links_checked':internal_fragments,'errors':errors,'limitations':['No Obsidian UI rendering or playback verification','Original image lettering remains unchanged','External media and website interaction need internet','Structural checks do not independently certify translation accuracy']}
    (ROOT/f'_reports/{SECTION_KEY}-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True,indent=2))
    if errors:raise SystemExit(1)

if __name__=='__main__':verify()
