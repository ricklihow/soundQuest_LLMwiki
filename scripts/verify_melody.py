"""Run the full bilingual audit, including all chapter indexes, without republishing."""
from pathlib import Path
import contextlib,io,json,runpy,sys
root=Path(__file__).resolve().parents[1]
sys.argv=[str(root/'scripts/verify_intro.py'),'melody']
try:
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path(str(root/'scripts/verify_intro.py'),run_name='__main__')
finally:
    report_path=root/'_reports/melody-verification.json'
    if report_path.exists():
        report=json.loads(report_path.read_text(encoding='utf-8'))
        print(json.dumps({k:report[k] for k in ['passed','totals','local_references_checked','local_heading_links_checked','errors']},ensure_ascii=True,indent=2))
