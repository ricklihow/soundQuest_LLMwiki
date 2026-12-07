"""Import the explicit full-text gap list, rebuild only affected captures, resume safely."""
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup
import hashlib, json, shutil
import build_chord_advanced as b
from chord_translation_catalog import load_items

ROOT=b.ROOT
def main():
    catalog={i['unit']:i for i in load_items()}
    audit=b.read(b.REPORTS/'chord-source-login-gate-audit.json')
    rows=audit.get('login_gate_sources',[])
    journal_path=b.REPORTS/'chord-login-source-repair.json'
    journal=b.read(journal_path,{'units':{}})
    for row in rows:
        item=catalog[row['unit']];sid=item['source_id'];local=item['source_unit']
        incoming=[];hashes=[]
        for page,url in enumerate(item.get('pages',[item['url']]),1):
            path=ROOT/f'_imports/soundquest-member/{item["section"]}-{local:02d}-p{page}.html'
            raw=path.read_text(encoding='utf-8-sig');soup=BeautifulSoup(raw,'html.parser')
            body=soup.select_one('article .post-content');canonical=soup.select_one('link[rel="canonical"][href]')
            assert body is not None and canonical is not None,path
            assert urlsplit(canonical['href']).path.rstrip('/')==urlsplit(url).path.rstrip('/'),path
            text=body.get_text(' ',strip=True)
            assert 'この記事の続きを読むには、ログインが必要' not in text,path
            hashes.append(hashlib.sha256(text.encode()).hexdigest());incoming.append((page,path,raw))
        assert len(set(hashes))==len(hashes),sid
        if journal['units'].get(sid,{}).get('source_page_hashes')==hashes and journal['units'][sid].get('status')=='rebuilt':
            print(sid+' SKIP',flush=True);continue
        for page,path,raw in incoming:
            name=f'{local:02d}'+('' if page==1 else f'-{page}')+'.html'
            target=ROOT/f'_sources/{item["section"]}'/name
            backup=ROOT/f'_sources/chord-advanced/guest-before-member/{item["section"]}'/name
            backup.parent.mkdir(parents=True,exist_ok=True)
            if target.exists() and not backup.exists():shutil.copy2(target,backup)
            target.write_text(raw,encoding='utf-8')
        journal['units'][sid]={'status':'imported','source_page_hashes':hashes,'html_files':[str(p.relative_to(ROOT)) for _,p,_ in incoming]}
        b.save(journal_path,journal)
        c=b.c;c.SECTION_KEY=item['section'];c.SOURCES=ROOT/f'_sources/{item["section"]}'
        c.PRESERVE_DEFINITION_CONTENT=True;c.SEPARATE_CHORD_SYMBOLS=True;c.PRESERVE_ALL_IMAGES=True;c.RESOLVE_LINKED_IMAGE_PLACEHOLDERS=True
        manifest_path=b.REPORTS/f'{item["section"]}-manifest.json';items=b.read(manifest_path)
        original=next(i for i in items if i['unit']==local)
        print(sid+' CAPTURE',flush=True);c.capture(original,items)
        cap_path=b.REPORTS/f'{item["section"]}-{local:02d}-capture.json';cap=b.read(cap_path)
        assert not cap['failures'] and not cap['missing_text_fragments'],sid
        body_path=c.SOURCES/f'{local:02d}-body.md'
        assert 'この記事の続きを読むには、ログインが必要' not in body_path.read_text(encoding='utf-8'),sid
        cap.update(advanced_pipeline_version=2,authenticated_html_imported=True);b.save(cap_path,cap)
        b.extras(original);b.save(manifest_path,items)
        journal['units'][sid].update(status='rebuilt',pages=len(cap['pages']),assets=len(cap['assets']),body_sha256=hashlib.sha256(body_path.read_bytes()).hexdigest())
        b.save(journal_path,journal)
    b.save(b.REPORTS/'chord-advanced-manifest.json',b.all_items());b.publish();b.checkpoint()
    assert all(x.get('status')=='rebuilt' for x in journal['units'].values())
    audit['repaired_sources']=rows;audit['login_gate_sources']=[];audit['repair_report']=journal_path.relative_to(ROOT).as_posix();b.save(b.REPORTS/'chord-source-login-gate-audit.json',audit)
    print('REBUILT '+str(len(rows))+' units',flush=True)

if __name__=='__main__':main()
