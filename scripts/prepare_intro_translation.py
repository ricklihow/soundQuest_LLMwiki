"""Protect media markup and URL strings while the lesson prose is translated."""
import re,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SECTION=sys.argv[1] if len(sys.argv)>1 else 'intro'
if SECTION not in ['intro','prerequisite','melody']:raise ValueError('Unknown section')
BASE=ROOT/'_sources'/SECTION
items=json.loads((ROOT/f'_reports/{SECTION}-manifest.json').read_text(encoding='utf-8'))
for item in items:
    i=item['unit'];body=BASE/f'{i:02d}-body.md'
    if not body.exists():continue
    s=body.read_text(encoding='utf-8')
    s=re.sub(r'<a id="[^"]+"></a>\s*','',s)
    mapping={}
    def keep(m):
        key=f'SQPROTECTED{len(mapping):03d}TOKEN';mapping[key]=m[0];return key
    s=re.sub(r'\[!\[[^\]]*\]\([^\n]*?\)\]\([^\n]*?\)|!\[[^\]]*\]\([^\n]*?\)|<img\b[^>]*>',keep,s)
    # Protect only the URL; translate the human-readable link label normally.
    s=re.sub(r'https?://[^\s)"<>]+',keep,s)
    (BASE/f'{i:02d}-translation-template.md').write_text(s,encoding='utf-8')
    (BASE/f'{i:02d}-protected.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2),encoding='utf-8')
    print(i,len(s),len(mapping))
if SECTION=='melody':
    import melody_progress
    melody_progress.refresh()
