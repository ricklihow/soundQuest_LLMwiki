"""Record a completed translation batch only after the latest verification passes."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    first,last=map(int,sys.argv[1:3]);reports=ROOT/'_reports'
    audit=json.loads((reports/'chord-translation-verification.json').read_text(encoding='utf-8'))
    progress=json.loads((reports/'chord-translation-progress.json').read_text(encoding='utf-8'))
    assert audit['passed'] and audit['translated']==progress['full_text_translated']
    rows=[]
    for n in range(first,last+1):
        report=json.loads((reports/f'chord-{n:02d}-translation.json').read_text(encoding='utf-8'))
        text=(ROOT/report['path']).read_text(encoding='utf-8')
        assert hashlib.sha256(text.encode()).hexdigest()==report['published_sha256']
        assert any(i['unit']==n for i in audit['units'])
        rows.append(report)
    lines=[f'# 和弦篇台灣華語翻譯｜第 {first}～{last} 單元完成紀錄','',f'記錄時間（UTC）：{datetime.now(timezone.utc).isoformat()}','',f'本批共 {len(rows)} 篇逐段全文翻譯；累計 {progress["full_text_translated"]}/61。下一篇：第 {progress["next_unit"]} 單元。','','[翻譯目錄](../04-和弦篇/00-台灣華語翻譯目錄.md) · [續作進度](和弦篇台灣華語翻譯進度.md) · [完整性檢查](chord-translation-verification.json)','','| 單元 | 譯文 | 原文區塊 | 翻譯區塊 | 保留結構與媒體區塊 |','| --- | --- | ---: | ---: | ---: |']
    lines += [f'| {r["unit"]} | [{r["title"]}](../{r["path"]}) | {r["source_blocks"]} | {r["translated_blocks"]} | {r["preserved_blocks"]} |' for r in rows]
    lines += ['',f'本批合計 {sum(r["source_blocks"] for r in rows)} 個原文區塊，每個都有對照紀錄。正文、定義、範例說明、表格、註腳均保留。媒體檔、MIDI、和弦上下標、原文錨點與外部影音入口保留。已完成篇章之間的網站連結轉為本機繁中譯文，包含來源的舊路徑與無結尾斜線版本。','','核對來源及譯文雜湊、區塊覆蓋、媒體目的地、註腳與本機引用，檢查通過。這是結構與來源對照驗證，不能代替獨立人工語意審校。所有已譯篇章仍標示待人工審校，圖像內日文尚未重製。','','重建譯文：`python scripts/publish_chord_translation.py`。檢查：`python scripts/verify_chord_translation.py`。翻譯對照資料位於 `_translations/chord`，逐篇紀錄位於 `_reports/chord-NN-translation.json`。']
    lines[4]=lines[4].replace('/61',f'/{progress.get("global_scope",progress["scope"])}')
    reviewed=sum(bool(r.get('agent_full_text_reviewed')) for r in rows)
    lines += ['',f'本批代理逐段原文校訂：{reviewed}/{len(rows)} 篇；全篇累計已完成代理逐段校訂 {progress.get("agent_full_text_reviewed",0)} 篇。此欄與獨立人工審校分開記錄。']
    path=reports/f'和弦篇台灣華語翻譯-{first:02d}-{last:02d}-完成紀錄.md'
    path.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'batch':[first,last],'completed':len(rows),'total':progress['full_text_translated'],'next_unit':progress['next_unit'],'report':path.relative_to(ROOT).as_posix()},ensure_ascii=False))
if __name__=='__main__':main()
