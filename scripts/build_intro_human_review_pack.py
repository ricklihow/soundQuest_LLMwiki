"""Build version-bound review copies; never grant human approval or edit lessons."""
from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
from datetime import datetime,timezone
import hashlib,json,re,os
R=Path(__file__).resolve().parents[1]
OUT=R/'_reports/human-review/intro'
def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()
def link(p): return quote(os.path.relpath(p,OUT).replace('\\','/'),safe='/.-_')
def q(s): return '\n'.join('> '+x if x else '>' for x in s.splitlines())
def render(s,n,lang,protected):
 for token,value in protected.items(): s=s.replace(token,value)
 assert not re.search(r'SQPROTECTED\d+TOKEN',s)
 # Draft/template links are relative to _sources/intro (same depth as lessons).
 def rebase(url):
  parts=urlsplit(url)
  if parts.scheme or url.startswith('#') or not parts.path: return url
  target=(R/'_sources/intro'/unquote(parts.path)).resolve()
  assert target.is_relative_to(R.resolve()),url
  assert target.exists(),(n,url)
  return link(target)+('?' + parts.query if parts.query else '')+('#'+parts.fragment if parts.fragment else '')
 s=re.sub(r'(\]\()([^\s)]+)',lambda m:m[1]+rebase(m[2]),s)
 s=re.sub(r'((?:src|href)=")([^"]+)',lambda m:m[1]+rebase(m[2]),s)
 s=re.sub(r'\[\^([^\]]+)\]',lambda m:f'[^review-{lang}-{n:02d}-{m[1]}]',s)
 s=re.sub(r'<a id="[^"]+"></a>','',s)
 return s

ISSUES=[
 ('IR-001',0,21,'術語／圖片譯註','パラレルマイナーコード','平行小調和弦','建議改為「同主音小調和弦」。已目視原截圖，片假名 parallel minor 指同主音小調；台灣用語若寫「平行小調」，容易與日文平行調（關係調）混淆。','高；AI 建議，待人審決定'),
 ('IR-002',1,67,'作者語氣','音楽にルールなんてありません','音樂沒有什麼非遵守不可的規則','現譯用「非遵守不可」闡明意思；請決定是否保留這種釋義，或改為「音樂沒有什麼規則」以貼近原文斷言，再由後文說明。','風格決策；非已確定誤譯'),
 ('IR-003',2,20,'指涉／歷史敘述','そこにはこのキリスト教の信仰があるのだとも言えます','或許就能看到這種信仰','建議保留明確指涉「基督教信仰」，例如「也可以說，其根源包含這種基督教信仰」。另請核對「被這種價值觀束縛近千年」譯為「受它影響」是否弱化作者語氣。這是譯文忠實度問題，未進行外部史實查證。','中；待人審'),
 ('IR-004',3,25,'增譯／語氣','これを“正しい型”だとするのはナンセンス','把這當成唯一「正確的模式」並不合理','「唯一」不見於這句原文，建議刪除，避免擴大批評的對象；原文另有上下文，請連同整段判斷。','高；待人審'),
 ('IR-005',4,17,'語氣強度','絶対に絵画の時ほどスラスラとは分析の言葉が出てこないはずです','分析的詞語，應該不會像剛才看畫那樣自然湧出','「絶対に」強調肯定程度，現譯較柔和；請與 IR-002 一併決定教學口吻的強弱尺度。','風格決策；待人審'),
 ('IR-006',5,17,'章節導覽／來源保留','VI章…モダンジャズ理論、VII章…古典派理論','和弦篇第六章…現代爵士理論…第七章…古典樂派理論','本機目錄另有「連接系理論」，可能導致資料夾排序與網站羅馬章號不同。應以網站章號 VI／VII 為準，勿按資料夾第幾個重編；人審核對連結目的地即可。','導覽檢核；不是已確認翻譯錯誤'),
 ('IR-007',6,25,'語氣強度','I章までの知識でも十分です','只學到第一章也可能足夠','原文此條件下是「已經足夠」，現譯加入「可能」。建議「如果音樂風格較簡單，第一章的知識就已經足夠」。','中；待人審'),
]
def main():
 OUT.mkdir(parents=True,exist_ok=True)
 # Do not overwrite a human's checkmarks or comments on rerun.
 assert not (OUT/'00-審校入口.md').exists(),'Review pack exists; preserve reviewer edits.'
 manifest=json.loads((R/'_reports/intro-manifest.json').read_text(encoding='utf-8'))
 images=json.loads((R/'_translations/image-annotations/intro.json').read_text(encoding='utf-8'))
 result={'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'intro 0–6','human_reviewed':0,'human_reviewer':None,'status':'prepared_awaiting_independent_human_review','ai_scope':'existing review snapshot and file integrity verified; targeted passages listed in issues examined; not a new full semantic review','units':[],'issues':[]}
 source_hashes={}
 for item in manifest:
  n=item['unit'];r=json.loads((R/f'_reports/localization-review/intro-{n:02d}.json').read_text(encoding='utf-8'))
  for v in r['files'].values():
   actual=sha((R/v['path']).read_text(encoding='utf-8'))
   assert actual==v['sha256'],v['path']
   source_hashes[v['path']]=actual
  mapping=json.loads((R/f'_sources/intro/{n:02d}-protected.json').read_text(encoding='utf-8'))
  ann=next(x for x in images['units_detail'] if x['unit']==n)['annotations']
  published=(R/item['zh']).read_text(encoding='utf-8')
  for a in ann:
   assert published.count(a['annotation'])==1,(n,a['asset'])
   assert hashlib.sha256((R/a['asset']).read_bytes()).hexdigest()==a['asset_sha256']
  f=OUT/f'{n:02d}-逐段審校.md'
  lines=[f'# 序論 {n}｜{item["title_zh"]}：逐段審校','', '[審校入口](00-審校入口.md) · [疑義清單](01-疑義清單.md) · [術語表](02-術語與審校標準.md)', '',f'[現行譯文]({link(R/item["zh"])}) · [日文來源]({link(R/r["files"]["source"]["path"])})','',f'對照區塊：{len(r["alignment"])}；圖片譯註：{len(ann)}。區塊編號沿用既有紀錄，從 0 起算。','', '人工審校者：＿＿＿＿　日期：＿＿＿＿　版本：見 review-manifest.json。','', '- [ ] 全文、引文與註腳已逐段核對','- [ ] 圖內文字譯註已對照原圖','- [ ] 疑義已處理並記錄修改決定','- [ ] 本篇人工審校完成（只由實際審校者勾選）','']
  if n==5: lines+=['> 已知限制：和聲教材封面的部分人名與小字職銜無法可靠辨讀；請保留限制或補充清晰來源，不猜補。','']
  for x in r['alignment']:
   k=x['source_block'];assert sha(x['source'])==x['source_sha256'] and sha(x['translation'])==x['translation_sha256']
   ids=[i[0] for i in ISSUES if i[1:3]==(n,k)]
   lines += [f'## 區塊 {k:03d}', '', '- [ ] 人工核對完成','',('待確認：'+ '、'.join(ids)+'，見疑義清單。\n') if ids else '', '**日文原文**','',q(render(x['source'],n,'ja',mapping)),'','**現行台灣華語譯文**','',q(render(x['translation'],n,'zh',mapping)),'','**審校意見／建議修文：**','', '（待填）','']
  f.write_text('\n'.join(lines),encoding='utf-8')
  result['units'].append({'unit':n,'title':item['title_zh'],'review_copy':f.relative_to(R).as_posix(),'source_blocks':len(r['alignment']),'image_annotations':len(ann),'human_status':'pending','reviewer':None,'reviewed_at':None,'bound_files':r['files']})
 lines=['# 序論審校疑義清單','','本表是 AI 的定點複核與候選修文，不代表人工已確認。現行正文尚未因本表而變更。','']
 for ident,n,k,kind,ja,zh,proposal,confidence in ISSUES:
  result['issues'].append({'id':ident,'unit':n,'source_block':k,'kind':kind,'source_excerpt':ja,'current_translation_excerpt':zh,'proposal':proposal,'assessment':confidence,'human_decision':'pending'})
  lines += [f'## {ident}｜第 {n} 篇・區塊 {k:03d}｜{kind}','',f'[前後文]({n:02d}-逐段審校.md#區塊%20{k:03d})','',f'原文：{ja}','',f'現譯：{zh}','',f'建議／確認事項：{proposal}','',f'判定：{confidence}。','', '- [ ] 人工已決定','', '決定（採納／保留／另改）：＿＿＿＿','理由與修文：＿＿＿＿','審校者／日期：＿＿＿＿','']
 (OUT/'01-疑義清單.md').write_text('\n'.join(lines),encoding='utf-8')
 (OUT/'02-術語與審校標準.md').write_text('''# 序論術語與審校標準（試審版）

先試審第 0、1 篇，再由人審確立標準，套用到第 2～6 篇。以下是建議，不是已核准的全書術語規範。

| 原文／概念 | 建議台灣華語 | 核對重點 |
| --- | --- | --- |
| 音楽理論 | 音樂理論；一般敘述可用樂理 | 不把所有理論收窄為基礎樂理 |
| 自由派音楽理論 | 自由派音樂理論 | 作品／體系名稱固定 |
| ポピュラー音楽 | 流行音樂 | 保留原作者範圍，不自行收窄為排行榜歌曲 |
| クラシック | 古典音樂 | 與專指時期的古典樂派區分 |
| 古典派 | 古典樂派 | 依上下文區分時期與教材流派 |
| コード | 和弦 | 符號及升降記號不翻改 |
| 禁則 | 禁則 | 與實用建議、一般規則區分 |
| パラレルマイナー／parallel minor | 同主音小調 | 別與日文平行調（關係調）混淆，見 IR-001 |
| ダイアトニック・トゥ・ザ・キー | 調內／相對目前調的調內音 | 「無臨時記號」依原作者定義翻譯，不延伸成所有記譜情況的定律 |
| テンション | 延伸音 | 與一般心理「緊張感」區分 |
| 理論／仮説／通説 | 理論／假說／通說 | 保留作者確定程度與限制條件 |

審校時逐段確認主張、條件、否定、例子、反問及註腳是否齊全；不能把長段落縮成摘要。釋義不得增加「唯一」「一定」等原文沒有的限制；原文的肯定語氣，也不任意弱化成「可能」。口語、吐槽與作者立場應保留到什麼程度，由試審確立一致尺度。

歷史引文的翻譯忠實度與引文內主張的史實真偽分開記錄。需要史實查證時另列來源與查證結果，不能用修改譯文偷偷更正原作者。原圖不重製，圖下譯註須與圖內說明逐一對照；看不清的細字明確保留限制。

人工完成條件：實際審校者已讀完日文、譯文、註腳及圖片譯註；逐項決定疑義；記錄姓名、日期與版本。AI 建議、程式覆蓋檢查及勾選預設值均不得代替人工確認。
''',encoding='utf-8')
 total=sum(x['source_blocks'] for x in result['units'])
 lines=['# 序論人工審校入口','','準備日期：2026-12-06（台灣時間）。','',f'已備妥第 0～6 單元，共 {total} 個逐段對照區塊與 38 則圖片譯註。資料由現行檔案與已核對的對照紀錄產生，保留全文，並非摘要。','', '**目前：資料準備 7/7；獨立人工審校 0/7。** 本輪只做檔案版本核驗及疑義清單所列的定點 AI 複核，沒有另宣稱重新全文 AI 審校，也未變更已發布教材。','', '建議先審第 0、1 篇（共 112 區塊），用疑義清單決定術語與語氣尺度，再繼續第 2～6 篇。第 2 篇有 300 區塊與歷史引文，可分次審閱。','','| 單元 | 對照稿 | 區塊 | 圖片譯註 | 人工狀態 |','| --- | --- | ---: | ---: | --- |']
 for u in result['units']: lines.append(f'| {u["unit"]} | [{u["title"]}]({u["unit"]:02d}-逐段審校.md) | {u["source_blocks"]} | {u["image_annotations"]} | 待辦 |')
 lines += ['', '[七項疑義與候選修文](01-疑義清單.md) · [術語與審校標準](02-術語與審校標準.md) · [版本與進度資料](review-manifest.json)','','每段勾選框與意見欄供人審填寫。標題、圖片、音訊、引文及註腳也列入對照，不是每個區塊都代表一個文字段落。原有保護代碼已還原成圖片或連結；腳註加上審校副本專用前綴，以免兩種語言互相覆蓋。','','若教材原檔在審校期間變動，請依 review-manifest.json 的 SHA-256 重新確認版本；不要把舊版簽核套用到新版。生成腳本遇到既有審校入口會停止，避免覆蓋人審意見。','','下一步：實際審校者從第 0 篇開始閱讀、填寫判定。未收到人工結果前，人工進度維持 0/7。']
 (OUT/'00-審校入口.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 result['source_file_hashes']=source_hashes
 result['total_blocks']=total
 result['image_annotations']=38
 (OUT/'review-manifest.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'prepared_units':7,'blocks':total,'image_annotations':38,'issues':len(ISSUES),'human_reviewed':0},ensure_ascii=False))
if __name__=='__main__': main()
