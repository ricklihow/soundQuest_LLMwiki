from pathlib import Path
from urllib.parse import urlsplit,unquote
import hashlib,json,re
R=Path(__file__).resolve().parents[1]
OUT=R/'_reports/human-review/intro'
a=json.loads((OUT/'review-manifest.json').read_text(encoding='utf-8'))
errors=[];links=0
for p,h in a['source_file_hashes'].items():
 if hashlib.sha256((R/p).read_text(encoding='utf-8').encode('utf-8')).hexdigest()!=h: errors.append('changed input: '+p)
for u in a['units']:
 s=(R/u['review_copy']).read_text(encoding='utf-8')
 ids=re.findall(r'^## 區塊 (\d+)$',s,re.M)
 if list(map(int,ids))!=list(range(u['source_blocks'])): errors.append(f"{u['unit']}: block coverage")
 if s.count('- [ ] 人工核對完成')!=u['source_blocks']:errors.append(f"{u['unit']}: checkbox coverage")
 if re.search(r'SQPROTECTED\d+TOKEN',s):errors.append(f"{u['unit']}: unresolved token")
 if s.count('圖內文字譯註｜')!=u['image_annotations']:errors.append(f"{u['unit']}: image-note coverage")
for p in OUT.glob('*.md'):
 s=p.read_text(encoding='utf-8')
 for url in re.findall(r'\]\(([^\s)]+)',s)+re.findall(r'(?:src|href)="([^"]+)"',s):
  u=urlsplit(url)
  if u.scheme or url.startswith('#'):continue
  links+=1
  if not (p.parent/unquote(u.path)).exists():errors.append(f'{p.name}: missing {url}')
assert a['human_reviewed']==0 and all(u['human_status']=='pending' and u['reviewer'] is None for u in a['units'])
result={'passed':not errors,'prepared_units':len(a['units']),'blocks':a['total_blocks'],'image_annotations':a['image_annotations'],'issues':len(a['issues']),'local_references_checked':links,'original_files_unchanged':not any(x.startswith('changed input:') for x in errors),'human_reviewed':0,'errors':errors,'limits':'Structural verification of review copies; does not constitute human or new full AI semantic approval.'}
(OUT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False))
assert not errors
