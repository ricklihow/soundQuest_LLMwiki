"""Count persisted translation sample with an explicitly named proxy encoding."""
from pathlib import Path
from collections import Counter
import os
import sys
import json
import re

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / '.tools/tokenizer'))
os.environ['TIKTOKEN_CACHE_DIR'] = str(ROOT / '.tools/tiktoken-cache')
import tiktoken

def main():
    base = ROOT / 'pilot'
    source = (base/'scale-1.md').read_text(encoding='utf-8')
    target = (base/'scale-1.zh-TW.md').read_text(encoding='utf-8')
    rules = (base/'translation-rules.txt').read_text(encoding='utf-8')
    enc = tiktoken.get_encoding('o200k_base')
    def stats(text):
        return {'characters':len(text), 'tokens':len(enc.encode(text))}
    def embeds(text):
        return re.findall(r'!\[[^\]]*\]\((assets/[^)]+)\)', text)
    def links(text):
        return re.findall(r'https?://[^\s)"<>]+',text)
    def headings(text):
        return Counter(len(x) for x in re.findall(r'^(#{1,6}) ',text,re.M))
    checks = {
        'same_local_embed_paths_and_counts':Counter(embeds(source))==Counter(embeds(target)),
        'same_http_links_and_counts':Counter(links(source))==Counter(links(target)),
        'same_heading_levels_and_counts':headings(source)==headings(target),
        'same_footnote_ids_and_counts':Counter(re.findall(r'\[\^sq-\d+\]',source))==Counter(re.findall(r'\[\^sq-\d+\]',target)),
        'local_embeds_exist':all((base/p).is_file() for p in embeds(target)),
        'no_untranslated_kana_in_target_body':not re.search(r'[\u3040-\u30ff]',target.split('---',2)[-1].replace('スケール','')),
    }
    # "スケール" is intentionally retained once to explain the Japanese term.
    report = {
        'encoding':'o200k_base',
        'measurement':'Exact tokenizer counts for saved strings; proxy for model usage, not API usage or billing.',
        'translation_performed_in':'current Codex chat; no separate translation API call',
        'rules_role':'Saved reproducible rules for a future standalone request; current chat also contains other instructions.',
        'source_markdown':stats(source), 'translated_markdown':stats(target), 'rules':stats(rules),
        'standalone_input_tokens':len(enc.encode(rules+'\n\n'+source)),
        'standalone_output_tokens':len(enc.encode(target)),
        'checks':checks,
        'limitations':['No actual model usage telemetry available','Excludes chat protocol, prior conversation, tool calls, reasoning and retries','Image-internal text remains unchanged','No multi-page article tested','Structural checks do not prove semantic accuracy'],
    }
    report['standalone_total_text_tokens']=report['standalone_input_tokens']+report['standalone_output_tokens']
    report['all_structural_checks_passed']=all(checks.values())
    (base/'translation-metrics.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=True,indent=2))
    if not all(checks.values()):
        raise SystemExit(1)

if __name__ == '__main__':
    main()
