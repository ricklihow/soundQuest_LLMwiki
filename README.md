# SoundQuest｜自由派音樂理論筆記

## 下載後用 Obsidian 閱讀

1. 在 GitHub 選擇 **Code → Download ZIP**，下載後完整解壓縮；也可以使用 Git clone。
2. 在 Obsidian 選擇 **Open folder as vault／開啟資料夾為儲存庫**。
3. 選取含有本 README、`wiki/`、`_assets/` 及五大篇教材的那一層資料夾；不要只選 `wiki/`，也不要直接開 ZIP。
4. 開啟 [知識庫首頁](wiki/index.md)，或循 [教材總目錄](00-自由派音樂理論.md) 閱讀。

基本閱讀不需要安裝 Python、執行建立腳本或安裝社群外掛。圖片、站內音訊與影片隨專案提供；請保留整個資料夾結構。YouTube、Spotify、Apple Music 等外部連結仍需網路。本機不會因下載 ZIP 而自動更新，之後須重新下載或使用 Git 更新。

若 GitHub 儲存庫維持 Private，朋友必須先獲得存取權，才能自行從 GitHub 下載。使用與分享範圍依原作者授權辦理，未另附開源授權。

目前五大篇共 191 單元已完成全文在地化與圖片譯註，仍待獨立人工審校；知識庫初版含 191 張來源卡及跨篇概念整理。舊建置紀錄中的歷史進度，以目前各篇進度報告為準。

從 [總目錄](00-自由派音樂理論.md) 開始，或直接開啟 [序論目錄](01-序論/00-序論目錄.md)、[準備篇目錄](02-準備篇/00-準備篇目錄.md)、[旋律篇目錄](03-旋律篇/00-旋律篇目錄.md)、[和弦篇目錄](04-和弦篇/00-和弦篇目錄.md)。和弦篇 I～VIII 章共 109 篇日文原文已擷取，VI～VIII 新增 48 篇已驗證；[台灣華語翻譯](04-和弦篇/00-台灣華語翻譯目錄.md)進行中，實際篇數見翻譯進度。旋律篇五章 51 單元均已完成台灣華語全文翻譯、補譯及助理逐段比對，待獨立人工審校；詳見[完成紀錄](_reports/旋律篇全文校訂完成紀錄.md)。

本資料夾已有 Obsidian 設定，可繼續使用目前儲存庫。繁中與日文分開存放，兩者共用附件，文章提供前後單元、語言切換與來源連結。

## 正式檔案架構

```text
soundQuest/                         ← Obsidian 儲存庫根目錄
├─ 00-自由派音樂理論.md              ← 整套教材的閱讀入口
├─ 01-序論/
│  ├─ 00-序論目錄.md
│  ├─ zh-TW/
│  │  ├─ 00-閱讀指南.md
│  │  └─ … 06-規劃學習目標與進度.md
│  └─ ja/
│     ├─ 00.md
│     └─ … 06.md
├─ 02-準備篇/
│  ├─ 00-準備篇目錄.md
│  ├─ zh-TW/01～11-中文標題.md
│  └─ ja/01～11.md
├─ 03-旋律篇/
│  ├─ 00-旋律篇目錄.md
│  └─ 01-結構拆解/ … 05-和聲配置解析/
│     ├─ 00-章目錄.md
│     ├─ zh-TW/兩位數編號-中文標題.md
│     └─ ja/兩位數編號.md
├─ _assets/                         ← 雙語共用的附件
│  ├─ intro/00～06/images、audio/
│  ├─ prerequisite/01～11/images、audio、video/
│  └─ melody/01～51/images、audio、video/
├─ _sources/intro、prerequisite、melody/ ← HTML、轉換正文、翻譯底稿與網址對照
├─ _reports/                        ← 來源清單、下載紀錄、完整性報告
├─ scripts/                         ← 擷取、整理、驗證程式
└─ pilot/                           ← 先前音階試測，保留原位
```

後續篇別保留 `04-和弦篇`、`05-節奏篇`。旋律篇五章依序為結構拆解（1～13）、旋律與和弦（14～22）、音階探索（23～32）、Shell 研究（33～41）、和聲配置解析（42～51）。未編號 Gateway 為線上測驗入口，不計入 51 單元。範圍表示法不是實際檔名，每個單元都有獨立筆記與附件子目錄。

## 路徑與命名規則

- 繁中檔名採 `兩位數單元編號-中文標題.md`，日文對照採同編號 `00.md`。單元身分、來源網址與語言記錄在 YAML 屬性，標題改動時仍可透過 manifest 找到原始對應。
- 所有附件引用採「相對於筆記所在資料夾」的路徑，例如 `../../_assets/intro/00/audio/檔名.mp3`。繁中與日文筆記的深度相同，共用附件，不重複下載。
- 附件檔名以來源網址的 SHA-256 前 10 碼加原檔名組成，同名不同網址不互相覆蓋；報告保存完整來源、大小與內容雜湊。
- 已完成範圍內的文章連結轉為本機 Markdown 連結；有可對應標題的深層連結，同時轉至對應語言的標題。尚未建立的章節、無法對應的網站錨點與外部資料保留原網址。
- 目錄與導覽含中文路徑時使用 URL 編碼，實際檔名仍是可讀中文。請勿只搬筆記而漏掉附件；整個儲存庫搬移時，相對路徑不受磁碟位置影響。

## 內容與翻譯規則

保留原作者 yuta yoshimatsu 的來源與論述，採台灣慣用繁體中文。原網站的第一層單元編號（0～6）與正文節次不同；例如歷史單元的正文從第 4 節開始，照原網站保留，不重新編排。歷史單元的 4 個分頁合併為一篇，註腳跨頁重新編號，避免重複。

術語以「樂理／音樂理論、和弦、和聲、聲部、音感、曲式、大音階、小音階」等為基準。涉及日本術語慣例時保留日文，書名與原始資料名稱必要時也保留原文。文中歷史人物的台詞是原作者依著作、成就所作的戲劇化改寫，不是本人逐字發言；相關提醒與資料來源已保留。

歷史資料、平台功能及作者的「現在」均依原網站內容翻譯，沒有把它們當成另行查證過的當前事實。歷史單元註腳 34 交代原曲的歧視內容，不重抄英文侮辱性歌詞，並附上這項處理的說明。旋律篇保留歌曲分析所需的短句、音節、音高與時間點，必要時附中文語意，讓讀者能找到對應樂句。原網站圖表短碼在繁中稿改為可閱讀的數據說明。

旋律篇保留 Kernel、Shell、ICD、Parity 等作者自訂概念。第 41 單元暫用「所有音階主音均為 Do」作同主音比較，其他單元則遵循原教材的階名制度。聲部方向的廣義 Parallel 與狹義等距平行已加以區別。

## 使用限制與驗證

圖片與 SVG 內的日文仍保留原樣；翻譯範圍為正文、標題、圖說與註腳。受保護媒體的圖片替代文字採「原文圖解」等標示，圖檔內容未經修改。網站的彈出說明、會員設定、測驗互動不會在 Markdown 中運作。Spotify、YouTube、Apple Music 保留連結，需連線使用。

已核對正文長文字片段、標題結構、圖像／音訊／影片引用、註腳數量、附件內容雜湊與所有本機連結。這些檢查不等同於獨立翻譯審稿；也尚未在 Obsidian 逐頁檢查顯示或試播音訊。準備篇第 10 單元的 5 支站內 MP4 已下載至 `video` 附件資料夾。

## 維護方式

1. `python scripts/build_intro.py`：擷取序論原始資料及日文，重用本機快取。第一次下載需連線。此步會重寫日文檔案，之後需執行整理程式恢復導覽與本機連結。
2. `python scripts/prepare_intro_translation.py`：產生保護附件、網址的翻譯範本；不呼叫翻譯 API。
3. `_sources/intro/XX-zh-draft.md`：已保存本次人工式翻譯底稿。後續修改譯文，請以此為準；它與發布檔分開，避免重跑時導覽被重複加入。
4. `python scripts/finalize_intro.py`：從已保存底稿還原附件與網址，建立雙語筆記、導覽與目錄。此步會重寫正式筆記；個人學習註記請另開筆記，或先備份。
5. `python scripts/verify_intro.py`：核對檔案與連結，產生 `_reports/intro-verification.json`。

準備篇使用同一套流程：

1. `python scripts/build_preparation.py`：擷取 1～11 單元，來源保存於 `_sources/prerequisite`，附件保存於 `_assets/prerequisite`。
2. `python scripts/prepare_intro_translation.py prerequisite`：產生準備篇的翻譯範本與附件、網址對照。
3. 維護 `_sources/prerequisite/XX-zh-draft.md` 內的譯稿。
4. `python scripts/finalize_intro.py prerequisite`：輸出準備篇雙語筆記與目錄，更新總目錄。
5. `python scripts/verify_intro.py prerequisite`：產生 `_reports/prerequisite-verification.json`。

整理程式已支援序論、準備篇之間的本機文章連結；能對應的標題錨點會轉到各語言標題，無法對應者保留原網站連結。已連接序論最後一課與準備篇第一課；序論既有筆記僅在最後一課補上跨篇導覽，Obsidian 設定未改動。

旋律篇採可續作流程：

1. `python scripts/build_melody.py`：擷取、合併分頁與下載附件，重用快取；亦可傳入起訖編號。
2. `python scripts/prepare_intro_translation.py melody`：建立保護附件與網址的翻譯範本。
3. 維護 `_sources/melody/XX-zh-draft.md`；未完成稿須另存 `XX-zh-partial.md`，不作正式發布。
4. `python scripts/publish_melody.py`：驗證譯稿後產生雙語筆記、前後導覽、五章目錄與總目錄。僅發布結構完整的稿件，逐單元寫入進度，完成後補上準備篇至旋律篇的導覽。
5. `python scripts/verify_melody.py`：不重寫筆記，完整核對 51 單元、章目錄、附件雜湊與本機連結，輸出 `_reports/melody-verification.json`。
6. `python scripts/melody_progress.py`：依實際檔案與驗證雜湊刷新檢查點；續作先看 [任務進度](_reports/旋律篇任務進度.md) 與 `_reports/melody-progress.json`。

旋律篇筆記比序論多一層章資料夾，因此附件採 `../../../_assets/melody/...`。重跑發布會覆寫正式筆記，譯文修訂請改來源譯稿，個人註記另外保存。自動檢查驗證結構完整性，不代表已完成獨立譯審或 Obsidian 逐頁播放測試。

擷取程式依賴 requests、beautifulsoup4、markdownify、Pillow。先前測 token 使用的 tiktoken 放在 `.tools`，不影響閱讀。本專案未設定自動更新或自動呼叫付費翻譯服務。

## 和弦篇第一階段

本階段只擷取日文全文，不製作摘要或繁中譯文。範圍是 I 章基本體系 1～14、接続系理論 15～23、II 章擴張與借用 24～29。本階段不含 III 章以後，後續範圍見第二階段；未編號 Gateway 保留網站入口。

```text
04-和弦篇/
├─ 00-和弦篇目錄.md
├─ 01-基本體系/00-章目錄.md、ja/01～14.md
├─ 02-連接系理論/00-章目錄.md、ja/15～23.md
└─ 03-擴充與借用/00-章目錄.md、ja/24～29.md
_sources/chord/     HTML 快取與各單元合併正文
_assets/chord/      各單元 images、audio、downloads 附件
```

分頁合併為同一單元，保留正文、定義區塊、表格、註腳及和弦上下標；圖像與音訊本機化，第 12 單元的 MIDI 另存 downloads。相鄰和弦符號之間保留間距，避免黏成另一個羅馬數字。已有本機原文的文章連結改連日文筆記，其餘保持原網站網址。

- `python scripts/build_chord.py`：擷取或續作 1～29，重用快取並逐單元存進度；可附起訖編號。會依來源正文重寫日文正式筆記，個人註記請另外存放。
- `python scripts/verify_chord.py`：比對 HTML 正文文字節點及重複次數、標題、媒體、註腳、附件 SHA-256 與本機連結；報告為 `_reports/chord-verification.json`。
- 進度為 `_reports/chord-progress.json` 與[階段進度](_reports/和弦篇第一階段進度.md)。擷取完成與驗證通過分開記錄。

網站播放器的備援 URL 文字轉為本機媒體嵌入，以附件數量與雜湊獨立核對。圖內日文保留原樣，第三方影音需要連線。網站短碼與互動功能不會自動變成 Obsidian 的互動元件；未宣稱已逐頁操作 Obsidian 或試播媒體。

## 和弦篇第二階段

延續原文擷取：III 章和弦種類總覽 30～43（14 篇）、IV 章流行音樂技法 44～54（11 篇）、V 章近代技法 55～61（7 篇），共 32 篇。日文分別存於 `04-和弦篇/04-和弦種類總覽/ja`、`05-流行音樂技法/ja`、`06-近代技法/ja`；來源快取與附件仍依全篇單元編號保存於 `_sources/chord`、`_assets/chord`。

- 擷取、續作：`python scripts/build_chord.py --phase2`，可附起訖單元編號。
- 第二階段完整性檢查：`python scripts/verify_chord.py --phase2`。
- [第二階段進度](_reports/和弦篇第二階段進度.md)：機器可讀資料為 `_reports/chord-phase2-progress.json`，驗證為 `_reports/chord-phase2-verification.json`。
- 第一階段仍使用原本不帶 `--phase2` 的驗證命令與獨立報告。總目錄整合兩階段，跨階段文章引用與前後導覽會一併連接。

本階段同樣不做摘要或繁中翻譯；擷取、驗證完成狀態與翻譯狀態分開記錄。VI 章以後不在本次範圍。
<!-- chord-advanced-completion -->

## 和弦篇第三階段：VI～VIII 章

已完成 48 篇日文全文擷取：VI 章 1～19（含コードスケール理論 11～19）、VII 章 1～16、VIII 章 62～74。VI 與 VII 從 1 重新編號，以各章資料夾、來源與附件命名空間分開保存，未改寫成連續編號。加上先前 61 篇，和弦篇日文原文共 109 篇。

- [第三階段完成報告](_reports/和弦篇第三階段完成報告.md)
- [續作與逐篇狀態](_reports/和弦篇第三階段進度.md)
- 完整清單：`_reports/chord-all-chapters-inventory.json`。原文重建：`python scripts/build_chord_advanced.py`。
- 檢查三章：`python scripts/verify_chord.py --advanced jazz`、`--advanced classical`、`--advanced cross-school`。

本階段只擷取日文全文。翻譯原有進度維持第 1～18 單元，下一篇從第 19 單元續作；VI～VIII 尚未翻譯。圖片內日文尚未重製，外部影音仍需連線。
<!-- rhythm-capture -->

## 節奏篇原文擷取

[節奏篇目錄](05-節奏篇/00-節奏篇目錄.md)：I 章リズムの基本 1～8、II 章リズムの発展 9～13，共 13 篇日文全文；[台灣華語全文翻譯](05-節奏篇/00-台灣華語翻譯目錄.md) 13/13 篇已發布並完成助理逐段校訂，待獨立人工審校。原始 HTML 與合併正文在 `_sources/rhythm`，附件在 `_assets/rhythm`，分章文章在 `05-節奏篇`。

- [完成報告](_reports/節奏篇擷取完成報告.md)
- [逐篇進度與續作](_reports/節奏篇擷取進度.md)
- 重建：`python scripts/build_rhythm.py`。驗證：`python scripts/verify_rhythm.py`。

## 台灣華語全文校訂

[台灣華語全文校訂進度](_reports/台灣華語全文校訂進度.md)：依序確認序論、準備篇，再補譯旋律篇。逐段對照與檔案版本記錄在 `_reports/localization-review/`；助理校訂與獨立人工審校分開計算。
