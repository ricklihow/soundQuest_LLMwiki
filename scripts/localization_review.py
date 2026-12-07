"""Save explicitly reviewed bilingual block alignments; never infer semantic approval.

Review decisions live in _translations/localization-review-decisions.json.
Run after reading both languages and editing drafts/published notes. This script
checks coverage and hashes only; semantic review is performed by the reviewing agent.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

ROOT = Path(__file__).resolve().parents[1]

def sha(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def blocks(section, unit, language):
    base = ROOT / '_sources' / section
    suffix = 'translation-template' if language == 'ja' else 'zh-draft'
    text = (base / f'{unit:02d}-{suffix}.md').read_text(encoding='utf-8')
    if language == 'zh':
        text = re.sub(r'^# [^\n]+\n+', '', text, count=1)
    text = text.strip()
    # A footnote and its indented paragraphs form one review block.
    return re.split(r'\n[ \t]*\n(?![ \t])', text)

def main():
    decisions = json.loads((ROOT / '_translations/localization-review-decisions.json').read_text(encoding='utf-8'))
    reviewed = []
    out = ROOT / '_reports/localization-review'
    out.mkdir(exist_ok=True)
    for decision in decisions:
        section, n = decision['section'], decision['unit']
        # Decisions are bound to the exact files the agent read. Editing a draft
        # must not silently refresh semantic approval on the next run.
        for path, expected in decision['reviewed_file_hashes'].items():
            assert sha((ROOT / path).read_text(encoding='utf-8')) == expected, f'Re-review required: {path}'
        source, target = blocks(section, n, 'ja'), blocks(section, n, 'zh')
        sizes = decision.get('target_blocks_per_source', [1] * len(source))
        assert len(sizes) == len(source), (section, n, len(source), len(sizes))
        assert sum(sizes) == len(target), (section, n, sum(sizes), len(target))
        mapping, cursor = [], 0
        for i, size in enumerate(sizes):
            assert size >= 1
            translation = '\n\n'.join(target[cursor:cursor+size])
            mapping.append({'source_block': i, 'target_blocks': list(range(cursor, cursor+size)),
                            'source': source[i], 'translation': translation,
                            'source_sha256': sha(source[i]), 'translation_sha256': sha(translation)})
            cursor += size
        manifest = json.loads((ROOT / f'_reports/{section}-manifest.json').read_text(encoding='utf-8'))
        item = next(x for x in manifest if x['unit'] == n)
        hashes = {}
        for key, path in [('source', ROOT / f'_sources/{section}/{n:02d}-body.md'),
                          ('template', ROOT / f'_sources/{section}/{n:02d}-translation-template.md'),
                          ('draft', ROOT / f'_sources/{section}/{n:02d}-zh-draft.md'),
                          ('published', ROOT / item['zh'])]:
            hashes[key] = {'path': path.relative_to(ROOT).as_posix(), 'sha256': sha(path.read_text(encoding='utf-8'))}
        record = {**decision, 'status': 'agent_full_text_reviewed', 'independent_human_reviewed': False,
                  'reviewed_utc': datetime.now(timezone.utc).isoformat(), 'files': hashes, 'alignment': mapping,
                  'limits': 'Agent semantic comparison, not independent human approval. Image lettering unchanged.'}
        (out / f'{section}-{n:02d}.json').write_text(json.dumps(record, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        reviewed.append({'section': section, 'unit': n, 'blocks': len(source)})
    plan = [('intro', range(7)), ('prerequisite', range(1,12)), ('melody', range(1,52))]
    done = {(x['section'], x['unit']) for x in reviewed}
    pending = [{'section': s, 'unit': n} for s, ns in plan for n in ns if (s,n) not in done]
    progress = {'scope': 69, 'agent_full_text_reviewed': len(done), 'independent_human_reviewed': 0,
                'reviewed': reviewed, 'pending': pending, 'next': pending[0] if pending else None,
                'status': 'in_progress' if pending else 'agent_review_complete',
                'updated_utc': datetime.now(timezone.utc).isoformat()}
    (ROOT / '_reports/localization-review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    text = '# 台灣華語全文校訂進度\n\n範圍：序論 7 篇、準備篇 11 篇、旋律篇 51 篇，共 69 篇。\n\n'
    text += f'已由助理逐段比對：{len(done)}/69；獨立人工審校：0/69。圖片內文字尚未重製。\n\n'
    text += '「逐段比對」包括主張、例子、條件、反問與註腳；自動程式只核對對照覆蓋及檔案版本，不會判定翻譯語意。\n\n'
    text += '| 篇別 | 單元 | 原文對照區塊 | 紀錄 |\n| --- | ---: | ---: | --- |\n'
    for x in reviewed:
        text += f'| {x["section"]} | {x["unit"]} | {x["blocks"]} | [對照紀錄](localization-review/{x["section"]}-{x["unit"]:02d}.json) |\n'
    if pending:
        text += f'\n下一個待處理單元：**{pending[0]["section"]} {pending[0]["unit"]}**。完整待辦見 [JSON](localization-review-progress.json)。\n'
    text += ('\n序論／準備篇先逐段確認，接著修訂旋律篇。\n' if pending else '\n本階段序論、準備篇與旋律篇共 69 篇，助理全文校訂均已完成。\n')
    text += '\n後續工作從和弦篇第 19 單元續譯，再處理節奏篇。既有和弦 18 篇仍待獨立人工審校。\n'
    (ROOT / '_reports/台灣華語全文校訂進度.md').write_text(text, encoding='utf-8')
    print(json.dumps({'reviewed': len(done), 'pending': len(pending), 'next': progress['next']},ensure_ascii=False))

if __name__ == '__main__':
    main()
