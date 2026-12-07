"""Locate unresolved member-only placeholders; never count a placeholder as real media."""
from pathlib import Path
from urllib.parse import urljoin,urlsplit,unquote
from datetime import datetime,timezone
from collections import Counter
from bs4 import BeautifulSoup
import json,re,hashlib,shutil
import build_chord_advanced as b
from verify_chord import media
ROOT=b.ROOT;R=b.REPORTS
def main():
 rows=[];pages={};resolved=0
 for item in b.all_items():
  key=item['section'];n=item['unit'];cap=b.read(R/f'{key}-{n:02d}-capture.json',{});body=(ROOT/f'_sources/{key}/{n:02d}-body.md').read_text(encoding='utf-8');actual=media(body)
  for page_index,url in enumerate(cap.get('pages',[]),1):
   suffix='' if url==item['url'] else '-'+urlsplit(url).path.strip('/').split('/')[-1];source=ROOT/f'_sources/{key}/{n:02d}{suffix}.html'
   soup=BeautifulSoup(source.read_text(encoding='utf-8'),'html.parser');article=soup.select_one('article .post-content')
   for x in article.select('.content-inner,#ez-toc-container,.button-continue,.page-links,script,style'):x.decompose()
   for ordinal,img in enumerate(article.select('img[src]'),1):
    src=img.get('data-src') or img['src']
    if 'not-for-guest' not in src and 'dummy-image' not in img.get('class',[]):continue
    parent=img.find_parent('a',href=True);linked=urljoin(url,parent['href']) if parent else None;asset=cap.get('assets',{}).get(linked,{})
    if asset and actual[asset['relative']]>0:resolved+=1;continue
    h=img.find_previous(['h2','h3','h4','h5','h6']);heading=h.get_text(' ',strip=True) if h else '頁面開頭'
    before=img.find_previous('p');context=before.get_text(' ',strip=True)[-180:] if before else ''
    row={'id':f'{item["id"]}-p{page_index}-img{ordinal}','unit_id':item['id'],'section':key,'unit':n,'title':item['title_ja'],'page':page_index,'source_url':url,'source_html':source.relative_to(ROOT).as_posix(),'note':item['ja'],'kind':'video_or_embed' if 'video' in src else 'image','heading':heading,'alt':img.get('alt',''),'context_before':context,'linked_url':linked,'status':'needs_authenticated_html'}
    rows.append(row);pages[url]={'unit_id':item['id'],'page':page_index,'url':url,'html_filename':f'{key}-{n:02d}-p{page_index}.html'}
 counts=Counter(r['unit_id'] for r in rows);report={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':48,'source_body_captured':48,'units_with_member_media_gaps':len(counts),'units_without_member_media_gaps':48-len(counts),'unresolved_occurrences':len(rows),'unresolved_images':sum(r['kind']=='image' for r in rows),'unresolved_video_or_embed':sum(r['kind']=='video_or_embed' for r in rows),'source_pages_needed':len(pages),'linked_original_image_occurrences_resolved':resolved,'rows':rows,'pages':list(pages.values()),'limits':'Guest HTML cannot reveal unlinked member media URLs. No authenticated Firefox HTML has been acquired.'}
 imports=b.read(R/'soundquest-member-html-import.json',{}).get('imported',[])
 report['authenticated_pages_imported']=len(imports)
 report['limits']='Member HTML supplied by the user was imported; external players still require connectivity.' if imports else report['limits']
 report['status']='resolved' if not rows else 'waiting_for_authenticated_html'
 previous=b.read(R/'chord-member-media-gaps.json',{})
 if previous.get('rows') and not rows:
  for name in ['chord-member-media-gaps.json','和弦篇會員媒體待補清單.md']:
   source=R/name;archive=R/(source.stem+'-before-member-import'+source.suffix)
   if source.exists() and not archive.exists():shutil.copy2(source,archive)
 b.save(R/'chord-member-media-gaps.json',report)
 lines=['# 和弦篇 VI～VIII｜會員媒體待補清單','',f'48 篇正文已保存；{len(counts)} 篇仍含會員媒體缺漏，另外 {48-len(counts)} 篇未發現此類占位。這不是整批完成報告。','',f'待補共 {len(rows)} 處：圖片 {report["unresolved_images"]} 處、影片／嵌入 {report["unresolved_video_or_embed"]} 處，分布在 {len(pages)} 個原網站分頁。次數依原頁保留，跨分頁重複的同一媒體仍可能重複計數。','',f'已取得並實際引用的公開連結原圖共 {resolved} 處。其餘占位不能用猜測網址或刪除占位來當作完成。','','## 需要的登入後頁面','','請在已登入的 Firefox 開啟下列網址，按 Ctrl+S，類型選「網頁，僅 HTML」，存到 `_imports/soundquest-member`，檔名使用表內建議。無須提供密碼、Cookie 或瀏覽器設定檔。若頁面另有延遲載入的播放器，請先捲動讓播放器出現，再儲存。','','| 單元 | 分頁 | 登入後頁面 | 建議檔名 |','| --- | ---: | --- | --- |']
 lines += [f'| {p["unit_id"]} | {p["page"]} | [開啟原頁]({p["url"]}) | `{p["html_filename"]}` |' for p in pages.values()]
 lines+=['','## 缺漏位置','','| 單元 | 分頁 | 類型 | 段落 | 圖說／辨識 |','| --- | ---: | --- | --- | --- |']
 clean=lambda s:s.replace('|','／').replace('\n',' ')
 lines += [f'| {r["unit_id"]} | {r["page"]} | {"圖片" if r["kind"]=="image" else "影片／嵌入"} | {clean(r["heading"])} | {clean(r["alt"]) or "訪客 HTML 未提供原始媒體網址"} |' for r in rows]
 if not rows:
  lines=['# 和弦篇 VI～VIII｜會員媒體缺漏已補齊','',f'已匯入 {len(imports)} 個登入後分頁，會員媒體占位剩餘 0。整體擷取完成狀態仍以[第三階段進度](和弦篇第三階段進度.md)與完整性驗證為準。','','- [原始待補清單](和弦篇會員媒體待補清單-before-member-import.md)','- [匯入紀錄](soundquest-member-html-import.json)','- [目前媒體盤點](chord-member-media-gaps.json)','','原始匯入檔保留在 `_imports/soundquest-member`，訪客版備份位於 `_sources/chord-advanced/guest-before-member`。外部影片已保留真實播放器網址，仍需連線；不將影片占位圖視為已擷取影片。']
 (R/'和弦篇會員媒體待補清單.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 imports=ROOT/'_imports/soundquest-member';imports.mkdir(parents=True,exist_ok=True)
 (imports/'README.md').write_text('# SoundQuest 登入後 HTML 匯入\n\n匯入狀態見 [_reports/和弦篇會員媒體待補清單.md](../../_reports/和弦篇會員媒體待補清單.md)，對應紀錄為 `_reports/soundquest-member-html-import.json`。使用者提供的原始 HTML 保留於本資料夾；不需要匯出 Cookie、密碼或瀏覽器設定檔。\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in report.items() if k not in ['rows','pages']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
