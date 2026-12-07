"""Resumable capture of the 51 numbered melody lessons; skip verified captures."""
from pathlib import Path
from urllib.parse import urljoin
import json,re,sys,traceback
from bs4 import BeautifulSoup
import build_intro as capture

ROOT=capture.ROOT
capture.SECTION_KEY='melody'
capture.SOURCES=ROOT/'_sources/melody'
CHAPTERS=[(1,13,'結構拆解'),(14,22,'旋律與和弦'),(23,32,'音階探索'),(33,41,'Shell研究'),(42,51,'和聲配置解析')]
NAMES=['開始學旋律理論','動機的呈示、發展與消解','級進與跳進','音名與唱名','半音進行與傾向性','去四、七音階','幾種五聲與六聲音階','旋律與伴奏的時間關係','調性引力論①傾向性與解決','調性引力論②收束與發散','調性引力論③Kernel','調性引力論④音域分區','饒舌音高與調的關係','旋律的水平與垂直','旋律的雙重位置資訊','調性引力論⑤Shell','Root Shell的用法','3rd Shell的用法','5th Shell的用法','7th Shell的用法','進行K／S分析','合聲的基礎理論','三種小音階','藍調音','半音化手法','全音音階','七種教會調式','多利安調式','混合利底亞調式','弗里吉安調式','教會調式總整理','小音階的傾向性','斜線和弦與Shell','偶數Shell的解決方式','2nd Shell的用法','4th Shell的用法','6th Shell的用法','自然Shell與變化Shell','變化音的傾向性與抵銷','同主音小調與變化Shell','調性引力論⑥調配音階','Order與獨立、從屬','配置Shell與Re-shell','反向、斜向與平行進行','奇偶性與連接系統','詳細度數與Shell傾向性','單音的和聲配置','和聲配置①三個過程','和聲配置②考慮脈絡','和聲配置③和弦性質的變化','和聲配置④垂直思考與解析度']

def main():
    capture.SOURCES.mkdir(parents=True,exist_ok=True)
    url='https://soundquest.jp/category-archive-melody/'
    soup=BeautifulSoup(capture.cached_html(url,capture.SOURCES/'category-index.html'),'html.parser')
    numbered={};extras={}
    for a in soup.select('a[href]'):
        link=urljoin(url,a['href']).rstrip('/')+'/'
        if '/quest/melody/' not in link:continue
        title=a.get_text(' ',strip=True);m=re.match(r'^(\d+)\s*(.+)',title)
        if m and 1<=int(m[1])<=51:numbered[int(m[1])]=(link,m[2])
        elif 'ゲートウェイ' in title:extras[link]=title
    if set(numbered)!=set(range(1,52)):raise RuntimeError(f'Numbered lesson mismatch: {sorted(numbered)}')
    manifest=ROOT/'_reports/melody-manifest.json'
    old={x['unit']:x for x in json.loads(manifest.read_text(encoding='utf-8'))} if manifest.exists() else {}
    items=[]
    for i in range(1,52):
        chapter=next(n for n,(start,end,label) in enumerate(CHAPTERS,1) if start<=i<=end)
        folder=f'03-旋律篇/{chapter:02d}-{CHAPTERS[chapter-1][2]}'
        link,title=numbered[i]
        item={'unit':i,'section':'melody','chapter':chapter,'chapter_title':CHAPTERS[chapter-1][2],'url':link,'title_ja':title,'title_zh':NAMES[i-1],'ja':f'{folder}/ja/{i:02d}.md','zh':f'{folder}/zh-TW/{i:02d}-{NAMES[i-1]}.md'}
        if old.get(i,{}).get('url')==link:
            for key in ['pages','counts','footnotes','heading_count']: 
                if key in old[i]:item[key]=old[i][key]
        items.append(item)
    def save():manifest.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
    save()
    (ROOT/'_reports/melody-extras.json').write_text(json.dumps(extras,ensure_ascii=False,indent=2),encoding='utf-8')
    start=int(sys.argv[1]) if len(sys.argv)>1 else 1
    end=int(sys.argv[2]) if len(sys.argv)>2 else 51
    for item in items:
        i=item['unit']
        if not start<=i<=end:continue
        report=ROOT/f'_reports/melody-{i:02d}-capture.json'
        if report.exists() and (capture.SOURCES/f'{i:02d}-body.md').exists() and item.get('pages'):
            r=json.loads(report.read_text(encoding='utf-8'))
            if r.get('schema_version',0)>=3 and not r['failures'] and not r['missing_text_fragments'] and all((ROOT/a['path']).exists() for a in r['assets'].values()):
                print(f'SKIP verified capture {i:02d}',flush=True);continue
        try:
            capture.capture(item,items)
        except Exception as e:
            print(f'ERROR {i:02d}: {type(e).__name__}: {e}',flush=True)
            (ROOT/f'_reports/melody-{i:02d}-error.txt').write_text(traceback.format_exc(),encoding='utf-8')
        finally:
            save()
            try:
                import melody_progress
                melody_progress.refresh()
            except Exception as e:print('Progress refresh:',repr(e),flush=True)

if __name__=='__main__':main()
