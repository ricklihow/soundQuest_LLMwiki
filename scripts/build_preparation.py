"""Capture preparation units 1–11 using the established extraction pipeline."""
import json,re
from urllib.parse import urljoin,urlsplit
from bs4 import BeautifulSoup
import build_intro as capture

ROOT=capture.ROOT
capture.SECTION_KEY='prerequisite'
capture.SOURCES=ROOT/'_sources/prerequisite'
NAMES=['開始準備','認識聲音的名稱','大音階與小音階','中心音與調性','音階的構造①全音與半音','音階的構造②從音程排列出發','調與調號','度數與音程','五度圈','音色①頻率與泛音','音色②振幅包絡']
URL='https://soundquest.jp/category-archive-prerequisite/'

def main():
    capture.SOURCES.mkdir(parents=True,exist_ok=True)
    soup=BeautifulSoup(capture.cached_html(URL,capture.SOURCES/'category-index.html'),'html.parser')
    links=[];seen=set()
    for a in soup.select('a[href]'):
        url=urljoin(URL,a['href']).rstrip('/')+'/'
        if '/quest/prerequisite/' in url and url not in seen:
            links.append((url,a.get_text(' ',strip=True)));seen.add(url)
    if len(links)!=11:raise RuntimeError(f'Expected 11 lessons, found {len(links)}')
    items=[{'unit':i,'section':'prerequisite','url':url,'title_ja':re.sub(r'^\d+\s*','',title),'title_zh':NAMES[i-1],'ja':f'02-準備篇/ja/{i:02d}.md','zh':f'02-準備篇/zh-TW/{i:02d}-{NAMES[i-1]}.md'} for i,(url,title) in enumerate(links,1)]
    # Persist the intended scope before downloads so interrupted runs are resumable.
    manifest=ROOT/'_reports/prerequisite-manifest.json'
    manifest.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
    for item in items:
        capture.capture(item,items)
        manifest.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__':main()
