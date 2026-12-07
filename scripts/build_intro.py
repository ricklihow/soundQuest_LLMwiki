"""Capture the seven introduction lessons into the current Obsidian vault."""
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit, unquote, quote
import hashlib
import json
import re
import time
import os
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

ROOT = Path(__file__).resolve().parents[1]
SECTION = ROOT / '01-序論'
SOURCES = ROOT / '_sources' / 'intro'
REPORTS = ROOT / '_reports'
SECTION_KEY = 'intro'
INDEX = 'https://soundquest.jp/quest/'
NAMES = ['閱讀指南','什麼是音樂理論','西方音樂理論的歷史與流派','流行音樂理論的流派','學習音樂理論的意義','決定是否學習音樂理論','規劃學習目標與進度']
SESSION = requests.Session()
SESSION.headers['User-Agent'] = 'SoundQuestPersonalStudyCapture/0.2'

def fetch(url):
    for attempt in range(3):
        try:
            r = SESSION.get(url,timeout=45)
            r.raise_for_status()
            time.sleep(.35)
            return r
        except requests.RequestException:
            if attempt == 2:
                raise
            time.sleep(1+attempt)

def cached_html(url,path):
    if not path.exists():
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(fetch(url).content.decode('utf-8'),encoding='utf-8')
    return path.read_text(encoding='utf-8')

def discover():
    soup = BeautifulSoup(cached_html(INDEX,SOURCES/'quest-index.html'),'html.parser')
    start = next(h for h in soup.select('h1,h2') if h.get_text(strip=True)=='序論')
    ul = start.find_next('ul')
    links = ul.select('a[href]')
    if len(links) != 7:
        raise RuntimeError(f'Expected 7 intro lessons; found {len(links)}')
    return [{'unit':i,'url':urljoin(INDEX,a['href']).rstrip('/')+'/','title_ja':re.sub(r'^\d+','',a.get_text(strip=True)), 'title_zh':NAMES[i], 'ja':f'01-序論/ja/{i:02d}.md','zh':f'01-序論/zh-TW/{i:02d}-{NAMES[i]}.md'} for i,a in enumerate(links)]

def capture(item,items):
    i = item['unit']; urls = [item['url']]; pages = []; processed = set()
    while urls:
        url = urls.pop(0)
        if url in processed: continue
        if len(processed) >= 20: raise RuntimeError('Unexpected pagination loop')
        processed.add(url)
        suffix = '' if url == item['url'] else '-'+urlsplit(url).path.strip('/').split('/')[-1]
        html = cached_html(url,SOURCES/f'{i:02d}{suffix}.html')
        soup = BeautifulSoup(html,'html.parser')
        body = soup.select_one('article .post-content')
        if body is None: raise RuntimeError(f'Missing body: {url}')
        # Catalog links can redirect to a different chapter or contain double slashes.
        # Use the page's canonical URL before discovering numbered continuation pages.
        if not pages:
            canonical=soup.select_one('link[rel="canonical"][href]')
            if canonical:
                canonical_url=urljoin(url,canonical['href']).rstrip('/')+'/'
                if urlsplit(canonical_url).netloc==urlsplit(item['url']).netloc:
                    item['url']=url=canonical_url;processed.add(url)
        for a in soup.select('.post-page-numbers[href], .page-links a[href]'):
            new = urljoin(url,a['href']).rstrip('/')+'/'
            if new.startswith(item['url']) and new not in processed and new not in urls:
                urls.append(new)
        pages.append((url,soup,body))
    assets = {}; failures = []; media = []; notes = []; chunks = []; refs = []
    source_counts = {k:0 for k in ['img','audio','iframe','video']}
    fragments = []; headings = []
    def image_source(img):
        source=img.get('data-src') or img['src']
        if globals().get('RESOLVE_LINKED_IMAGE_PLACEHOLDERS',False) and ('not-for-guest' in source or 'dummy-image' in img.get('class',[])):
            parent=img.find_parent('a',href=True)
            if parent and re.search(r'\.(?:svg|png|jpe?g|gif|webp)(?:[?#].*)?$',parent['href'],re.I):
                return parent['href']
        return source
    def asset(url,kind):
        url = urljoin(item['url'],url)
        # WordPress audio counters do not identify a different asset.
        parsed = urlsplit(url)
        if re.fullmatch(r'_=[0-9]+',parsed.query):
            url = urlunsplit((parsed.scheme,parsed.netloc,parsed.path,'',''))
        if url in assets: return assets[url]['relative']
        name = re.sub(r'[^A-Za-z0-9._-]','_',unquote(Path(urlsplit(url).path).name))
        path = ROOT/'_assets'/SECTION_KEY/f'{i:02d}'/kind/(hashlib.sha256(url.encode()).hexdigest()[:10]+'-'+name)
        try:
            if not path.exists():
                r = fetch(url)
                if 'text/html' in r.headers.get('Content-Type',''): raise RuntimeError('HTML asset response')
                path.parent.mkdir(parents=True,exist_ok=True); path.write_bytes(r.content)
            data = path.read_bytes()
            if not data: raise RuntimeError('Empty asset')
            if path.suffix.lower()=='.svg':
                from xml.etree import ElementTree as ET
                if not ET.fromstring(data).tag.endswith('svg'): raise RuntimeError('Invalid SVG')
            elif kind=='images':
                from PIL import Image
                with Image.open(path) as image: image.verify()
            elif path.suffix.lower()=='.mp3' and not (data.startswith(b'ID3') or data[0]==255):
                raise RuntimeError('Invalid MP3 header')
            elif kind=='video' and b'ftyp' not in data[:64]:
                raise RuntimeError('Invalid MP4 header')
            rel = os.path.relpath(path,(ROOT/item['ja']).parent).replace('\\','/')
            assets[url]={'path':path.relative_to(ROOT).as_posix(),'relative':rel,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}
            return rel
        except Exception as e:
            failures.append({'url':url,'error':str(e)})
            return url
    for url,soup,body in pages:
        for x in body.select('.content-inner, #ez-toc-container, .button-continue, .page-links, script, style'):
            x.decompose()
        # Footnote references hold their complete note as HTML in title attributes.
        for x in body.select('.easy-footnote'):
            a=x.select_one('a'); n=len(notes)+1
            note_html=BeautifulSoup(a.get('title',''),'html.parser')
            note_tokens={}
            for img in note_html.select('img'):
                source_counts['img']+=1
                img['src']=asset(image_source(img),'images')
                for key in ['srcset','sizes','data-src','data-srcset']:img.attrs.pop(key,None)
                if globals().get('PRESERVE_ALL_IMAGES',False):
                    key=f'SQNOTEMEDIA{len(note_tokens)}TOKEN';note_tokens[key]=str(img);img.replace_with(key)
            for tag,kind in [('audio','audio'),('video','video')]:
                for element in note_html.select(tag):
                    source_counts[tag]+=1
                    src=element.select_one('source')
                    local=asset(src['src'] if src else element['src'],kind)
                    key=f'SQNOTEMEDIA{len(note_tokens)}TOKEN';note_tokens[key]='![]('+local+')'
                    element.replace_with('\n\n'+key+'\n\n')
            for frame in note_html.select('iframe'):
                source_counts['iframe']+=1
                link=urljoin(url,frame['src']);media.append(link)
                replacement=note_html.new_tag('a',href=link);replacement.string='外部媒體（需連線）';frame.replace_with(replacement)
            for link in note_html.select('a[href]'):link['href']=urljoin(url,link['href'])
            note=markdownify(str(note_html),heading_style='ATX').strip()
            for key,value in reversed(list(note_tokens.items())):note=note.replace(key,value)
            if not note: raise RuntimeError('Missing footnote')
            for link in re.findall(r'https?://[^\s)"<>]+',note): refs.append(link)
            notes.append(f'[^sq-{n}]: '+note.replace('\n','\n    '))
            x.replace_with(f'SQFOOTNOTE{n}TOKEN')
        for k in source_counts: source_counts[k]+=len(body.select(k))
        headings.extend(x.get_text(' ',strip=True) for x in body.select('h2,h3,h4,h5,h6'))
        for text in body.stripped_strings:
            fragments.extend(re.findall(r'[\u3040-\u30ff\u3400-\u9fffー、。]{12,}',text))
        tokens = {}
        def token(value):
            key=f'SQKEEPELEMENT{len(tokens)}TOKEN'; tokens[key]=value;return key
        for x in body.select('[id]'):
            ident=x['id']
            if ident and not ident.startswith(('audio-','video-')):
                heading=x.find_parent(['h2','h3','h4','h5','h6'])
                (heading or x).insert_before(token('<a id='+json.dumps(ident,ensure_ascii=False)+'></a>')+'\n\n')
        for img in body.select('img'):
            img['src']=asset(image_source(img),'images')
            for key in ['srcset','sizes','data-src','data-srcset']:img.attrs.pop(key,None)
            if globals().get('PRESERVE_ALL_IMAGES',False):img.replace_with(token(str(img)))
        for audio in body.select('audio'):
            src=audio.select_one('source'); local=asset(src['src'] if src else audio['src'],'audio')
            audio.replace_with('\n\n'+token('![]('+local+')')+'\n\n')
        for video in body.select('video'):
            src=video.select_one('source');local=asset(src['src'] if src else video['src'],'video')
            video.replace_with('\n\n'+token('![]('+local+')')+'\n\n')
        for frame in body.select('iframe'):
            link=urljoin(url,frame['src']);media.append(link)
            a=soup.new_tag('a',href=link);a.string='外部媒體（需連線）';frame.replace_with(a)
        for a in body.select('a[href]'):
            a['href']=urljoin(url,a['href'])
        for x in body.select('sub,sup'):
            if x.find_parent(['sub','sup']):continue
            # Protect the HTML: accidental signs may themselves be image nodes.
            x.replace_with(token(str(x)))
        for dl in body.select('dl'):
            for x in dl.select('dt,dd'):
                if globals().get('PRESERVE_DEFINITION_CONTENT',False):
                    x.name='p'
                else:
                    p=soup.new_tag('p');p.string=x.get_text(' ',strip=True);x.replace_with(p)
        if globals().get('SEPARATE_CHORD_SYMBOLS',False):
            for chord in body.select('.chblock'):
                chord.insert_before(' ');chord.insert_after(' ')
        chunk=markdownify(str(body),heading_style='ATX',bullets='-').strip()
        for key,value in reversed(list(tokens.items())):chunk=chunk.replace(key,value)
        chunks.append(chunk)
    md='\n\n'.join(chunks)+'\n\n'+'\n\n'.join(notes)
    for n in range(1,len(notes)+1):md=md.replace(f'SQFOOTNOTE{n}TOKEN',f'[^sq-{n}]')
    def normalize(s):
        s=re.sub(r'<[^>]+>','',s)
        s=re.sub(r'\]\([^\)\n]*\)','',s)
        return re.sub(r'[\s*_\\\[\]]','',s)
    missing=[x for x in fragments if normalize(x) not in normalize(md)]
    item['pages']=[u for u,_,_ in pages]
    item['counts']=source_counts;item['footnotes']=len(notes)
    item['heading_count']=len(headings)
    # Keep canonical body separately; final link rewriting is language-specific.
    (SOURCES/f'{i:02d}-body.md').write_text(md,encoding='utf-8')
    header=f'---\ntitle: {json.dumps(item["title_ja"],ensure_ascii=False)}\nsource: {item["url"]}\nlanguage: ja\nunit: {i}\n---\n\n# {i}. {item["title_ja"]}\n\n'
    target=ROOT/item['ja'];target.parent.mkdir(parents=True,exist_ok=True);target.write_text(header+md+'\n',encoding='utf-8')
    report={'schema_version':3,'unit':i,'pages':item['pages'],'counts':source_counts,'footnotes':len(notes),'headings':len(headings),'text_fragments_checked':len(fragments),'missing_text_fragments':missing,'external_media':media,'assets':assets,'failures':failures}
    (REPORTS/f'{SECTION_KEY}-{i:02d}-capture.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'unit':i,'pages':len(pages),'characters':len(md),'assets':len(assets),'failures':len(failures),'missing_fragments':len(missing)}),flush=True)
    if failures or missing:raise RuntimeError(f'Capture checks failed: {i}')

def main():
    SOURCES.mkdir(parents=True,exist_ok=True);REPORTS.mkdir(exist_ok=True)
    items=discover()
    for item in items:capture(item,items)
    (REPORTS/'intro-manifest.json').write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':main()
