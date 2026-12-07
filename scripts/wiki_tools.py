"""Dependency-free local wiki search, source freshness checks, and structural lint."""
from pathlib import Path
from urllib.parse import unquote,urlsplit
from collections import Counter
import argparse,hashlib,json,re,sys
R=Path(__file__).resolve().parents[1]
W=R/'wiki'
def read(p):return p.read_text(encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def props(s):
 if not s.startswith('---\n'):return {}
 front=s.split('\n---',1)[0][4:];out={}
 for line in front.splitlines():
  k,sep,v=line.partition(': ')
  if sep:
   try:out[k]=json.loads(v)
   except json.JSONDecodeError:out[k]=v
 return out
def manifest():return json.loads(read(W/'_meta/source-manifest.json'))
def freshness():
 a=manifest();changes=[]
 for name,h in a['input_hashes'].items():
  p=R/name
  if not p.exists() or sha(p)!=h:changes.append(name)
 affected=[]
 for r in a['sources']:
  if any(r[k] in changes for k in ('translated','japanese','raw')):
   pages=[]
   for p in W.rglob('*.md'):
    if r['id'] in props(read(p)).get('source_ids',[]):pages.append(p.relative_to(R).as_posix())
   affected.append({'id':r['id'],'related_pages':pages})
 return {'input_files_checked':len(a['input_hashes']),'changed_inputs':changes,'affected_sources':affected}
def lint():
 a=manifest();known={r['id'] for r in a['sources']};paths=sorted(W.rglob('*.md'));inbound=Counter();errors=[];links=0;bytype=Counter()
 for p in paths:
  s=read(p);m=props(s)
  if p.name not in ('AGENTS.md','README.md'):
   if any(k not in m for k in ('title','type','created','updated','source_ids','review_status')):errors.append(f'missing properties: {p.relative_to(R)}')
   bytype[m.get('type','missing')]+=1
   for sid in m.get('source_ids',[]):
    if sid not in known:errors.append(f'unknown source: {p.relative_to(R)} {sid}')
   if m.get('type') in ('concepts','comparisons','queries','syntheses','entity','issue','topic') and not m.get('source_ids'):errors.append(f'no supporting sources: {p.relative_to(R)}')
   if m.get('review_status')!='awaiting_human_review':errors.append(f'unexpected review status: {p.relative_to(R)}')
  for url in re.findall(r'\]\(([^\s)]+)',s):
   u=urlsplit(url)
   if u.scheme or url.startswith('#'):continue
   target=(p.parent/unquote(u.path)).resolve();links+=1
   if not target.exists():errors.append(f'broken link: {p.relative_to(R)} -> {url}')
   if target.suffix=='.md' and target.is_relative_to(W.resolve()):inbound[target]+=1
  if re.search(r'SQPROTECTED\d+TOKEN',s):errors.append(f'unresolved media: {p.relative_to(R)}')
  if m.get('type')=='source':
   sid=m['source_ids'][0]
   if p.stem!=sid:errors.append(f'bad source card ID: {p.name}')
   r=next(x for x in a['sources'] if x['id']==sid)
   for key in ('translated','japanese','raw'):
    dest=(R/r[key]).resolve()
    if dest not in {(p.parent/unquote(urlsplit(u).path)).resolve() for u in re.findall(r'\]\(([^\s)]+)',s) if not urlsplit(u).scheme}:errors.append(f'{sid}: missing {key} citation')
  elif m.get('source_ids'):
   for sid in m['source_ids']:
    # Every supporting source must be accessible through at least one page
    # link or the source-card catalog, not just hidden metadata.
    if m.get('type') in ('concepts','comparisons','queries','syntheses','entity') and f'{sid}.md' not in s:errors.append(f'{p.name}: source only in metadata: {sid}')
 for p in paths:
  if p.name not in ('index.md','README.md') and not inbound[p.resolve()]:errors.append(f'orphan page: {p.relative_to(R)}')
 if bytype['source']!=191:errors.append(f'source coverage: {bytype["source"]}/191')
 fresh=freshness()
 if fresh['changed_inputs']:errors.append('source snapshots changed; inspect status output')
 result={'passed':not errors,'markdown_files':len(paths),'by_type':dict(bytype),'source_cards':bytype['source'],'local_links_checked':links,'orphan_pages':[str(p.relative_to(R)) for p in paths if p.name not in ('index.md','README.md') and not inbound[p.resolve()]],**fresh,'errors':errors,'limits':'Structure, provenance and freshness only; not a complete semantic review or Obsidian visual acceptance.'}
 (W/'_meta/lint-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(result,ensure_ascii=False,indent=2))
 return 0 if result['passed'] else 1
def search(query,limit):
 words=re.findall(r'[A-Za-z][A-Za-z0-9/-]*|[\u3400-\u9fff]+',query.lower())
 terms=set()
 for w in words:
  terms.add(w)
  if re.fullmatch(r'[\u3400-\u9fff]+',w) and len(w)>2:terms.update(w[i:i+2] for i in range(len(w)-1))
 found=[]
 for p in W.rglob('*.md'):
  if p.name in ('AGENTS.md','README.md','index.md','log.md'):continue
  s=read(p);m=props(s);body=s.split('\n---\n',1)[-1];title=str(m.get('title',p.stem)).lower();low=body.lower()
  matched=[t for t in terms if t in low or t in title]
  if not matched:continue
  score=sum((12 if t in title else 0)+min(low.count(t),5) for t in matched)
  if m.get('type') in ('concepts','comparisons','queries'):score+=3
  if query.lower() in title:score+=20
  lines=[x for x in body.splitlines() if len(x)>25 and not x.startswith(('#','>','- [')) and any(t in x.lower() for t in matched)]
  found.append({'score':score,'title':m.get('title',p.stem),'path':str(p.resolve()),'snippet':(lines[0] if lines else title)[:220]})
 found.sort(key=lambda x:(-x['score'],x['path']))
 print(json.dumps(found[:limit],ensure_ascii=False,indent=2))
 return 0
def main():
 parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='cmd',required=True)
 sub.add_parser('lint');sub.add_parser('status');q=sub.add_parser('search');q.add_argument('query');q.add_argument('--limit',type=int,default=8)
 args=parser.parse_args()
 if args.cmd=='lint':return lint()
 if args.cmd=='status':print(json.dumps(freshness(),ensure_ascii=False,indent=2));return 0
 return search(args.query,max(1,min(args.limit,50)))
if __name__=='__main__':sys.exit(main())
