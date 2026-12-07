"""Stable global order plus chapter-local identity for all 109 chord articles."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def load_items():
    items = []
    for section in ('chord', 'chord-jazz', 'chord-classical', 'chord-cross-school'):
        rows = json.loads((ROOT / f'_reports/{section}-manifest.json').read_text(encoding='utf-8'))
        for row in rows:
            item = dict(row)
            local = row['unit']
            item.update(unit=len(items) + 1, source_unit=local,
                        source_id=row.get('id', f'I-V-{local:02d}'),
                        source_body=f'_sources/{section}/{local:02d}-body.md',
                        plan_path=f'_translations/{section}/{local:02d}.json')
            items.append(item)
    assert len(items) == 109
    assert len({i['source_id'] for i in items}) == 109
    assert len({i['ja'] for i in items}) == 109
    return items
