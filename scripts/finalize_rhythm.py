"""Finalize rhythm capture only when all 13 source and asset audits pass."""
import json,re,hashlib
from datetime import datetime,timezone
import build_rhythm as b
ROOT=b.ROOT;R=b.R
def main():
 audit=b.read(R/'rhythm-verification.json',{});items=b.read(R/'rhythm-manifest.json',[])
 assert audit.get('passed') and audit.get('scope')==13 and len(items)==13,'Full rhythm audit must pass first'
 by_unit={i['unit']:i for i in items}
 for row in audit['units']:
  n=row['unit'];body=(b.SOURCE/f'{n:02d}-body.md').read_text(encoding='utf-8');note=ROOT/by_unit[n]['ja']
  assert hashlib.sha256(body.encode()).hexdigest()==row['body_sha256'] and hashlib.sha256(note.read_bytes()).hexdigest()==row['published_sha256'],f'{n}: changed since audit'
 progress=b.checkpoint(items);assert progress['status']=='complete' and progress['verified']==13
 home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
 text=re.sub(r'^\| (?:\[)?05 節奏篇.*$', '| [05 節奏篇](05-節奏篇/00-節奏篇目錄.md) | 兩章 13 篇日文全文已擷取、驗證；繁中翻譯未開始 |',text,flags=re.M);home.write_text(text,encoding='utf-8')
 readme=ROOT/'README.md';text=readme.read_text(encoding='utf-8');marker='\n<!-- rhythm-capture -->';text=text.split(marker)[0].rstrip()
 text+=marker+'\n\n## 節奏篇原文擷取\n\n[節奏篇目錄](05-節奏篇/00-節奏篇目錄.md)：I 章リズムの基本 1～8、II 章リズムの発展 9～13，共 13 篇日文全文，尚未翻譯。原始 HTML 與合併正文在 `_sources/rhythm`，附件在 `_assets/rhythm`，分章文章在 `05-節奏篇`。\n\n- [完成報告](_reports/節奏篇擷取完成報告.md)\n- [逐篇進度與續作](_reports/節奏篇擷取進度.md)\n- 重建：`python scripts/build_rhythm.py`。驗證：`python scripts/verify_rhythm.py`。\n'
 readme.write_text(text,encoding='utf-8');t=audit['totals']
 lines=['# 節奏篇｜日文原文擷取完成','',f'完成時間（UTC）：{datetime.now(timezone.utc).isoformat()}','','| 章節 | 網站編號 | 篇數 |','| --- | --- | ---: |','| I章：リズムの基本 | 1～8 | 8 |','| II章：リズムの発展 | 9～13 | 5 |','| 合計 | 1～13 | 13 |','','## 完整性核對','',f'- 原網站 {t["source_pages"]} 個分頁，合併為 13 篇 Markdown。',f'- 圖像引用 {t["images"]}、音訊引用 {t["audio"]}、本機影片引用 {t["video"]}、第三方媒體入口 {t["external_media"]}。',f'- 本機附件 {t["assets"]} 個，核對 SHA-256；註腳 {t["footnotes"]} 則。',f'- 核對原始 HTML 正文與註腳文字節點 {t["original_text_nodes_checked"]} 個及重複次數。',f'- 核對本機引用 {audit["local_references_checked"]} 次；分頁連結、標題、媒體、註腳、附件與路徑錯誤數均為 0。','','已檢查訪客占位圖與其原圖連結，沒有未補齊的圖片或影片占位。原始 HTML、合併正文、來源清單與逐篇報告均保留；本階段只擷取日文全文，不是摘要，尚未進行台灣華語翻譯。','','## 入口與紀錄','','- [節奏篇目錄](../05-節奏篇/00-節奏篇目錄.md)','- [擷取進度](節奏篇擷取進度.md)','- [來源清單](rhythm-manifest.json)','- [完整驗證](rhythm-verification.json)','','圖片內日文維持原樣；第三方影音仍需連線，保留實際播放器網址。網站互動元件不保證能在 Obsidian 執行，未宣稱已逐頁操作 Obsidian 或試播所有媒體。']
 (R/'節奏篇擷取完成報告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 print(json.dumps({'status':'complete','units':13,'totals':t},ensure_ascii=False))
if __name__=='__main__':main()
