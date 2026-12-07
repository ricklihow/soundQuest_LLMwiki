"""Repair a redirected legacy lesson without rewriting other notes or chapter indexes."""
import json,re,hashlib,os
from urllib.parse import urlsplit
import build_chord as b
c=b.c;ROOT=b.ROOT;R=b.REPORTS
def main():
 manifest=R/'chord-manifest.json';items=json.loads(manifest.read_text(encoding='utf-8'));i=next(x for x in items if x['unit']==31)
 c.PRESERVE_ALL_IMAGES=True;c.RESOLVE_LINKED_IMAGE_PLACEHOLDERS=True
 c.capture(i,items);b.localize_download_links([i])
 report=R/'chord-31-capture.json';cap=json.loads(report.read_text(encoding='utf-8'));cap['chord_pipeline_version']=1;cap['canonical_url_repaired']=True;b.save(report,cap)
 aliases={}
 for key in ['intro','prerequisite','melody','chord','chord-jazz','chord-classical','chord-cross-school']:
  p=R/f'{key}-manifest.json'
  if not p.exists():continue
  for other in (items if key=='chord' else json.loads(p.read_text(encoding='utf-8'))):
   for u in [other['url'],other.get('source_url',other['url'])]:aliases[urlsplit(u).path.rstrip('/')]=other
 def rewrite(m):
  u=m[0];p=urlsplit(u);other=aliases.get(p.path.rstrip('/')) if p.netloc=='soundquest.jp' else None
  return b.rel(i['ja'],other['ja']) if other and not p.fragment and (ROOT/other['ja']).exists() else u
 body=re.sub(r'https?://[^\s)"<>]+',rewrite,(b.SOURCE/'31-body.md').read_text(encoding='utf-8'))
 nav=[f'[和弦篇目錄]({b.rel(i["ja"],b.INDEX)})',f'[網站原文]({i["url"]})']
 for n,label in [(30,'←'),(32,'→')]:
  other=next(x for x in items if x['unit']==n);nav.append(f'[{label} {n}. {other["title_ja"]}]({b.rel(i["ja"],other["ja"])})')
 front=f'---\ntitle: {json.dumps(i["title_ja"],ensure_ascii=False)}\nsource: {i["url"]}\nlanguage: ja\nsection: chord\nunit: 31\nsource_page_count: {len(i["pages"])}\ntranslation_status: not-started\n---\n\n'
 (ROOT/i['ja']).write_text(front+f'# 31. {i["title_ja"]}\n\n'+' · '.join(nav)+'\n\n'+body.strip()+'\n\n---\n\n'+' · '.join(nav)+'\n',encoding='utf-8')
 temp=manifest.with_suffix('.repair.tmp');temp.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8');temp.replace(manifest)
 print(json.dumps({'unit':31,'canonical_url':i['url'],'pages':i['pages'],'assets':len(cap['assets']),'missing_fragments':cap['missing_text_fragments']},ensure_ascii=False))
if __name__=='__main__':main()
