from pathlib import Path
import json,subprocess,sys
R=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,'scripts/prepare_rhythm_01_13_notes.py'],cwd=R,check=True)
rows=json.loads((R/'scripts/rhythm_01_13_notes.json').read_text(encoding='utf-8'))
text=next(x[3] for x in rows if x[0]==6 and x[1]=='R1-synco-gunjo.svg')
p=R/'_translations/image-annotations/rhythm-01-13.json'
a=json.loads(p.read_text(encoding='utf-8'))
u=next(u for u in a['units_detail'] if u['unit']==6)
note=next(x for x in u['annotations'] if x['asset'].endswith('R1-synco-gunjo.svg'))
old=note['annotation'];new=old.split('\n')[0]+'\n> '+text+'\n'+old.split('\n')[-1]
planpath=R/u['plan'];plan=json.loads(planpath.read_text(encoding='utf-8'))
plan['image_annotations'][str(note['source_block'])]=[new if x==old else x for x in plan['image_annotations'][str(note['source_block'])]]
note['annotation']=new
planpath.write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run([sys.executable,'scripts/publish_rhythm_translation.py'],cwd=R,check=True)
