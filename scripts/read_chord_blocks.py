"""Print numbered source prose and separate image labels for translation authoring."""
from pathlib import Path
import re,json,sys
from chord_translation_catalog import load_items
root=Path(__file__).resolve().parents[1]
catalog={i['unit']:i for i in load_items()}
for arg in sys.argv[1:]:
    n=int(arg);source=(root/catalog[n]['source_body']).read_text(encoding='utf-8').strip()
    blocks={}
    for k,b in enumerate(source.split('\n\n')):
        visible=re.sub(r'!?\[[^\]]*\]\([^)]*\)|<[^>]*>', '',b)
        if re.fullmatch(r'(?:<a[^>]*></a>\s*)+|---',b):continue
        if b.lstrip().startswith(('![','[![','![]','[外部媒體')) and not re.search('[\u3040-\u30ff]',visible):continue
        blocks[k]=b
    print(json.dumps({'unit':n,'blocks':blocks,'image_labels':list(dict.fromkeys(re.findall(r'!\[([^\]]+)\]|\)\]\([^\n]*? "([^"]+)"\)',source)))},ensure_ascii=False,indent=2))
