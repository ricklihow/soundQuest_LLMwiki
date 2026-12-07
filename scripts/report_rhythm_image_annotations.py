"""Record completed image annotations without changing prose review status."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
a=json.loads((R/'_translations/image-annotations/rhythm-01-13.json').read_text(encoding='utf-8'))
v=json.loads((R/'_reports/rhythm-image-annotation-verification.json').read_text(encoding='utf-8'))
t=json.loads((R/'_reports/rhythm-translation-verification.json').read_text(encoding='utf-8'))
assert v['passed'] and t['passed'] and v['units_checked']==list(range(1,14))
inv=json.loads((R/'_reports/previews/rhythm/01-13-inventory.json').read_text(encoding='utf-8'))
table='\n'.join(f"| {u['unit']} | {len(inv[str(u['unit'])])} | {len(u['annotations'])} |" for u in a['units_detail'])
s=f'''# 節奏篇圖片台灣華語譯註進度

更新日期：2026-12-05（台灣時間）。

兩章共 13 個單元的圖片盤點與圖下台灣華語譯註已完成。共盤點 94 個引用圖片檔案，新增 72 處譯註。原圖不重製，圖片路徑沿用 `_assets/rhythm/01`～`13`，圖片、音訊與原譜、格線、假名逐音對位均保留。

| 單元 | 圖片檔案 | 新增譯註 |
| --- | ---: | ---: |
{table}

本輪補譯鼓組名稱、音高與時間座標、拍點與格線、音符長度比例、強弱拍、正拍反拍、切分音、Clave 類型、Shuffle／Swing、複合拍子、拍號、複節奏與不規則拍子的圖內說明。歌曲片段補上台灣華語詞義，原圖的分音與節奏位置保留；擬聲口訣說明讀法與空格，不替換原音節。被截斷的英文或歌詞明確註明片段，不補造全文。

第 8 單元只有人物插圖，無須補譯。其餘未加註的圖片為無文字插圖、只含數字的拍子動畫、拍號或純樂譜，不是漏譯。軟體畫面可辨識的日文控制項已補譯。

驗證結果：

- 94 個圖片檔案雜湊不變，72 處譯註在對應圖片／媒體組下方，無重複插入。
- 移除新增譯註後，13 篇原有正文可精確還原。
- 13 篇全文翻譯與助理逐段校訂狀態維持有效；來源、圖片、音訊、註腳與 {t['local_references_checked']} 次本機引用檢查通過，0 錯誤。
- 譯註保存在各篇 `_translations/rhythm/NN.json` 的 `image_annotations`；發布腳本已支援保留譯註，重新建檔不會遺失。

[逐圖紀錄](../_translations/image-annotations/rhythm-01-13.json) · [圖片譯註驗證](rhythm-image-annotation-verification.json) · [全文來源及引用驗證](rhythm-translation-verification.json) · [翻譯目錄](../05-節奏篇/00-台灣華語翻譯目錄.md)

本輪為助理目視與來源文字核對，非獨立人工審校；未在 Obsidian 實際逐頁檢視，不含外部影片字幕翻譯。獨立人工審校維持 0/13，另列待辦。

節奏篇圖片譯註沒有待續單元。本輪任務完成。
'''
(R/'_reports/節奏篇圖片台灣華語譯註進度.md').write_text(s,encoding='utf-8')
(R/'_reports/節奏篇圖片譯註-01-13-完成紀錄.md').write_text(s.replace('# 節奏篇圖片台灣華語譯註進度','# 節奏篇第 1～13 單元圖片譯註完成紀錄',1),encoding='utf-8')
p=R/'_reports/圖片台灣華語譯註處理原則與進度.md'
heading='## 2026-12-05 節奏篇第 1～13 單元圖片譯註'
s=p.read_text(encoding='utf-8')
assert heading not in s
p.write_text(s+f'''
{heading}

節奏篇兩章共 13 單元的圖片盤點與台灣華語圖下譯註完成：94 個引用圖片檔案、72 處譯註。第 8 單元無待譯說明文字；原圖、音符、格線、歌曲音節與媒體分組保留。圖內鼓組名稱、節拍格線、重音與切分、Clave、Shuffle／Swing、拍號、複節奏及不規則拍子的說明已補入。

圖片雜湊、譯註位置與唯一性、13 篇原正文還原、來源媒體註腳與 {t['local_references_checked']} 次本機引用檢查均通過，0 錯誤。較早「節奏篇圖片待處理」的斷點由本段取代；節奏篇沒有待續單元。獨立人工審校、先前已列出的低解析度書封細字限制仍保留，助理核對不等同人工審校。

[節奏篇圖片譯註進度](節奏篇圖片台灣華語譯註進度.md) · [第 1～13 單元完成紀錄](節奏篇圖片譯註-01-13-完成紀錄.md)
''',encoding='utf-8')
print('Rhythm images completed: 13 units, 94 files, 72 captions; no pending unit')
