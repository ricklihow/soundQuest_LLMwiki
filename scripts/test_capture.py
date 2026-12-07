"""One-article SoundQuest extraction pilot; retain sources for inspection."""
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import hashlib
import json
import re
import time
import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

URL = 'https://soundquest.jp/quest/prerequisite/scale-1/'
ROOT = Path(__file__).resolve().parents[1] / 'pilot'
ROOT.mkdir(exist_ok=True)
SESSION = requests.Session()
SESSION.headers['User-Agent'] = 'SoundQuestPersonalStudyPilot/0.1'

def fetch(url):
    r = SESSION.get(url, timeout=45)
    r.raise_for_status()
    return r

def main():
    source = ROOT / 'source.html'
    html = source.read_text(encoding='utf-8') if source.exists() else fetch(URL).content.decode('utf-8')
    (ROOT / 'source.html').write_text(html, encoding='utf-8')
    soup = BeautifulSoup(html, 'html.parser')
    article = soup.select_one('article')
    body = article.select_one('.post-content')
    if body is None:
        raise RuntimeError('Article body missing')
    title = soup.h1.get_text(strip=True)
    original_counts = {t:len(body.select(t)) for t in ['img','audio','iframe']}
    pagination = [x.get('href') for x in soup.select('.post-page-numbers[href]')]
    if pagination:
        raise RuntimeError('This single-page pilot does not merge pagination')
    for x in body.select('.content-inner, #ez-toc-container, .button-continue, script, style'):
        x.decompose()
    headings = [x.get_text(strip=True) for x in body.select('h2,h3,h4')]
    # Keep long source text fragments for a deterministic omission check.
    fragments = re.findall(r'[\u3040-\u30ff\u3400-\u9fffー、。]{12,}',body.get_text())
    footnotes = []
    for i, x in enumerate(body.select('.easy-footnote'), 1):
        a = x.select_one('a')
        note = markdownify(a.get('title',''), heading_style='ATX').strip()
        if not note:
            raise RuntimeError('Missing footnote text')
        footnotes.append(f'[^sq-{i}]: ' + note.replace('\n','\n    '))
        x.replace_with(f'SQFOOTNOTE{i}TOKEN')
    assets, failures, cached = [], [], {}
    def download(url, kind):
        url = urljoin(URL,url)
        if url in cached:
            return cached[url]
        name = re.sub(r'[^A-Za-z0-9._-]', '_',unquote(Path(urlsplit(url).path).name))
        rel = Path('assets') / kind / (hashlib.sha256(url.encode()).hexdigest()[:10]+'-'+name)
        target = ROOT / rel
        try:
            if not target.exists():
                r = fetch(url)
                if 'text/html' in r.headers.get('Content-Type',''):
                    raise RuntimeError('Received HTML instead of asset')
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_bytes(r.content)
                time.sleep(0.3)
            data = target.read_bytes()
            if not data:
                raise RuntimeError('Empty asset')
            if target.suffix == '.svg':
                import xml.etree.ElementTree as ET
                if not ET.fromstring(data).tag.endswith('svg'):
                    raise RuntimeError('Invalid SVG')
            elif kind == 'images':
                from PIL import Image
                with Image.open(target) as image:
                    image.verify()
            elif target.suffix == '.mp3':
                if not (data.startswith(b'ID3') or data[0] == 255):
                    raise RuntimeError('Invalid MP3 header')
            assets.append({'url':url,'path':rel.as_posix(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
            cached[url] = rel.as_posix()
            return rel.as_posix()
        except Exception as e:
            failures.append({'url':url,'error':str(e)})
            return url
    for img in body.select('img'):
        img['src'] = download(img.get('data-src') or img['src'],'images')
        for key in ['srcset','sizes','data-src','data-srcset']:
            img.attrs.pop(key,None)
    for audio in body.select('audio'):
        src = audio.select_one('source')
        local = download(src['src'] if src else audio['src'],'audio')
        # Markdownify removes the escape; insert Obsidian syntax afterwards.
        audio.replace_with('\n\nSQAUDIOTOKEN'+str(len(cached))+'END\n\n')
        cached['token:'+str(len(cached))] = local
    external = []
    for frame in body.select('iframe'):
        url = urljoin(URL,frame['src'])
        external.append(url)
        a = soup.new_tag('a',href=url)
        a.string = 'Spotify（需連線）' if 'spotify.com' in url else '外部媒體（需連線）'
        frame.replace_with(a)
    for a in body.select('a[href]'):
        a['href'] = urljoin(URL,a['href'])
    # Keep music notation rather than silently dropping superscript/subscript.
    for x in body.select('sub,sup'):
        value = x.get_text()
        x.replace_with(value if value.startswith('(') else '('+value+')')
    for dl in body.select('dl'):
        for x in dl.select('dt,dd'):
            p = soup.new_tag('p'); p.string = x.get_text(' ',strip=True); x.replace_with(p)
    md = markdownify(str(body),heading_style='ATX',bullets='-').strip()
    md = re.sub(r'SQAUDIOTOKEN(\d+)END',lambda m:'![]('+cached['token:'+m[1]]+')',md)
    for i in range(1,len(footnotes)+1):
        md = md.replace(f'SQFOOTNOTE{i}TOKEN',f'[^sq-{i}]')
    md = re.sub(r'\n{3,}','\n\n',md)
    md = f'---\ntitle: {json.dumps(title,ensure_ascii=False)}\nsource: {URL}\n---\n\n# {title}\n\n'+md+'\n\n'+'\n\n'.join(footnotes)+'\n'
    (ROOT / 'scale-1.md').write_text(md,encoding='utf-8')
    def normalize(text):
        return re.sub(r'[\s*_\\]','',text)
    comparable = normalize(md)
    missing_fragments = [x for x in fragments if normalize(x) not in comparable]
    missing_headings = [x for x in headings if normalize(x) not in comparable]
    local_refs = re.findall(r'!\[[^\]]*\]\((assets/[^)]+)\)',md)
    broken = [x for x in local_refs if not (ROOT/x).is_file()]
    report = {'url':URL,'title':title,'scope':'one article, one page; no browser rendering tested', 'source_counts':original_counts,'local_image_embeds':len([x for x in local_refs if '/images/' in x]),'local_audio_embeds':len([x for x in local_refs if '/audio/' in x]),'external_media_links':external,'footnotes':len(footnotes),'headings_checked':len(headings),'missing_headings':missing_headings,'source_text_fragments_checked':len(fragments),'missing_text_fragments':missing_fragments,'broken_local_embeds':broken,'download_failures':failures,'assets':assets}
    report['passed'] = not (failures or broken or missing_fragments or missing_headings) and len(local_refs)==original_counts['img']+original_counts['audio'] and len(external)==original_counts['iframe']
    (ROOT / 'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['assets','title']},ensure_ascii=True,indent=2))
    if not report['passed']:
        raise SystemExit(1)

if __name__ == '__main__':
    main()
