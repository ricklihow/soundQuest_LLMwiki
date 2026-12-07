"""Finalize VI-VIII only after chapter-level full-text audits and current hashes pass."""
from pathlib import Path
from datetime import datetime,timezone
import json,re,hashlib
import build_chord_advanced as b
ROOT=b.ROOT;REPORTS=b.REPORTS
def main():
 totals={};chapter_rows=[];references=0
 for s in b.SPECS.values():
  audit=b.read(REPORTS/f'{s["key"]}-verification.json',{})
  assert audit.get('passed') and audit.get('scope')==s['last']-s['first']+1,s['key']
  items={i['unit']:i for i in b.read(REPORTS/f'{s["key"]}-manifest.json',[])}
  for row in audit['units']:
   n=row['unit'];body=(ROOT/f'_sources/{s["key"]}/{n:02d}-body.md').read_text(encoding='utf-8');note=ROOT/items[n]['ja']
   assert hashlib.sha256(body.encode()).hexdigest()==row['body_sha256'] and hashlib.sha256(note.read_bytes()).hexdigest()==row['published_sha256'],f'{s["key"]}:{n} changed after audit'
  for k,v in audit['totals'].items():totals[k]=totals.get(k,0)+v
  references+=audit['local_references_checked'];chapter_rows.append({'chapter':s['chapter'],'title':s['title'],'first':s['first'],'last':s['last'],'units':audit['scope']})
 progress=b.checkpoint();assert progress['status']=='complete' and progress['verified']==48
 gaps=b.read(REPORTS/'chord-member-media-gaps.json',{})
 assert not gaps.get('rows'), 'Unresolved member media remain'
 member_import=b.read(REPORTS/'soundquest-member-html-import.json',{})
 imported=member_import.get('imported',[])
 if imported:
  assert len(imported)==29 and not member_import.get('waiting'),'Member HTML import is incomplete'
  original_requests=b.read(REPORTS/'chord-member-media-gaps-before-member-import.json',{}).get('pages',[])
  incoming_names={(p['unit_id'],p['page']):p['html_filename'] for p in original_requests}
  for entry in imported:
   source=ROOT/entry['source_html'];entry['cached_html_sha256']=hashlib.sha256(source.read_bytes()).hexdigest()
   incoming=ROOT/'_imports/soundquest-member'/incoming_names[(entry['unit_id'],entry['page'])]
   assert source.read_text(encoding='utf-8')==incoming.read_text(encoding='utf-8-sig'),f'Imported source changed: {source}'
   entry['provided_html_sha256']=hashlib.sha256(incoming.read_bytes()).hexdigest()
  member_proof={'updated_utc':datetime.now(timezone.utc).isoformat(),'status':'complete','authenticated_pages_imported':len(imported),'affected_units':len({x['unit_id'] for x in imported}),'previous_unresolved_occurrences':sum(x['before'] for x in imported),'remaining_placeholders':0,'chapter_units_verified':48,'imported_pages':imported,'external_video_policy':'Actual third-party player URLs retained; network required, not downloaded MP4 files.'}
  b.save(REPORTS/'chord-member-media-completion.json',member_proof)
 translations=b.read(REPORTS/'chord-translation-progress.json',{});translated=translations.get('full_text_translated',0)
 previous=b.read(REPORTS/'chord-manifest.json',[]);assert len(previous)==61
 previous_by_unit={i['unit']:i for i in previous}
 for key,count in [('chord',29),('chord-phase2',32)]:
  original_audit=b.read(REPORTS/f'{key}-verification.json',{})
  assert original_audit.get('passed') and original_audit.get('scope')==count,key
  for row in original_audit['units']:
   body=(ROOT/f'_sources/chord/{row["unit"]:02d}-body.md').read_text(encoding='utf-8')
   note=ROOT/previous_by_unit[row['unit']]['ja']
   assert hashlib.sha256(body.encode()).hexdigest()==row['body_sha256'] and hashlib.sha256(note.read_bytes()).hexdigest()==row['published_sha256'],f'Previous unit {row["unit"]} changed'
 inventory={'updated_utc':datetime.now(timezone.utc).isoformat(),'japanese_units':109,'translated_units':translated,'human_reviewed_units':translations.get('human_reviewed',0),'chapters':chapter_rows,'source_manifests':['chord-manifest.json']+[s['key']+'-manifest.json' for s in b.SPECS.values()],'units':previous+b.all_items()}
 b.save(REPORTS/'chord-all-chapters-inventory.json',inventory)
 home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
 text=re.sub(r'^\| \[04 和弦篇\].*$',f'| [04 和弦篇](04-和弦篇/00-和弦篇目錄.md) | I～VIII 日文原文共 109 篇已擷取；[台灣華語翻譯](04-和弦篇/00-台灣華語翻譯目錄.md) {translated}/109 篇全文已譯，待人工審校 |',text,flags=re.M);home.write_text(text,encoding='utf-8')
 readme=ROOT/'README.md';text=readme.read_text(encoding='utf-8')
 text=text.replace('和弦篇已完成 1～61 單元的日文擷取與驗證；','和弦篇 I～VIII 章共 109 篇日文原文已擷取，VI～VIII 新增 48 篇已驗證；')
 marker='\n<!-- chord-advanced-completion -->';text=text.split(marker)[0].rstrip()
 text+=marker+'\n\n## 和弦篇第三階段：VI～VIII 章\n\n已完成 48 篇日文全文擷取：VI 章 1～19（含コードスケール理論 11～19）、VII 章 1～16、VIII 章 62～74。VI 與 VII 從 1 重新編號，以各章資料夾、來源與附件命名空間分開保存，未改寫成連續編號。加上先前 61 篇，和弦篇日文原文共 109 篇。\n\n- [第三階段完成報告](_reports/和弦篇第三階段完成報告.md)\n- [續作與逐篇狀態](_reports/和弦篇第三階段進度.md)\n- 完整清單：`_reports/chord-all-chapters-inventory.json`。原文重建：`python scripts/build_chord_advanced.py`。\n- 檢查三章：`python scripts/verify_chord.py --advanced jazz`、`--advanced classical`、`--advanced cross-school`。\n\n本階段只擷取日文全文。翻譯原有進度維持第 1～18 單元，下一篇從第 19 單元續作；VI～VIII 尚未翻譯。圖片內日文尚未重製，外部影音仍需連線。\n'
 readme.write_text(text,encoding='utf-8')
 index=b.INDEX;text=index.read_text(encoding='utf-8')
 text=text.replace('目前範圍 1～61 單元；台灣華語翻譯進行中，請見翻譯目錄。','I～VIII 章日文原文共 109 篇：主要編號 1～74，加上 VI 章獨立編號 1～19、VII 章獨立編號 1～16。台灣華語翻譯進行中，請見翻譯目錄。')
 text=text.replace(f'已逐段全文翻譯 {translated}/61，待人工審校。',f'已逐段全文翻譯 {translated}/109，待人工審校；既有翻譯目錄列出前 61 篇的進度。')
 index.write_text(text,encoding='utf-8')
 lines=['# 和弦篇第三階段｜VI～VIII 原文擷取完成','',f'完成時間（UTC）：{inventory["updated_utc"]}','','本次為日文全文擷取，尚未翻譯；原有第 1～18 單元譯文與翻譯斷點不變。','','| 章節 | 網站原編號 | 篇數 |','| --- | --- | ---: |']
 lines += [f'| {r["title"]} | {r["first"]}～{r["last"]} | {r["units"]} |' for r in chapter_rows]
 lines += ['| 合計 | 分章編號 | 48 |','','## 完整性核對','',f'- 原網站分頁 {totals["source_pages"]} 頁，合併為 48 篇 Markdown。',f'- 圖像引用 {totals["images"]}、音訊引用 {totals["audio"]}、影片引用 {totals["video"]}，第三方媒體入口 {totals["external_media"]}。',f'- 附件檔案 {totals["assets"]} 個；核對檔案雜湊。註腳 {totals["footnotes"]} 則。',f'- 核對原始 HTML 正文與註腳文字節點 {totals["original_text_nodes_checked"]} 個，含重複次數；並核對標題層級、媒體、註腳及本機路徑。',f'- 三章驗證合計檢查本機引用 {references} 次（包含共用目錄的重複檢查），錯誤數 0。','','VI 章的後半「コードスケール理論」11～19 已包含在 19 篇中；VII 章網站標題為「古典の世界」。VIII 的 62～74 保留原編號。三章各自建立 manifest、來源、附件及擷取報告，避免 VI-01、VII-01 與先前 01 混淆。','','## 本次發現與補正','','分頁驗證發現，先前第 31 單元的目錄網址由 mv2 轉址至 mv3，VIII-72 的原目錄網址含雙斜線，兩者都曾因此漏抓第二頁。現在依 canonical 網址補齊。也修正 Markdown 轉換可能省略標題、表格內圖片的情況，並擷取頁面明確連結的公開原圖，取代訪客占位圖；原始 HTML 仍保留供核對。既有 61 篇重新驗證通過，第 31 單元現為兩頁。','','累計和弦篇日文原文 109 篇。未編號 Gateway 留在線上，不計入本文單元數。原文 HTML 與合併正文保留供逐段翻譯。外部影音入口仍需連線，網站互動元件不保證能在 Obsidian 執行，未宣稱已逐頁操作 Obsidian 或試播所有媒體。','','## 入口與紀錄','','- [和弦篇目錄](../04-和弦篇/00-和弦篇目錄.md)','- [第三階段逐篇進度](和弦篇第三階段進度.md)','- [全部章節清單](chord-all-chapters-inventory.json)','- [VI 驗證](chord-jazz-verification.json)','- [VII 驗證](chord-classical-verification.json)','- [VIII 驗證](chord-cross-school-verification.json)']
 (REPORTS/'和弦篇第三階段完成報告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 if imported:
  report=REPORTS/'和弦篇第三階段完成報告.md';text=report.read_text(encoding='utf-8')
  text+='\n## 會員 HTML 補擷取結果\n\n已匯入使用者提供的 29 個登入後分頁，重建 15 個受影響單元，原先 93 處會員占位已清除（含跨分頁重複次數）。目前 48/48 篇通過正文、分頁、標題、媒體、註腳、附件雜湊及路徑核對。會員圖片已存為本機附件；第三方影片保留實際播放器網址，仍需連線。\n\n- [會員媒體補齊證明](chord-member-media-completion.json)\n- [原始待補位置](和弦篇會員媒體待補清單-before-member-import.md)\n- [目前缺漏檢查](chord-member-media-gaps.json)\n\n登入後 HTML 原件保留於 `_imports/soundquest-member`；訪客版快照保留於 `_sources/chord-advanced/guest-before-member`。\n'
  report.write_text(text,encoding='utf-8')
 historical=REPORTS/'和弦篇第二階段完成報告.md';old_text=historical.read_text(encoding='utf-8')
 if '<!-- canonical-repair-31 -->' not in old_text:
  old_text+='\n<!-- canonical-repair-31 -->\n\n> 後續補正：第 31 單元原目錄網址有轉址，曾漏抓第二頁，已於第三階段驗證時補齊為兩頁。上方數字為初次擷取快照；目前數字以 [第二階段重新驗證](chord-phase2-verification.json) 與 [第三階段完成報告](和弦篇第三階段完成報告.md) 為準。\n'
  historical.write_text(old_text,encoding='utf-8')
 print(json.dumps({'captured':48,'total_japanese':109,'translated':translated,'totals':totals},ensure_ascii=False))
if __name__=='__main__':main()
