"""Record phase 2 completion only after both phases pass their full audits."""
from pathlib import Path
from datetime import datetime,timezone
import json,re,hashlib
import build_chord as c
ROOT=c.ROOT;R=c.REPORTS
def main():
    first=json.loads((R/'chord-verification.json').read_text(encoding='utf-8'))
    second=json.loads((R/'chord-phase2-verification.json').read_text(encoding='utf-8'))
    if not first['passed'] or not second['passed'] or first['scope']!=29 or second['scope']!=32:
        raise RuntimeError('Both full audits must pass before completion')
    c.configure_phase2();items=json.loads((R/'chord-manifest.json').read_text(encoding='utf-8'));c.checkpoint(items)
    by_unit={i['unit']:i for i in items}
    for check in first['units']+second['units']:
        n=check['unit'];body=(c.SOURCE/f'{n:02d}-body.md').read_text(encoding='utf-8')
        if hashlib.sha256(body.encode('utf-8')).hexdigest()!=check['body_sha256'] or hashlib.sha256((ROOT/by_unit[n]['ja']).read_bytes()).hexdigest()!=check['published_sha256']:
            raise RuntimeError(f'Unit {n} changed after audit')
    progress=json.loads((R/'chord-phase2-progress.json').read_text(encoding='utf-8'))
    if progress['verified']!=32:raise RuntimeError('Published files changed after audit')
    home=ROOT/'00-自由派音樂理論.md';text=home.read_text(encoding='utf-8')
    text=re.sub(r'^\| \[04 和弦篇\].*$', '| [04 和弦篇](04-和弦篇/00-和弦篇目錄.md) | 1～61 日文原文已擷取；兩階段已驗證，繁中翻譯未開始 |',text,flags=re.M)
    home.write_text(text,encoding='utf-8')
    readme=ROOT/'README.md';text=readme.read_text(encoding='utf-8')
    text=text.replace('和弦篇第一階段建立 1～29 單元的完整日文原文，繁中翻譯未開始。','和弦篇已完成前兩階段 1～61 單元的日文原文擷取與驗證，繁中翻譯未開始。')
    text=text.replace('III 章以後尚未建立；未編號 Gateway 保留網站入口。','本階段不含 III 章以後，後續範圍見第二階段；未編號 Gateway 保留網站入口。')
    readme.write_text(text,encoding='utf-8')
    t=second['totals']
    lines=['# 和弦篇第二階段｜原文擷取完成','',f'完成時間（UTC）：{datetime.now(timezone.utc).isoformat()}','','本階段為日文全文擷取，不是摘要，也尚未進行繁中翻譯。','','| 章節 | 單元 | 篇數 |','| --- | --- | --- |','| III章：コード種の網羅 | 30～43 | 14 |','| IV章：ポップスの技法 | 44～54 | 11 |','| V章：近代の技法 | 55～61 | 7 |','| 合計 | 30～61 | 32 |','','## 驗證結果','',f'- 原始分頁 {t["source_pages"]} 頁，合併為 32 篇。',f'- 圖像引用 {t["images"]} 個、音訊引用 {t["audio"]} 個、影片引用 {t["video"]} 個。',f'- 第三方媒體入口 {t["external_media"]} 個，保留需連線的連結。',f'- 本階段附件檔案 {t["assets"]} 個，核對 SHA-256，沒有下載失敗。',f'- 註腳 {t["footnotes"]} 則，核對原始正文與註腳文字節點 {t["original_text_nodes_checked"]} 個及其重複次數。',f'- 本階段驗證核對本機引用 {second["local_references_checked"]} 個；標題、媒體、註腳、文字及路徑錯誤數均為 0。','','第一階段 1～29 保留原有路徑；整合跨階段連結後，已重新驗證第一階段。累計 61 篇日文原文。未編號 Gateway 只保留網站入口，VI 章以後不在範圍。','','## 入口與續作','','- [和弦篇目錄](../04-和弦篇/00-和弦篇目錄.md)','- [第二階段進度](和弦篇第二階段進度.md)','- [第二階段完整驗證](chord-phase2-verification.json)','- [來源清單與路徑](chord-manifest.json)','','續作、重建：`python scripts/build_chord.py --phase2`。檢查：`python scripts/verify_chord.py --phase2`。第一階段檢查不帶 `--phase2`。原始 HTML 與合併正文存於 `_sources/chord`，附件位於 `_assets/chord`。','','## 保留範圍與限制','','保留正文、定義區塊、表格、和弦上下標、註腳及媒體。圖內日文維持原樣；第三方影音、Gateway 需連線。網站短碼與互動元件不會自動在 Obsidian 執行。未宣稱已逐頁操作 Obsidian 或試播媒體。後續在地化須依原文逐段翻譯及校對，不能以檔案結構齊全視為翻譯完整。']
    (R/'和弦篇第二階段完成報告.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'phase2':'complete','units':32,'total_japanese_units':61,'totals':t},ensure_ascii=True))
if __name__=='__main__':main()
