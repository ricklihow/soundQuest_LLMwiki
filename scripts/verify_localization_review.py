"""Check reviewed versions and each saved bilingual block's references.

This is a mechanical audit, not an automatic semantic translation judge.
"""
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone
import hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]

def main():
    decisions=json.loads((ROOT/'_translations/localization-review-decisions.json').read_text(encoding='utf-8'))
    errors=[]; count=0; units=[]
    for decision in decisions:
        section,n=decision['section'],decision['unit']
        record=json.loads((ROOT/f'_reports/localization-review/{section}-{n:02d}.json').read_text(encoding='utf-8'))
        for path,expected in decision['reviewed_file_hashes'].items():
            text=(ROOT/path).read_text(encoding='utf-8')
            if hashlib.sha256(text.encode('utf-8')).hexdigest()!=expected:
                errors.append(f'Changed reviewed file: {path}')
        protected=json.loads((ROOT/f'_sources/{section}/{n:02d}-protected.json').read_text(encoding='utf-8'))
        def restore(text):
            for k,v in protected.items():text=text.replace(k,v)
            return text
        for block in record['alignment']:
            count+=1
            a,b=restore(block['source']),restore(block['translation'])
            for label,pattern in [('URLs',r'https?://[^\s)"<>]+'),('footnotes',r'\[\^sq-\d+\]')]:
                if Counter(re.findall(pattern,a))!=Counter(re.findall(pattern,b)):
                    errors.append(f'{section}-{n:02d} block {block["source_block"]}: {label}')
        units.append({'section':section,'unit':n,'blocks':len(record['alignment'])})
    result={'passed':not errors,'updated_utc':datetime.now(timezone.utc).isoformat(),
            'units_checked':len(units),'blocks_checked':count,'units':units,'errors':errors,
            'limits':'Checks reviewed file versions and reference alignment; does not independently certify semantic accuracy.'}
    (ROOT/'_reports/localization-review-verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='units'},ensure_ascii=False))
    if errors:raise SystemExit(1)

if __name__=='__main__':main()
