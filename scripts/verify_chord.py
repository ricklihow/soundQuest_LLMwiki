"""Audit chord phase 1 against cached HTML text, body structure, assets and links."""
from pathlib import Path
from urllib.parse import unquote,urlsplit,urljoin
from collections import Counter
from datetime import datetime,timezone
import hashlib,json,re,html,sys
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1];REPORTS=ROOT/'_reports';SOURCE=ROOT/'_sources/chord'
def norm(s):
    s=html.unescape(re.sub(r'<[^>]*>','',s))
    return re.sub(r'[\s\\*_`\[\]]','',s)
def media(s):
    return Counter([x.split(' "',1)[0] for x in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',s)]+[x['src'] for x in BeautifulSoup(s,'html.parser').select('img[src]')])
def main():
    global SOURCE
    phase2='--phase2' in sys.argv;first,last=(30,61) if phase2 else (1,29);scope=last-first+1;report_key='chord-phase2' if phase2 else 'chord'
    advanced='--advanced' in sys.argv;capture_key='chord';manifest_key='chord'
    rhythm='--rhythm' in sys.argv
    if advanced:
        import build_chord_advanced as advanced_builder
        spec=advanced_builder.SPECS[sys.argv[sys.argv.index('--advanced')+1]]
        first,last=spec['first'],spec['last'];scope=last-first+1;capture_key=manifest_key=spec['key'];report_key=capture_key;SOURCE=ROOT/'_sources'/capture_key
    if rhythm:
        first,last,scope=1,13,13;capture_key=manifest_key=report_key='rhythm';SOURCE=ROOT/'_sources/rhythm'
    items=[i for i in json.loads((REPORTS/f'{manifest_key}-manifest.json').read_text(encoding='utf-8')) if first<=i['unit']<=last];errors=[];rows=[];refs=0
    if [i['unit'] for i in items]!=list(range(first,last+1)):errors.append(f'Scope differs from {first}-{last}')
    section_folder='05-節奏篇' if rhythm else '04-和弦篇';section_index='00-節奏篇目錄.md' if rhythm else '00-和弦篇目錄.md'
    files=[ROOT/'00-自由派音樂理論.md',ROOT/'README.md',ROOT/section_folder/section_index]+list((ROOT/section_folder).glob('*/00-章目錄.md'))
    for i in items:
        unit_error_start=len(errors)
        n=i['unit'];rp=REPORTS/f'{capture_key}-{n:02d}-capture.json'
        if (advanced or rhythm) and (REPORTS/f'{capture_key}-{n:02d}-error.txt').exists():errors.append(f'{n}: unresolved capture/download error')
        if not rp.exists():errors.append(f'{n}: missing capture report');continue
        cap=json.loads(rp.read_text(encoding='utf-8'));body=(SOURCE/f'{n:02d}-body.md').read_text(encoding='utf-8');note=ROOT/i['ja']
        if not note.exists():errors.append(f'{n}: missing Japanese note');continue
        published=note.read_text(encoding='utf-8');files.append(note)
        if cap['failures'] or cap['missing_text_fragments']:errors.append(f'{n}: capture failures')
        if media(body)!=media(published):errors.append(f'{n}: media mismatch')
        if sum(media(body).values())!=sum(cap['counts'].get(k,0) for k in ['img','audio','video']):errors.append(f'{n}: media count mismatch')
        hs=lambda s:re.findall(r'^(#{2,6}) (.+)$',s,re.M)
        if hs(body)!=hs(published):errors.append(f'{n}: headings changed')
        foot=lambda s:Counter(re.findall(r'\[\^sq-\d+\]',s))
        if foot(body)!=foot(published):errors.append(f'{n}: footnotes changed')
        if len(re.findall(r'^\[\^sq-\d+\]:',body,re.M))!=cap['footnotes']:errors.append(f'{n}: footnote definition count')
        if re.search(r'SQ\w+TOKEN',published):errors.append(f'{n}: unresolved token')
        for a in cap['assets'].values():
            p=ROOT/a['path']
            if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']:errors.append(f'{n}: invalid asset '+a['path'])
        # Compare every original visible text node (including pop-up footnotes),
        # rather than a selection of long Japanese fragments only.
        needles=[];source_headings=0
        for url in cap['pages']:
            suffix='' if url==i['url'] else '-'+urlsplit(url).path.strip('/').split('/')[-1]
            soup=BeautifulSoup((SOURCE/f'{n:02d}{suffix}.html').read_text(encoding='utf-8'),'html.parser');b=soup.select_one('article .post-content')
            if b is None:errors.append(f'{n}: missing cached article body');continue
            for page_link in soup.select('.post-page-numbers[href], .page-links a[href]'):
                linked_page=urljoin(url,page_link['href']).rstrip('/')+'/'
                if linked_page not in cap['pages']:errors.append(f'{n}: uncaptured pagination link {linked_page}')
            for x in b.select('.content-inner,#ez-toc-container,.button-continue,.page-links,script,style'):x.decompose()
            for x in b.select('.easy-footnote'):
                a=x.select_one('a');footnote=BeautifulSoup(a.get('title',''),'html.parser')
                for media_node in footnote.select('audio,video,iframe'):media_node.decompose()
                needles.extend(norm(s) for s in footnote.stripped_strings if len(norm(s))>=4)
                x.decompose()
            source_headings+=len(b.select('h2,h3,h4,h5,h6'))
            # Player fallback URL labels become local media embeds, not prose.
            # Their files, counts and hashes are audited separately above.
            for media_node in b.select('audio,video,iframe'):media_node.decompose()
            needles.extend(norm(s) for s in b.stripped_strings if len(norm(s))>=4)
        clean=norm(body);missing=[s for s,count in Counter(needles).items() if clean.count(s)<count]
        if advanced or rhythm:
            # A guest placeholder is not the linked diagram: verify that the public
            # full-size resource is both downloaded and used as an actual image.
            actual_media=media(body)
            for page_url in cap['pages']:
                suffix='' if page_url==i['url'] else '-'+urlsplit(page_url).path.strip('/').split('/')[-1]
                original=BeautifulSoup((SOURCE/f'{n:02d}{suffix}.html').read_text(encoding='utf-8'),'html.parser').select_one('article .post-content')
                if original is None:continue
                for img in original.select('img[src]'):
                    src=img.get('data-src') or img['src']
                    if 'not-for-guest' not in src and 'dummy-image' not in img.get('class',[]):continue
                    parent=img.find_parent('a',href=True)
                    if not parent:errors.append(f'{n}: unresolvable image placeholder');continue
                    full=urljoin(page_url,parent['href']);asset=cap['assets'].get(full)
                    if not asset or actual_media[asset['relative']]==0:errors.append(f'{n}: missing linked original image {full}')
        if missing:errors.append(f'{n}: missing HTML text nodes ({len(missing)})')
        if len(hs(body))!=source_headings:errors.append(f'{n}: source heading count')
        r={'unit':n,'source_pages':len(cap['pages']),'images':cap['counts']['img'],'audio':cap['counts']['audio'],'video':cap['counts']['video'],'external_media':cap['counts']['iframe'],'assets':len(cap['assets']),'footnotes':cap['footnotes'],'original_text_nodes_checked':len(needles),'missing_text_nodes':missing,'body_sha256':hashlib.sha256(body.encode('utf-8')).hexdigest(),'published_sha256':hashlib.sha256(note.read_bytes()).hexdigest()}
        r['errors']=errors[unit_error_start:];r['passed']=not r['errors']
        r['text_and_structure_passed']=not any('placeholder' not in e and 'linked original image' not in e for e in r['errors'])
        rows.append(r)
    for p in files:
        s=p.read_text(encoding='utf-8');links=re.findall(r'\]\(([^)\s]+)',s)+[x['src'] for x in BeautifulSoup(s,'html.parser').select('img[src]')]
        for link in links:
            if link.startswith(('https:','http:','mailto:','data:')):continue
            name,_,fragment=link.partition('#');target=(p.parent/unquote(name)).resolve() if name else p;refs+=1
            if not target.exists():errors.append(f'Missing path: {p.relative_to(ROOT)} -> {link}')
            elif fragment and target.suffix=='.md':
                dest=target.read_text(encoding='utf-8');ids=re.findall(r'<a id="([^"]+)"',dest)
                heads=[re.sub(r'[*_`]|<[^>]*>','',x).strip() for x in re.findall(r'^#{1,6} (.+)$',dest,re.M)]
                if unquote(fragment) not in heads and fragment not in ids and unquote(fragment) not in [unquote(x) for x in ids]:errors.append('Missing heading '+link)
    totals={k:sum(r[k] for r in rows) for k in ['source_pages','images','audio','video','external_media','assets','footnotes','original_text_nodes_checked']}
    report={'updated_utc':datetime.now(timezone.utc).isoformat(),'passed':not errors and len(rows)==scope,'local_references_passed':not any(e.startswith(('Missing path:','Missing heading ')) for e in errors),'phase':3 if advanced else (2 if phase2 else 1),'scope':scope,'translation_status':'not_started','totals':totals,'local_references_checked':refs,'units':rows,'errors':errors,'limitations':['Original image lettering unchanged','Third-party players and Gateway remain online','No Obsidian UI/playback test','Japanese capture only; no Chinese translation in this phase']}
    (REPORTS/f'{report_key}-verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    if advanced:advanced_builder.checkpoint()
    elif rhythm:
        import build_rhythm
        build_rhythm.checkpoint(items)
    else:
        import build_chord
        if phase2:build_chord.configure_phase2()
        build_chord.checkpoint(items)
    print(json.dumps({k:report[k] for k in ['passed','totals','local_references_checked','errors']},ensure_ascii=True,indent=2))
    if not report['passed']:raise SystemExit(1)
if __name__=='__main__':main()
