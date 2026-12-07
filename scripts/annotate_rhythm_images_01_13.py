"""Install visually checked captions; retain them in the publishing plans."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
def digest(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def main():
    data=json.loads((ROOT/'scripts/rhythm_01_13_notes.json').read_text(encoding='utf-8'))
    rows={};before={};plans={};notes={}
    progress=json.loads((ROOT/'_reports/rhythm-translation-progress.json').read_text(encoding='utf-8'))
    all_before={x['zh_TW']:(ROOT/x['zh_TW']).read_text(encoding='utf-8') for x in progress['units'] if x['zh_TW']}
    for n in range(1,14):
        row=json.loads((ROOT/f'_reports/rhythm-{n:02d}-translation.json').read_text(encoding='utf-8'))
        rows[n]=row;before[n]=all_before[row['path']]
        assert digest(before[n])==row['published_sha256']
        plans[n]=json.loads((ROOT/row['plan_path']).read_text(encoding='utf-8'))
        assert not plans[n].get('image_annotations'),f'{n}: already annotated'
        plans[n]['image_annotation_review']='assistant_visually_checked' if n!=8 else 'no_translatable_text'
        notes[n]=[]
    for n,suffix,title,text in data:
        source=(ROOT/rows[n]['source_body']).read_text(encoding='utf-8').strip().split('\n\n')
        matches=[(i,b) for i,b in enumerate(source) if suffix in b and ('![' in b or '<img' in b)]
        assert matches,(n,suffix)
        for occurrence,(i,block) in enumerate(matches,1):
            asset=re.search(r'(_assets/[^/]+/[^\s)"<>]*'+re.escape(suffix)+')',block).group(1)
            heading=title+(f'（第 {occurrence} 處）' if len(matches)>1 else '')
            annotation='\n'.join(['> [!note] 圖內文字譯註｜'+heading]+['> '+line if line else '>' for line in text.splitlines()])+f'\n> <!-- sq-image-note: rhythm-{n:02d}-{i} -->'
            plans[n].setdefault('image_annotations',{}).setdefault(str(i),[]).append(annotation)
            notes[n].append({'source_block':i,'asset':asset,'asset_sha256':hashlib.sha256((ROOT/asset).read_bytes()).hexdigest(),'annotation':annotation,'review':'assistant_visually_checked_against_original','independent_human_reviewed':False})
    # Commit plans only after all source positions and current versions validate.
    for n,plan in plans.items():
        (ROOT/rows[n]['plan_path']).write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    subprocess.run([sys.executable,'scripts/publish_rhythm_translation.py'],cwd=ROOT,check=True)
    for path,old in all_before.items():
        new=(ROOT/path).read_text(encoding='utf-8')
        n=next((n for n,r in rows.items() if r['path']==path),None)
        if n is not None:
            for a in notes[n]:
                assert new.count(a['annotation'])==1
                new=new.replace('\n\n'+a['annotation'],'',1)
        assert new==old,f'Unexpected prose change: {path}'
    inventory=[];annotated={a['asset'] for group in notes.values() for a in group}
    for n in range(1,14):
        for asset in json.loads((ROOT/'_reports/previews/rhythm/01-13-inventory.json').read_text(encoding='utf-8'))[str(n)]:
            p=ROOT/asset
            if not p.is_file():continue
            asset=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':asset,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'status':'annotated' if asset in annotated else 'no_translatable_explanatory_text','inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'rhythm','units':list(range(1,14)),'updated_utc':datetime.now(timezone.utc).isoformat(),'status':'completed','asset_files_inspected':len(inventory),'annotations_added':sum(map(len,notes.values())),'units_detail':[{'unit':n,'published':rows[n]['path'],'plan':rows[n]['plan_path'],'previous_published_sha256':digest(before[n]),'annotations':notes[n]} for n in rows],'inventory':inventory,'verification':{'prior_prose_recovered_exactly':True,'unrelated_published_units_unchanged':True,'duplicate_annotations':0},'limits':['助理目視核對，非獨立人工審校。','未在 Obsidian 實際逐頁檢視。']}
    (ROOT/'_translations/image-annotations/rhythm-01-13.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))
if __name__=='__main__':main()
