# SoundQuest 單篇擷取測試

測試文章：〈メジャースケールとマイナースケール〉

來源：https://soundquest.jp/quest/prerequisite/scale-1/

## 在 Obsidian 查看

用 Obsidian「開啟資料夾作為儲存庫」選取此 `pilot` 資料夾，再開啟 `scale-1.md`，切換閱讀模式。也可把整個資料夾複製到既有儲存庫；請保留筆記與 `assets` 的相對位置。

## 測試結果

- 16 個圖片引用已改成本機附件，其中包含 SVG 圖解。
- 4 個 MP3 引用已改成本機音訊嵌入。
- 2 個 Spotify 播放器改成需連線開啟的來源連結。
- 1 則藏在 HTML 屬性裡的註腳已轉為 Markdown 註腳。
- 9 個標題與 63 段長日文文字片段比對通過；比對忽略 Markdown 強調標記與空白差異。
- 所有本機嵌入路徑存在，下載附件非空，圖片通過解碼或 SVG XML 驗證，MP3 通過檔頭檢查。

16 個圖片引用中有重複使用的圖片，實際為 12 個圖片檔；加上 4 個 MP3，共 16 個附件檔。

## 範圍與限制

這是單篇、單頁的可行性測試。尚未驗證多頁文章合併、全站內部連結轉換、其他類型互動元件，也尚未在 Obsidian 實際檢查顯示與音訊播放。圖片保留本次頁面 HTML 的來源尺寸；點擊圖片的原圖連結仍連向網站。Spotify 內容未下載。原文未翻譯或摘要。

`source.html` 是原始 HTML 備份，直接開啟仍可能連線載入網站資源；離線閱讀請使用 Markdown 與本機附件。`report.json` 記錄附件來源、大小、SHA-256 與檢查結果。

## 重跑

在專案根目錄執行 `python scripts/test_capture.py`。需要 requests、beautifulsoup4、markdownify、Pillow。現有 HTML 與附件會重用；若要重新抓取請先自行備份並移除對應快取。
