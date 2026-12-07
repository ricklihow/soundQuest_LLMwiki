# 使用這份知識庫

[知識庫首頁](index.md) 是閱讀入口；[教材原目錄](../00-自由派音樂理論.md) 仍可循原章節閱讀。將整個 `soundQuest` 資料夾作為同一個 Obsidian 儲存庫，來源卡與全文的相對路徑即可繼續運作。

三層架構：現有教材與 `_sources` 是來源層；`wiki/` 是由 AI 維護的知識層；[AGENTS.md](AGENTS.md) 是後續代理要遵守的 schema。沒有另外搬動原始資料。

## 日常查找

在 Obsidian 用搜尋或從索引找概念。也可在儲存庫根目錄執行：

```powershell
python scripts/wiki_tools.py search "Kernel Shell"
python scripts/wiki_tools.py search "同主音 借用"
python scripts/wiki_tools.py status
python scripts/wiki_tools.py lint
```

搜尋採本機文字比對與排序，適合初始規模；不是語意向量檢索，也不需要網路或另裝套件。混合查詢會拆出中英文詞與中文雙字詞，結果附路徑及片段。

## 持續累積

新增來源後，可請代理「讀取新來源，依 wiki/AGENTS.md 納入相關概念並更新索引與日誌」。問答若值得保存，可請代理寫回 queries/。定期執行 lint 檢查孤立頁、引用及過期來源，再另外閱讀檢查語意差異。

來源卡已完整登錄 191 個教材單元；導讀節錄與內容路標不是新寫的 191 篇完整摘要。概念與跨篇綜整由來源卡提供支持連結。後續可按問題逐步加深，不把初始版本稱為所有概念已窮盡。

## 信任範圍

每張來源卡能回到台灣華語全文、日文全文、擷取正文及原網站。所有原始檔案與現行譯文的初始雜湊記在 `_meta/source-manifest.json`。`status` 會找出來源變更及相關已編入頁。

本地翻譯與 wiki 尚待獨立人工審校。來源的歷史主張與平台功能沿用教材語境，這次未作額外網路查證；原圖與媒體留在原路徑。低解析度圖片限制與序論審校候選修文見 [待確認事項](issues/review-and-differences.md)。
