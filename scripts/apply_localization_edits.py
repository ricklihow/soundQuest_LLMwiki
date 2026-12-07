"""Apply an explicit editorial batch to drafts and published prose, with backups."""
from pathlib import Path
import argparse, json, shutil, sys, re
from localization_review import blocks

ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('edits');parser.add_argument('--section',default='melody')
    args=parser.parse_args()
    edits=json.loads((ROOT/args.edits).read_text(encoding='utf-8'))
    manifest=json.loads((ROOT/f'_reports/{args.section}-manifest.json').read_text(encoding='utf-8'))
    prepared=[]
    for number,replacements in edits.items():
        n=int(number);item=next(x for x in manifest if x['unit']==n)
        original=blocks(args.section,n,'zh')
        changes=[]
        for prefix,new in replacements.items():
            matches=[b for b in original if b.startswith(prefix)]
            assert len(matches)==1,(n,prefix,len(matches))
            changes.append((matches[0],new))
        for path in [ROOT/f'_sources/{args.section}/{n:02d}-zh-draft.md',ROOT/item['zh']]:
            text=path.read_text(encoding='utf-8')
            for old,new in changes:
                actual_old,actual_new=old,new
                if text.count(old)==0 and path==ROOT/item['zh']:
                    # Published notes contain restored media/URLs, sometimes
                    # rewritten to local article paths. Preserve those exact
                    # destinations while changing only the reviewed prose.
                    tokens=re.findall(r'SQPROTECTED\d+TOKEN',old)
                    pattern=re.escape(old)
                    for token in tokens:
                        pattern=pattern.replace(re.escape(token),'(.*?)',1)
                    matches=list(re.finditer(pattern,text,re.S))
                    assert tokens and len(matches)==1,(path,old[:60],len(matches))
                    actual_old=matches[0].group()
                    values=dict(zip(tokens,matches[0].groups()))
                    for token,value in values.items():actual_new=actual_new.replace(token,value)
                    assert not re.search(r'SQPROTECTED\d+TOKEN',actual_new),(path,'unrestored token')
                assert text.count(actual_old)==1,(path,old[:60],text.count(actual_old))
                text=text.replace(actual_old,actual_new)
            text=text.replace('translation_status: draft-reviewed','translation_status: agent-full-text-reviewed')
            prepared.append((path,text))
    for path,text in prepared:
        backup=ROOT/'_sources/localization-review-before'/path.relative_to(ROOT)
        backup.parent.mkdir(parents=True,exist_ok=True)
        if not backup.exists():shutil.copy2(path,backup)
        path.write_text(text,encoding='utf-8')
    print(f'Updated {len(edits)} units; {len(prepared)} draft/published files.')

if __name__=='__main__':main()
