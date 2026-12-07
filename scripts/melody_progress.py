"""Persist file-derived checkpoints; a hard interruption loses at most one write."""
from pathlib import Path
from datetime import datetime,timezone
from collections import Counter
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
def refresh():
    m=ROOT/'_reports/melody-manifest.json'
    if not m.exists():return
    decision_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decision_path.read_text(encoding='utf-8')) if decision_path.exists() else []
    reviewed={d['unit']:d for d in decisions if d['section']=='melody'}
    rows=[]
    for item in json.loads(m.read_text(encoding='utf-8')):
        n=item['unit'];b=ROOT/'_sources/melody';rp=ROOT/f'_reports/melody-{n:02d}-capture.json'
        r=json.loads(rp.read_text(encoding='utf-8')) if rp.exists() else {}
        captured=bool(r) and not r.get('failures') and not r.get('missing_text_fragments') and (b/f'{n:02d}-body.md').exists()
        draft=b/f'{n:02d}-zh-draft.md';template=b/f'{n:02d}-translation-template.md'
        translated=False;issue=None
        if draft.exists() and template.exists():
            source=template.read_text(encoding='utf-8');target=draft.read_text(encoding='utf-8')
            token=lambda x:Counter(re.findall(r'SQPROTECTED\d+TOKEN',x))
            heading=lambda x:re.findall(r'^(#{2,6}) ',x,re.M)
            translated=token(source)==token(target) and heading(source)==heading(target) and bool(target.strip())
            if not translated:issue='Draft exists but protected elements or headings differ'
        check=ROOT/f'_reports/melody-{n:02d}-verification.json'
        verification=json.loads(check.read_text(encoding='utf-8')) if check.exists() else {}
        verified=verification.get('passed',False)
        if verified:
            pairs=[(b/f'{n:02d}-body.md','source_sha256'),(draft,'draft_sha256'),(ROOT/item['zh'],'zh_sha256'),(ROOT/item['ja'],'ja_sha256')]
            verified=all(p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==verification.get(key) for p,key in pairs)
        decision=reviewed.get(n)
        full_text_reviewed=bool(decision) and all(
            (ROOT/path).exists() and hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode('utf-8')).hexdigest()==expected
            for path,expected in decision['reviewed_file_hashes'].items())
        rows.append({'unit':n,'chapter':item['chapter'],'title':item['title_zh'],'captured':bool(captured),'translated_structure_checked':translated,'published_zh':(ROOT/item['zh']).exists(),'verified':bool(verified),'agent_full_text_reviewed':bool(full_text_reviewed),'partial_draft':(b/f'{n:02d}-zh-partial.md').exists(),'issue':issue})
    totals={k:sum(bool(r[k]) for r in rows) for k in ['captured','translated_structure_checked','published_zh','verified']}
    remaining=[r['unit'] for r in rows if not r['verified']]
    localization_remaining=[r['unit'] for r in rows if not r['agent_full_text_reviewed']]
    report={'updated_utc':datetime.now(timezone.utc).isoformat(),'scope':51,'totals':totals,'next_unfinished_unit':remaining[0] if remaining else None,
            'localization_review':{'agent_full_text_reviewed':sum(r['agent_full_text_reviewed'] for r in rows),'pending':len(localization_remaining),'next_unit':localization_remaining[0] if localization_remaining else None,'independent_human_reviewed':0},'units':rows}
    (ROOT/'_reports/melody-progress.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    file=ROOT/'_reports/旋律篇任務進度.md';text=file.read_text(encoding='utf-8').split('\n<!-- GENERATED CHECKPOINT -->')[0]
    text+='\n<!-- GENERATED CHECKPOINT -->\n\n## 最新檢查點\n\n'+f'更新時間（UTC）：{report["updated_utc"]}\n\n'
    text+=f'全文校訂：{report["localization_review"]["agent_full_text_reviewed"]}/51；下一個待全文校訂單元：{report["localization_review"]["next_unit"]}。下列「驗證」為結構與檔案檢查，不能代替全文翻譯校訂。詳見 [全文校訂進度](台灣華語全文校訂進度.md)。\n\n'
    text+='\n'.join(f'- {k}：{v}/51' for k,v in totals.items())+'\n\n下一個未驗證單元：'+(str(report['next_unfinished_unit']) if remaining else '無（51 單元皆已驗證）')+'\n\n'
    text+='| 單元 | 擷取 | 譯稿結構 | 正式繁中 | 驗證 |\n| --- | --- | --- | --- | --- |\n'
    for r in rows:text+=f'| {r["unit"]:02d} {r["title"]} | {"✓" if r["captured"] else "待處理"} | {"✓" if r["translated_structure_checked"] else "待處理"} | {"✓" if r["published_zh"] else "待處理"} | {"✓" if r["verified"] else "待處理"} |\n'
    file.write_text(text,encoding='utf-8')
    print(json.dumps(totals),flush=True)
if __name__=='__main__':refresh()
