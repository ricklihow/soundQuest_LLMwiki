"""Initial persistent wiki compiler. Sources are read-only and version-bound."""
from pathlib import Path
from urllib.parse import quote
import hashlib,json,re,os
from soundquest_wiki_seed import PAGES
R=Path(__file__).resolve().parents[1]
W=R/'wiki'
DATE='2026-12-07'
LABELS={'intro':'序論','prerequisite':'準備篇','melody':'旋律篇','chord':'和弦篇','rhythm':'節奏篇'}
def load(p):return json.loads((R/p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def relative(origin,target):return quote(os.path.relpath(target,origin.parent).replace('\\','/'),safe='/.-_')
def mdlink(origin,target,label):return f'[{label}]({relative(origin,target)})'
def plain(s):
 s=re.sub(r'<[^>]+>','',s)
 s=re.sub(r'!?\[([^\]]*)\]\([^\n]*?\)',r'\1',s)
 s=re.sub(r'\[\^[^\]]+\]','',s)
 return re.sub(r'[*_`]','',s).strip()
def content(s):
 if s.startswith('---'):s=re.sub(r'^---\r?\n.*?\r?\n---\s*','',s,count=1,flags=re.S)
 return s
def save_page(path,title,kind,sources,body,**meta):
 path.parent.mkdir(parents=True,exist_ok=True)
 props=dict(title=title,type=kind,created=DATE,updated=DATE,source_ids=sources,review_status='awaiting_human_review',**meta)
 front='---\n'+'\n'.join(k+': '+json.dumps(v,ensure_ascii=False) for k,v in props.items())+'\n---\n\n'
 path.write_text(front+'# '+title+'\n\n'+body.rstrip()+'\n',encoding='utf-8')
def main():
 assert not (W/'index.md').exists(),'Wiki exists. Use incremental maintenance; do not overwrite it.'
 records=[]
 for sec in ('intro','prerequisite','melody'):
  for x in load(f'_reports/{sec}-manifest.json'):
   n=x['unit'];records.append(dict(id=f'{sec}-{n:02d}',section=sec,unit=n,title=Path(x['zh']).stem.split('-',1)[1],ja_title=x['title_ja'],translated=x['zh'],japanese=x['ja'],raw=f'_sources/{sec}/{n:02d}-body.md',url=x['url']))
 for sec in ('chord','rhythm'):
  for x in load(f'_reports/{sec}-translation-progress.json')['units']:
   n=x['unit'];r=load(f'_reports/{sec}-{n:02d}-translation.json');p=R/x['zh_TW'];text=p.read_text(encoding='utf-8')
   url=re.search(r'^source: (.+)$',text,re.M).group(1).strip('"')
   candidates=list(p.parent.parent.joinpath('ja').glob(p.name.split('-',1)[0]+'*.md'))
   assert len(candidates)==1,(sec,n,candidates)
   records.append(dict(id=f'{sec}-{n:02d}',section=sec,unit=n,chapter_unit=r['source_unit'],title=r['title'],ja_title=x['title_ja'],translated=x['zh_TW'],japanese=candidates[0].relative_to(R).as_posix(),raw=r['source_body'],url=url))
 assert len(records)==191 and len({x['id'] for x in records})==191
 byid={x['id']:x for x in records}
 snapshots={}
 for r in records:
  r['hashes']={k:sha(R/r[k]) for k in ('translated','japanese','raw')}
  r['card']=f'wiki/sources/{r["id"]}.md'
  for k in ('translated','japanese','raw'):snapshots[r[k]]=r['hashes'][k]
 snapshots['LLMwiki.md']=sha(R/'LLMwiki.md')
 related={r['id']:[] for r in records}
 pagepaths={p['slug']:W/p['kind']/(p['slug']+'.md') for p in PAGES}
 for p in PAGES:
  for sid in p['sources']:
   assert sid in byid,sid
   related[sid].append((pagepaths[p['slug']],p['title']))
 for p in PAGES:
  origin=pagepaths[p['slug']]
  body=p['text']+'\n\n## 相關知識\n\n'
  body+=' · '.join(mdlink(origin,pagepaths[s],next(p['title'] for p in PAGES if p['slug']==s)) for s in p['related'])
  body+='\n\n## 來源與依據\n\n'
  body+='\n'.join('- '+mdlink(origin,R/byid[s]['card'],LABELS[byid[s]['section']]+f' {byid[s]["unit"]}｜'+byid[s]['title']) for s in p['sources'])
  body+='\n\n本頁為依教材整理的知識綜整，並非原文全文；學習流程與練習建議屬 wiki 整理者的安排。尚待獨立人工審校。'
  save_page(origin,p['title'],p['kind'],p['sources'],body,compilation='authored_synthesis')
 for r in records:
  path=R/r['card'];s=content((R/r['translated']).read_text(encoding='utf-8'))
  headings=[plain(m[2]) for m in re.finditer(r'^(#{2,3}) (.+)$',s,re.M)]
  paragraphs=[]
  for b in s.split('\n\n'):
   if not b.strip() or b.lstrip().startswith(('#','>','!','[','<','|','---','- ','```')):continue
   b=plain(b)
   if len(b)<35 or '←' in b or '→' in b or '書籤'==b or 'Bookmark'==b:continue
   if len(b)>420:b=b[:420]+'……〔節錄至此，完整語境請讀全文〕'
   paragraphs.append(b)
   if len(paragraphs)==2:break
  assert paragraphs,r['id']
  body=f'來源 ID：`{r["id"]}`。{LABELS[r["section"]]}，全篇單元 {r["unit"]}。'
  if 'chapter_unit' in r and r['chapter_unit']!=r['unit']:body+=f' 章內原編號：{r["chapter_unit"]}；不可與全篇 ID 混用。'
  body+='\n\n'+ ' · '.join([mdlink(path,R/r['translated'],'台灣華語全文'),mdlink(path,R/r['japanese'],'日文全文'),mdlink(path,R/r['raw'],'擷取正文'),f'[原網站]({r["url"]})'])
  body+='\n\n## 教材導讀節錄\n\n以下是現行譯文開頭的文字節錄，用於辨識本篇內容，不是另行完成的逐篇語意摘要。\n\n'
  body+='\n\n'.join('\n'.join('> '+line for line in b.splitlines()) for b in paragraphs)
  body+='\n\n## 內容路標\n\n'+('\n'.join('- '+h for h in headings) or '本篇沒有二、三級標題；請直接閱讀全文。')
  body+='\n\n## 已編入的知識頁\n\n'
  body+=('\n'.join('- '+mdlink(path,p,t) for p,t in related[r['id']]) if related[r['id']] else '本篇已建來源卡與主題索引；尚無單獨的跨篇概念綜整。這不代表本篇全文未擷取或未翻譯。')
  body+='\n\n'+mdlink(path,W/'topics'/(r['section']+'.md'),'返回'+LABELS[r['section']]+'主題')
  body+='\n\n## 版本與使用狀態\n\n來源快照與 SHA-256 記錄於 `wiki/_meta/source-manifest.json`。現行譯文已完成前階段 AI 校訂與圖片譯註，獨立人工審校未完成。wiki 摘錄與綜整不能替代原圖、音訊及完整論證。'
  save_page(path,LABELS[r['section']]+f' {r["unit"]}｜'+r['title'],'source',[r['id']],body,ingest_status='registered_and_excerpted',original_title=r['ja_title'])
 topictext={
 'intro':'先建立對音樂理論的使用觀點：理論有歷史與流派，教材規範需要連同用途閱讀。序論也是理解自由派定位與規劃學習路線的入口。',
 'prerequisite':'從音名、音階、中心音與音程建立共通語言，再理解五度圈、音色與包絡。這些是旋律、和弦與節奏分析互相接通的基礎。',
 'melody':'從動機與旋律方向出發，逐步加入 Kernel、Shell、音階、K／S 分析與配和聲。水平旋律與垂直和聲要保留不同座標，最後再合併判讀。',
 'chord':'先認識基本和弦與連接，再擴展到借用、變化與配置；後段分別進入爵士、古典與跨流派比較。全篇共有 109 個來源 ID，部分章內編號另有一套。',
 'rhythm':'由拍、拍子與細分建立時間框架，再看重音、切分、Clave、Shuffle、拍號與複節奏。避免把拍的層次、實際發聲與演奏重音混在一起。'}
 for sec,title in LABELS.items():
  origin=W/'topics'/f'{sec}.md';rr=[r for r in records if r['section']==sec]
  pp=[p for p in PAGES if any(byid[s]['section']==sec for s in p['sources'])]
  body=topictext[sec]+'\n\n## 概念與跨篇閱讀\n\n'+'\n'.join('- '+mdlink(origin,pagepaths[p['slug']],p['title']) for p in pp)
  body+='\n\n## 全部來源單元\n\n'+'\n'.join('- '+mdlink(origin,R/r['card'],f'{r["unit"]}｜{r["title"]}') for r in rr)
  save_page(origin,title+'｜主題總覽','topic',[r['id'] for r in rr],body,compilation='guided_index')
 origin=W/'entities/soundquest.md'
 save_page(origin,'SoundQuest 與自由派音樂理論','entity',['intro-02','intro-05','intro-06'],'''SoundQuest 是本知識庫的教材來源；本地教材標示原作者為 yuta yoshimatsu。自由派音樂理論以流行音樂為優先，並介紹、比較不同理論體系。

本 wiki 對其內容作第二層整理，不把自由派自訂術語宣稱為所有流派的共同標準，也不宣稱已重新查證教材全部歷史敘述。作者署名與原文網址保留在來源教材及來源卡。

## 來源

'''+ '\n'.join('- '+mdlink(origin,R/byid[s]['card'],byid[s]['title']) for s in ['intro-02','intro-05','intro-06']))
 origin=W/'issues/review-and-differences.md'
 human=R/'_reports/human-review/intro/00-審校入口.md'
 body='這裡保留「知識差異」與「翻譯／版本待辦」，不把兩者混成同一種錯誤。\n\n'
 body+='## 翻譯與人工審校\n\n五大篇共 191 單元已有全文與圖片譯註；獨立人工審校仍待辦。序論已有 7 項候選修文，尚未獲得人工決定。\n\n'+mdlink(origin,human,'序論人工審校入口')+' · '+mdlink(origin,human.with_name('01-疑義清單.md'),'七項疑義')
 body+='\n\n## 不宜硬合併的定義\n\n- Kernel 與 Shell 的參照中心不同。\n- 古典、爵士、黎曼等功能分類需分開記錄前提。\n- parallel／Parallele 需附語言與體系。\n- Backbeat 與細分格線中的反拍不完全等同。\n\n以上是已辨識的範圍差異，不是宣稱哪一方一定錯。詳見比較頁。'
 body+='\n\n## 來源限制\n\n少量低解析度書封細字無法可靠辨讀；圖片未重製；外部平台互動與影片字幕不在這次 wiki 編譯範圍。Obsidian 尚未由實際使用者逐頁驗收。歷史與平台的「現在」沿用原教材語境。'
 body+='\n\n## 後續維護\n\n來源譯文或原文變更時，以雜湊偵測版本差異，再人工或 AI 閱讀改動，更新受影響概念與綜整。不要只更新雜湊就宣稱語意已重新核對。'
 save_page(origin,'待確認事項與流派差異','issue',['intro-00','intro-02','chord-97','chord-103','rhythm-05'],body)
 origin=W/'glossary.md'
 aliases=[('Kernel／原質','kernel'),('Shell／表質','shell'),('K／S','ks'),('Parity／奇偶性','parity'),('Re-shell','reshell'),('CST／和弦音階理論','chord-scale'),('T／S／D／功能和聲','function'),('Parallel／Relative／同主音／關係調','tonality'),('PLR／新黎曼','neo-riemann'),('Subdivision／細分','subdivision'),('Backbeat／Syncopation／切分','accent'),('Voicing／配置','voicing'),('Polysemy／多義性','polysemy')]
 body='術語導覽保留外文，方便跨篇查找；定義依頁面所列來源與適用範圍閱讀。\n\n'+'\n'.join('- '+mdlink(origin,pagepaths[s],a) for a,s in aliases)
 body+='\n\n'+mdlink(origin,W/'comparisons/parallel-relative.md','parallel 術語差異專頁')
 save_page(origin,'術語導覽','glossary',[],body)
 origin=W/'index.md'
 body='以問題與概念進入教材，也能回到 191 篇完整來源。新 wiki 是綜整層，原有全文、附件與審校資料留在原路徑。\n\n'
 body+='## 先從這裡開始\n\n'+'\n'.join('- '+mdlink(origin,pagepaths[s],next(p['title'] for p in PAGES if p['slug']==s)) for s in ['learning-path','analysis-workflow','kernel-shell','beat-layers'])
 body+='\n\n'+mdlink(origin,W/'glossary.md','術語導覽')+' · '+mdlink(origin,W/'issues/review-and-differences.md','待確認事項')+' · '+mdlink(origin,W/'log.md','更新日誌')+' · '+mdlink(origin,W/'AGENTS.md','維護規約')
 body+='\n\n## 五大主題\n\n'+'\n'.join('- '+mdlink(origin,W/'topics'/f'{s}.md',f'{t}：{sum(r["section"]==s for r in records)} 篇') for s,t in LABELS.items())
 for kind,label in [('concepts','核心概念'),('comparisons','比較'),('syntheses','跨篇綜整'),('queries','已整理的問答')]:
  body+='\n\n## '+label+'\n\n'+'\n'.join('- '+mdlink(origin,pagepaths[p['slug']],p['title'])+'：'+plain(p['text'].split('\n\n')[0])[:85] for p in PAGES if p['kind']==kind)
 body+='\n\n## 實體\n\n- '+mdlink(origin,W/'entities/soundquest.md','SoundQuest 與自由派音樂理論')
 body+='\n\n## 全部來源卡\n\n來源卡的導讀是原譯文節錄，不代表每篇已完成獨立語意摘要；已綜整的概念由卡片的反向連結指引。\n'
 for sec,title in LABELS.items():
  body+='\n### '+title+'\n\n'+'\n'.join('- '+mdlink(origin,R/r['card'],r['id']+'｜'+r['title']) for r in records if r['section']==sec)+'\n'
 save_page(origin,'SoundQuest 知識庫','index',[],body)
 save_page(W/'log.md','知識庫更新日誌','log',[],f'''## [{DATE}] ingest | SoundQuest 初始教材集

登錄五大篇 191 個來源單元，建立版本快照、來源卡與五個主題索引。新建 {len(PAGES)} 篇概念、比較、綜整及問答頁；另建實體頁、術語導覽與待確認事項。來源卡使用現行譯文導讀節錄，並未宣稱逐篇新寫完整語意摘要。教材與原始資料不移動、不改寫。

AI 綜整與人審完成狀態分開記錄；原有審校待辦及辨讀限制延續。後續操作需在本日誌追加事件，不能重寫已發生的紀錄。
''')
 meta=W/'_meta';meta.mkdir(exist_ok=True)
 (meta/'source-manifest.json').write_text(json.dumps({'created':DATE,'source_count':len(records),'source_of_truth':'local immutable snapshots; translations human-review pending','sources':records,'input_hashes':snapshots},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 for name,h in snapshots.items():assert sha(R/name)==h, 'Source modified: '+name
 entry=R/'06-知識庫.md'
 assert not entry.exists()
 entry.write_text('# SoundQuest｜主題與概念知識庫\n\n[進入知識庫](wiki/index.md) · [依任務選擇路線](wiki/syntheses/learning-path.md) · [搜尋及維護說明](wiki/README.md)\n\n原有五大篇全文與附件保留原位。知識庫提供跨篇概念、比較與來源追溯，並保留人工審校與辨讀限制。\n',encoding='utf-8')
 print(json.dumps({'source_cards':len(records),'authored_synthesis_pages':len(PAGES),'input_files_preserved':len(snapshots)},ensure_ascii=False))
if __name__=='__main__': main()
