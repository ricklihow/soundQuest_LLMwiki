"""Check saved caption plans, publication placement, and original asset hashes."""
from pathlib import Path
import hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def main():
    units=[];assets=set();count=0
    for path in sorted((ROOT/'_translations/image-annotations').glob('rhythm-*-*.json')):
        report=json.loads(path.read_text(encoding='utf-8'))
        for a in report['inventory']:
            assert hashlib.sha256((ROOT/a['asset']).read_bytes()).hexdigest()==a['sha256'],a['asset']
            assets.add(a['asset'])
        for u in report['units_detail']:
            n=u['unit'];assert n not in units;units.append(n)
            plan=json.loads((ROOT/u['plan']).read_text(encoding='utf-8'))
            text=(ROOT/u['published']).read_text(encoding='utf-8');clean=text
            for a in u['annotations']:
                annotation=a['annotation'];assert text.count(annotation)==1
                assert annotation in plan['image_annotations'][str(a['source_block'])]
                pos=text.index(annotation);prefix=text[:pos].rstrip()
                # A source media group may contain several diagrams, followed
                # by one caption per diagram. Skip only this block's exact,
                # saved sibling captions when locating its original media.
                siblings=plan['image_annotations'][str(a['source_block'])]
                while True:
                    sibling=next((s for s in siblings if prefix.endswith('\n\n'+s)),None)
                    if sibling is None: break
                    prefix=prefix[:-(len(sibling)+2)].rstrip()
                previous=prefix.split('\n\n')[-1]
                # Some source blocks group the diagram and its audio on
                # consecutive lines. Keep this original media group intact.
                assert Path(a['asset']).name in previous,(n,a['asset'],'not below image/media group')
                clean=clean.replace('\n\n'+annotation,'',1);count+=1
                assert hashlib.sha256((ROOT/a['asset']).read_bytes()).hexdigest()==a['asset_sha256']
            assert sha(clean)==u['previous_published_sha256'],n
    result={'passed':True,'units_checked':sorted(units),'image_files_checked':len(assets),'annotations_checked':count,'prior_prose_recovered_exactly':True,'errors':[],'limits':'Caption placement and file integrity; not independent human semantic review.'}
    (ROOT/'_reports/rhythm-image-annotation-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
