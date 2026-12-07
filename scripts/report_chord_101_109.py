"""Record the final chord-image batch and handoff to rhythm."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
p=R/'_translations/image-annotations/chord-101-109.json'
a=json.loads(p.read_text(encoding='utf-8'))
limit='第 103 單元〈明解和聲法〉與〈和聲——理論與實習 I〉書封的作者名單、分工等細字，受縮圖解析度限制，未能全部可靠辨讀；已在圖下註明。'
if limit not in a['limits']: a['limits'].append(limit)
for x in a['inventory']:
 if x['asset'].endswith(('41Z6RG5TD0L._SX352_BO1_204_203_200_.jpg','21x5fz3_nfL._SX358_BO1_204_203_200_.jpg')):
  x['text_coverage']='readable_text_translated; low_resolution_fine_print_unresolved'
p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
v=json.loads((R/'_reports/chord-image-annotation-verification.json').read_text(encoding='utf-8'))
assert v['passed'] and v['units_checked']==list(range(1,110))
assert json.loads((R/'_reports/chord-translation-verification.json').read_text(encoding='utf-8'))['passed']
inv=json.loads((R/'_reports/previews/chord/101-109-inventory.json').read_text(encoding='utf-8'))
table='\n'.join(f"| {u['unit']} | {u['unit']-35} | {len(inv[str(u['unit'])])} | {len(u['annotations'])} |" for u in a['units_detail'])
report=f'''# 和弦篇第 101～109 單元圖片譯註完成紀錄

更新日期：2026-12-05（台灣時間）。

完成和弦篇最後 9 個單元（跨流派章第 66～74 單元）的圖片盤點與可辨識文字翻譯。盤點 241 個引用圖片檔案，新增 129 處台灣華語圖下譯註。圖片依來源使用 `_assets/chord-cross-school/66`～`74`，沒有改用全篇序號建立路徑。

| 全篇單元 | 跨流派章編號 | 圖片檔案 | 新增譯註 |
| --- | --- | ---: | ---: |
{table}

內容涵蓋 Blackadder 和弦分類、黎曼功能論與歷史教材引文、新黎曼轉換及音網、和弦幾何圖例、和聲連接分類、增六和弦與三全音替代、單義與多義聆聽、樞紐和弦的脈絡轉換。對話、圖表分類、說明段落與圖例均按原圖補譯；歌曲片段保留假名與音符的對位。原圖不重製，數學公式、音名與和弦符號保留。

128 筆圖文資料因同圖重複引用，產生 129 處譯註。來源成組排列的圖片，譯註保持在原組圖下；圖片與音訊的組合亦保留。翻譯存入各篇計畫的 `image_annotations`，重建 Markdown 時會保留。

辨讀限制：{limit} 第 82、84、96 單元既有兩種教材縮圖的細字限制亦保留。因此「全篇已處理」指逐圖盤點與可辨識文字譯註完成，不表示所有低解析度細字均已翻譯。

驗證結果：

- 本批 241 個引用圖片檔案已盤點，129 處譯註的保存、位置與唯一性檢查通過。
- 移除本批譯註後，原正文可精確還原；其他 100 篇的發布內容未變。
- 全篇 109 單元共 1484 個圖片檔案、663 處譯註，圖片雜湊與正文完整性檢查通過。
- 109 篇來源、媒體、註腳及 5086 次本機引用檢查通過，0 錯誤。

[本批逐圖紀錄](../_translations/image-annotations/chord-101-109.json) · [圖片譯註驗證](chord-image-annotation-verification.json) · [全篇譯文驗證](chord-translation-verification.json)

本輪是助理目視及來源文字核對，非獨立人工審校；未在 Obsidian 實際逐頁檢視，不含影片逐幀字幕翻譯。和弦篇全文翻譯與助理逐段校訂維持 109 篇完成，獨立人工審校待辦。

下一項任務：**節奏篇第 1 單元的圖片台灣華語譯註**，共 13 個單元待處理。
'''
(R/'_reports/和弦篇圖片譯註-101-109-完成紀錄.md').write_text(report,encoding='utf-8')
p=R/'_reports/和弦篇圖片台灣華語譯註進度.md'
s=p.read_text(encoding='utf-8').replace('更新日期：2026-12-04','更新日期：2026-12-05')
s=s.replace('已完成第 1～100 單元的圖片盤點與可辨識文字圖下譯註，累計盤點 1243 個圖片檔案、新增 534 則譯註。','已完成全篇第 1～109 單元的圖片盤點與可辨識文字圖下譯註，累計盤點 1484 個圖片檔案、新增 663 則譯註。')
old='下一個單元：**第 101 單元**（跨流派章第 66 單元）；第 101～109 單元圖片譯註尚待處理，共 9 個單元。完成和弦篇後，再處理節奏篇。'
assert old in s
s=s.replace(old,'''[第 101～109 單元完成紀錄](和弦篇圖片譯註-101-109-完成紀錄.md) · [本批逐圖紀錄](../_translations/image-annotations/chord-101-109.json)

第 101～109 單元盤點 241 個引用圖片檔案、新增 129 處譯註。全篇圖片、譯註位置與唯一性、正文還原及來源引用驗證通過，0 錯誤。

'''+limit+'''

**和弦篇 109 個單元皆已處理。下一項：節奏篇第 1 單元圖片譯註，共 13 個單元。** 低解析度書封細字仍列辨讀限制；獨立人工審校仍待辦。''')
p.write_text(s,encoding='utf-8')
p=R/'_reports/圖片台灣華語譯註處理原則與進度.md'
with p.open('a',encoding='utf-8') as f:
 f.write('''
## 2026-12-05 和弦篇第 101～109 單元圖片譯註

完成最後 9 篇的圖片盤點與可辨識文字譯註：241 個引用圖片檔案、129 處譯註。和弦篇累計全篇 109 單元，共 1484 個圖片檔案、663 處譯註。原圖與既有正文保留，原圖片雜湊、位置與唯一性、正文還原、全篇來源及 5086 次本機引用驗證通過，0 錯誤。

'''+limit+''' 第 82、84、96 單元先前的書封細字限制仍保留。這是全篇逐圖處理完成，並非全部低解析度細字均已譯出；亦非獨立人工審校。

下一項為**節奏篇第 1 單元圖片譯註**，共 13 個單元待處理。較早的和弦篇圖片續作斷點以本段為準。

[和弦篇圖片譯註進度](和弦篇圖片台灣華語譯註進度.md) · [最後 9 篇完成紀錄](和弦篇圖片譯註-101-109-完成紀錄.md)
''')
print('Saved: chord images 109/109; next rhythm 1/13')
