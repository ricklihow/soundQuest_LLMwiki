"""Save the completed batch and the next restart point."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
p=R/'_translations/image-annotations/chord-81-100.json'
a=json.loads(p.read_text(encoding='utf-8'))
limit='第 82、84、96 單元的兩種和聲教材縮圖，部分書腰與作者細字因解析度不足未能可靠辨讀；已翻譯可辨識書名及文字並在圖下註明，未臆測補寫。'
if limit not in a['limits']: a['limits'].append(limit)
for x in a['inventory']:
 if x['asset'].endswith(('51bi0xroLvL._SL160_.jpg','21x5fz3_nfL._SL160_.jpg')):
  x['text_coverage']='readable_text_translated; low_resolution_fine_print_unresolved'
p.write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
v=json.loads((R/'_reports/chord-image-annotation-verification.json').read_text(encoding='utf-8'))
assert v['passed'] and v['units_checked']==list(range(1,101))
nv=json.loads((R/'_reports/chord-translation-verification.json').read_text(encoding='utf-8'))
assert nv['passed']
table='\n'.join(f"| {u['unit']} | {sum(x['asset'].startswith('_assets/chord-classical/'+str(u['unit']-80).zfill(2)+'/') if u['unit']<=96 else x['asset'].startswith('_assets/chord-cross-school/'+str(u['unit']-35)+'/') for x in a['inventory'])} | {len(u['annotations'])} |" for u in a['units_detail'])
report=f'''# 和弦篇第 81～100 單元圖片譯註完成紀錄

更新日期：2026-12-04（台灣時間）。

本批完成 20 個單元的圖片盤點與可辨識文字譯註，涵蓋古典章第 1～16 單元、跨流派章第 62～65 單元。盤點 {a['asset_files_inspected']} 個引用圖片檔案，新增 {a['annotations_added']} 處台灣華語圖下譯註。古典章圖片沿用 `_assets/chord-classical/01`～`16`；跨流派章沿用 `_assets/chord-cross-school/62`～`65`，不以全篇序號重建路徑。

| 全篇單元 | 圖片檔案 | 新增譯註 |
| --- | ---: | ---: |
{table}

本批補譯歷史時間軸、大小調功能、四部和聲配置、聲部連接禁則與例外、網站教學與評分畫面、歷史教材引文、拿坡里與增六和弦分類、後設音樂理論、巴爾托克軸系統及利底亞半音階概念。七種主要音階的圖片原本成組排列，譯註保留在各組圖片後方，並以標題區分。137 筆圖文資料因重複引用產生 141 處譯註。

原圖不重製，樂譜、和弦符號與歌詞對位保留。歷史資料沿用原作者術語，未改成現代理論主張。裁切的教材與歌詞片段在註釋中標示不完整，沒有補造被裁掉的內容。

限制：{limit} 這些細字另列為辨讀限制，不能視為全部圖片的每個字均已完整翻譯。本輪為助理目視核對，非獨立人工審校；未在 Obsidian 實際逐頁檢視。

驗證結果：

- 本批 271 個引用圖片檔案與 141 處譯註已記錄，原圖片雜湊、譯註位置及唯一性檢查通過。
- 移除本批譯註後，既有正文可精確還原；其他 89 篇的發布內容未變。
- 累計第 1～100 單元：{v['image_files_checked']} 個圖片檔案、{v['annotations_checked']} 處譯註，完整性檢查通過。
- 和弦篇 109 篇來源、媒體、註腳及 5086 次本機引用檢查通過，0 錯誤。

[本批逐圖紀錄](../_translations/image-annotations/chord-81-100.json) · [圖片譯註驗證](chord-image-annotation-verification.json) · [全篇譯文驗證](chord-translation-verification.json)

續作斷點：**和弦篇第 101 單元**（跨流派章第 66 單元）。和弦篇尚餘第 101～109 單元，共 9 個單元；完成後再處理節奏篇圖片譯註。全文翻譯與逐段助理校訂維持 109 篇完成，獨立人工審校另列待辦。
'''
(R/'_reports/和弦篇圖片譯註-81-100-完成紀錄.md').write_text(report,encoding='utf-8')
p=R/'_reports/和弦篇圖片台灣華語譯註進度.md'
s=p.read_text(encoding='utf-8')
s=s.replace('已完成第 1～80 單元的圖片盤點與圖下譯註，累計盤點 972 個圖片檔案、新增 393 則譯註。','已完成第 1～100 單元的圖片盤點與可辨識文字圖下譯註，累計盤點 1243 個圖片檔案、新增 534 則譯註。低解析度書封細字限制見下方紀錄。')
old='下一個單元：**第 81 單元**（古典章第 1 單元）；下批以 20 個單元處理第 81～100 單元。第 81～109 單元圖片譯註尚待處理。完成和弦篇後，再處理節奏篇。'
new='''[第 81～100 單元完成紀錄](和弦篇圖片譯註-81-100-完成紀錄.md) · [本批逐圖紀錄](../_translations/image-annotations/chord-81-100.json)

第 81～100 單元盤點 271 個引用圖片檔案、新增 141 處譯註，涵蓋古典章全部 16 篇及跨流派章前 4 篇。圖片與正文完整性、全篇來源及引用驗證通過，0 錯誤。

'''+limit+'''

下一個單元：**第 101 單元**（跨流派章第 66 單元）；第 101～109 單元圖片譯註尚待處理，共 9 個單元。完成和弦篇後，再處理節奏篇。'''
assert old in s
p.write_text(s.replace(old,new),encoding='utf-8')
p=R/'_reports/圖片台灣華語譯註處理原則與進度.md'
with p.open('a',encoding='utf-8') as f:
 f.write('''
## 2026-12-04 和弦篇第 81～100 單元圖片譯註

本批完成 20 個單元的圖片盤點與可辨識文字翻譯，共 271 個引用圖片檔案、141 處圖下譯註。和弦篇累計第 1～100 單元，共 1243 個圖片檔案、534 處譯註。古典和聲禁則、歷史教材、後設音樂理論、軸系統與利底亞半音階概念已補入。

'''+limit+'''

圖片雜湊、譯註位置與唯一性、原正文還原及全篇 109 篇來源與 5086 次本機引用檢查通過，0 錯誤。續作斷點為第 101 單元（跨流派章第 66 單元）；和弦篇尚餘第 101～109 單元 9 篇，之後為節奏篇圖片譯註。較早斷點以本段為準；獨立人工審校仍待辦。

[和弦篇圖片譯註進度](和弦篇圖片台灣華語譯註進度.md) · [第 81～100 單元完成紀錄](和弦篇圖片譯註-81-100-完成紀錄.md)
''')
print('Saved batch report and restart point: chord 101')
