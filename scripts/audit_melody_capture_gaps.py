"""Read-only retrospective audit of melody guest placeholders, pagination and media counts."""
from pathlib import Path
from urllib.parse import urlsplit,urljoin
from collections import Counter
from datetime import datetime,timezone
from bs4 import BeautifulSoup
import json,re
from verify_chord import media
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'_reports';S=ROOT/'_sources/melody'
def main():
 items=json.loads((R/'melody-manifest.json').read_text(encoding='utf-8'));gaps=[];pagination=[];mismatches=[];resolved=0;page_count=0;scanned=0
 for i in items:
  n=i['unit'];cap=json.loads((R/f'melody-{n:02d}-capture.json').read_text(encoding='utf-8'));body=(S/f'{n:02d}-body.md').read_text(encoding='utf-8');actual=media(body)
  expected=sum(cap['counts'].get(k,0) for k in ['img','audio','video'])
  if sum(actual.values())!=expected:mismatches.append({'unit':n,'expected':expected,'actual':sum(actual.values())})
  for idx,url in enumerate(cap['pages'],1):
   suffix='' if idx==1 else '-'+urlsplit(url).path.strip('/').split('/')[-1];file=S/f'{n:02d}{suffix}.html'
   soup=BeautifulSoup(file.read_text(encoding='utf-8'),'html.parser');b=soup.select_one('article .post-content');page_count+=1
   for a in soup.select('.post-page-numbers[href],.page-links a[href]'):
    target=urljoin(url,a['href']).rstrip('/')+'/'
    if target not in cap['pages']:pagination.append({'unit':n,'source_page':url,'missing_page':target})
   if b is None:raise ValueError(f'{n}: missing cached article body')
   for x in b.select('.content-inner,#ez-toc-container,.button-continue,.page-links,script,style'):x.decompose()
   containers=[('body',b)]
   for f in b.select('.easy-footnote a[title]'):containers.append(('footnote',BeautifulSoup(f['title'],'html.parser')))
   for location,container in containers:
    for img in container.select('img[src]'):
     scanned+=1;src=img.get('data-src') or img['src']
     if 'not-for-guest' not in src and 'dummy-image' not in img.get('class',[]):continue
     parent=img.find_parent('a',href=True);full=urljoin(url,parent['href']) if parent else None;a=cap.get('assets',{}).get(full,{})
     if a and actual[a['relative']]>0:resolved+=1;continue
     h=img.find_previous(['h2','h3','h4','h5','h6'])
     gaps.append({'unit':n,'title':i['title_ja'],'page':idx,'url':url,'kind':'video_or_embed' if 'video' in src else 'image','heading':h.get_text(' ',strip=True) if h else location,'alt':img.get('alt',''),'linked_url':full,'note':i['ja']})
 result={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':len(items),'cached_pages_checked':page_count,'image_occurrences_checked':scanned,'member_media_gap_occurrences':len(gaps),'units_with_member_media_gaps':sorted({x['unit'] for x in gaps}),'resolved_linked_placeholder_occurrences':resolved,'missing_pagination_links':pagination,'media_count_mismatches':mismatches,'member_media_gaps':gaps,'limits':['Based on retained HTML snapshots, not a newly authenticated website comparison.','This audit does not certify full Taiwanese Mandarin translation; melody translations remain drafts requiring paragraph review.']}
 (R/'melody-capture-gap-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 lines=['# 旋律篇｜會員媒體、分頁及媒體數量回溯檢查','',f'檢查 {len(items)} 篇、{page_count} 個既存 HTML 分頁、{scanned} 個圖片出現位置（含註腳）。','',f'- 尚未補齊的訪客占位：{len(gaps)} 處，涉及 {len(result["units_with_member_media_gaps"])} 篇。',f'- 未擷取的分頁連結：{len(pagination)} 處。',f'- 媒體數量不一致：{len(mismatches)} 篇。','','本報告以當時保存的 HTML 快照為準，未與目前網站的會員登入版本全面比對。繁中譯文仍是待逐段完整性校訂的初稿，本檢查不能作為逐篇完整翻譯的證明。','','## 會員媒體位置','','| 單元 | 分頁 | 類型 | 位置／圖說 | 原頁 |','| --- | --- | --- | --- | --- |']
 clean=lambda t:t.replace('|','／').replace('\n',' ')
 lines += [f'| {x["unit"]} | {x["page"]} | {x["kind"]} | {clean(x["heading"]+" / "+x["alt"])} | [原頁]({x["url"]}) |' for x in gaps]
 if not gaps:lines+=['','未發現未補齊的訪客占位圖片或影片。']
 lines+=['','## 分頁與媒體數量','', '```json',json.dumps({'missing_pagination_links':pagination,'media_count_mismatches':mismatches},ensure_ascii=False,indent=2),'```']
 (R/'旋律篇擷取缺漏回溯檢查.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in result.items() if k not in ['member_media_gaps','limits']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
