"""Publish manually read image translations; preserve source assets and prose.

One-time reviewed batch. Fails on changed review hashes or a repeated application.
"""
from pathlib import Path
import json, re, hashlib, sys
from datetime import datetime, timezone
sys.path.insert(0, str(Path(__file__).resolve().parent))
from localization_review import blocks, sha

ROOT = Path(__file__).resolve().parents[1]
NOTES = {}
def note(unit, token, title, text):
    NOTES[(unit, f'SQPROTECTED{token:03d}TOKEN')] = '\n'.join(
        ['> [!note] 圖內文字譯註｜' + title] + ['> ' + line if line else '>' for line in text.strip().splitlines()])

note(0,2,'行動裝置的術語說明卡片', '''畫面上方的文章：圖示和弦由 Sol♯、Si、Re、Fa 疊成，七音恰好是「調內音」。不過，有些和弦的七音會帶降記號這種臨時記號，這種色彩也可能不適合當下的情境。
卡片標題：「相對於調的調內音」（Diatonic to the Key）。意思是某個音或音階，相對於目前的調「不帶臨時記號」。
例句：「在 III7 中，♭13 延伸音是調內音。」「使用平行小調和弦時，七音及延伸音也可以選擇原調的調內音。」
反義詞：相對於調的調外音。出現章節：和弦篇第 II 章。參照項目：〈大和弦的五度變位〉、〈延伸和弦②〉。''')
three = '由下往上：①名稱（名前）→②效果（効果）→③風格／樣式（様式）。'
note(1,2,'音樂理論的三個層次',three)
note(1,5,'記譜法','記譜法：樂譜的讀寫。')
note(1,6,'聲學','聲學（音響学）：聲音的物理學與生理學。')
note(1,9,'理解理論的三個問題','由左至右：「在什麼時代？」「由哪裡的哪些人？」「為了什麼樣的音樂？」')
note(1,10,'時光機','「GO GET IN THE TIME MACHINE!」：快坐上時光機吧！')
note(1,7,'和弦創作的基本方法（完整圖文）', '''以下依圖中的 ①～⑥ 翻譯；Do、Re、Mi、Fa、Sol、La、Si 對應圖中的 ド、レ、ミ、ファ、ソ、ラ、シ。
①音階：剛開始寫歌，把使用的音限縮在 Do、Re、Mi、Fa、Sol、La、Si 這七個音會比較容易！旁白：「光靠這七個音，就能寫出夠好聽的歌喔。」寫完後若不適合演唱音域，使用音樂軟體輸入時，可以把全部音一起升降，調整整首歌的音高。
②和弦的組成：像 Do–Mi–Sol 這樣，每隔一個音取一個音，疊成三層或四層的「丸子串」，就能做出和弦！圖示依序是 Do、Re、Mi、Fa、Sol、La 和弦。三層聽起來清爽俐落，四層比較成熟；只有 Si 和弦比較難用，所以先從基本項目中省略。旁白：「再加更多音也很有趣，但也可能變得混濁而奇怪喔。」
③和弦的個性：這六個和弦在歌曲裡接續時，會呈現各自的氣氛與發展感。
| 個性 | 穩重踏實 | 輕飄浮動 | 強烈鮮明 |
| --- | --- | --- | --- |
| 明亮型 | Do 和弦 | Fa 和弦 | Sol 和弦 |
| 陰暗型 | La 和弦 | Re 和弦 | Mi 和弦 |
旁白：「只要讓四個和弦循環，也能成為一首歌喔。」明亮型與陰暗型的比例，可以營造歌曲的氣氛；搭配穩重、輕飄、強烈三種個性，可以安排情緒逐漸升高的流向。
④和弦的排列方式：可以把丸子串中的音移到上方的音域，讓和弦排列得更開闊。鍵盤圖標示「這裡是一個音域區段」「高一個區段的音域」及「底部」；示例把 Mi、Si 移高，底部保留 Do、Sol。不過，把底部的音移高，聲響印象可能變得像另一個和弦，要留意。貝斯手基本上以底部的音為中心演奏；旁白：「基本上，貝斯負責傳達正在演奏哪個和弦。」
以下為應用篇。
⑤改變個性：把丸子串正中央的音移到緊鄰的琴鍵，明亮型和陰暗型就會翻轉，能拓展歌曲的表情。中央音的位置決定和弦的個性：Mi 和弦把 Sol 升成 Sol♯，就會明亮化；Fa 和弦把 La 降成 La♭，就會陰暗化。陰暗型往右移會明亮化，明亮型往左移會陰暗化。
⑥改造丸子串：加音或減音，就能產生新聲響；可以想像成混入其他和弦的性質。旁白：「組合無限多！」但若加的是緊鄰原本和弦音的音，會產生強烈混濁感，必須確認是否帶來好的效果。最下方的鍵盤圖區分「隔兩個琴鍵的相鄰音」與「真正緊鄰的音」。''')
note(1,8,'和弦理論入門（完整圖文）', '''①音階：作曲時使用 C 大調音階最容易。圖示音名為 C、D、E、F、G、A、B。旁白：「光靠這七個音，就能寫出夠好聽的歌喔。」寫完後若不適合演唱音域，使用音樂軟體輸入時，可以把全部音一起升降來移調。
②和弦音的堆疊：和弦以 C–E–G 這類三度堆疊為基礎，基本形式是三和弦或四和弦。圖示依序為 I、IIm、IIIm、IV、V、VIm。初學時，宜先理解基本聲響，不任意加音。通常三和弦較協和，四和弦則會包含不協和音程；vii° 是減三和弦，用法較受限制，此處省略。
③和弦性質與功能：六個和弦分為兩種性質；在調內的作用又分成三種功能。
| 和弦性質（Quality） | 主功能（Tonic） | 下屬功能（Subdominant） | 屬功能（Dominant） |
| --- | --- | --- | --- |
| 大和弦（Major） | I | IV | V |
| 小和弦（Minor） | VIm | IIm | IIIm |
功能的分類標準因流派而異，源自各理論體系的差別；爵士體系常將 IIIm 視為主功能。和弦的接法可能改變對大、小調的感受，也可能形成不同終止式。大、小和弦的比例影響歌曲的大、小調感；透過主、屬、下屬功能的終止式，建立緊張及其解決。
④和弦配置：把音以八度為單位往上移，可把密集配置改為開放配置。圖示保留低音 C、G，把 E、B 移高。由低音聲部呈現根音，在聲響上最穩定；若把根音移高，使其他音成為最低音，就形成「轉位」，聲響的穩定感也會改變。
以下為應用篇。
⑤改變和弦性質：把三音升降半音，可以改變大、小和弦性質，拓展歌曲的表情。三音是決定和弦性質的要素之一。Em→E：G 升為 G♯；F→Fm：A 降為 A♭。大和弦的三音降半音會成為小和弦，小和弦的三音升半音會成為大和弦。
⑥延伸音與附加音：加上延伸音，可以產生新聲響；可以想像成混入其他和弦的性質。圖中和弦代號及譜例保留原樣。組合雖多，仍是有限的。與和弦音相距上方小九度的延伸音，混濁感強，會被分類為避免音（avoid note）。''')
note(2,0,'把理論當成壓力的對話', '''講台上的人：「所謂音樂理論，是人類覺得好聽的聲音法則，是天才們感性的結晶。憑你的感性，贏得過他們嗎？」
左下角的人：「雖、雖然很不甘心，卻反駁不了……」
講台標語：「THEORY WE CAN BELIEVE IN」＝「我們可以相信的理論」；「MUSIC THEORY RULES THE WORLD」＝「音樂理論支配世界」。''')
note(2,16,'音樂風格的變化','由左至右：「旋律之間的交錯呼應」→「主旋律與伴奏」。')
note(2,55,'適材適所','「適材適所」：依用途選擇適合的工具，讓各種工具各得其所。')
note(2,56,'理論史回顧中的對話', '''以下由左至右，保留原圖的戲劇化口吻；不是人物的歷史原話引述。
約 1300 年：維特里「新理論！」；旁邊的反對者「別鬧了啦！」。
約 1500 年：札爾利諾「新理論！」；文琴佐「拿出實際成果吧！」。
約 1600 年：蒙台威爾第「打破規則！」；阿圖西「討厭的傢伙！」。
約 1700 年：拉摩「新理論！」；莫札特「借我點錢」；盧梭「什麼？你這傢伙！」。
接近 1800 年：佛格勒「幫你整理好了」；C. P. E. 巴赫「幫你整理好了」。
約 1800～1900 年：李斯特、荀貝格、德布西各喊「打破規則！」；黎曼「幫你整理好了」。
約 1900 年以後：羅素「我的理論！」（My 理論！）。''')
note(2,67,'即興演奏時的困惑','左邊：「咦？」「剛才是什麼？」右邊：「嗯？」「奇怪？」')
note(2,79,'兩個流派的理念', '''左側「古典派理論」：精密的作曲、讀五線譜、四重奏的聲部分配、完整的和諧。
右側「現代爵士理論」：即興演奏、讀和弦代號、重新編排標準曲、擺脫和諧。''')
note(2,80,'理論發展的地理中心','歐洲區域：「古典派理論的中心地帶（18 世紀）」。北美區域：「爵士理論的中心地帶（20 世紀中葉）」。')
note(3,0,'最精簡的音樂理論史', '''沿圖中的時間軸依序閱讀：
- 約 900 年：「開始出現和聲。」接著：「把和聲整理成理論。」
- 約 1600 年：「和弦理論逐步發展。」
- 約 1800 年：「古典派理論普及。」
- 約 1900 年：「創作現代音樂的理論。」
- 約 1960 年：「爵士理論普及，流行音樂興起。」''')
note(3,1,'兩個理論支柱', '''「古典派理論」：追求清澈、精密作曲、安穩的發展。
「現代爵士理論」：追求混濁、變化洶湧的發展、即興演奏。圖中的縮寫字樣「古」「モ」分別指兩者。''')
note(3,2,'兩個流派與現況','「古典派」「爵士」：兩個相互重疊的領域；上方另畫一個「最近的實際狀況」領域，同時與兩者重疊。')
note(3,3,'哪一本才是標準', '''左邊：「這本是音樂大學出身的人寫的，當然是對的啊。」右邊：「這本也是音樂大學出身的人寫的，而且還是美國的。好，反駁成功。」
圖中虛構書名：左為《標準音樂理論》，右為《大標準和弦理論》。''')
note(3,5,'不同理論對和弦進行的評價', '''圖示和弦進行：A♭ → Cm → E♭ → B♭ → Fm → A♭。下表依每一步接續的位置，翻譯原圖的評價；這是原圖對兩個流派的呈現。
| 接續 | 爵士理論的看法 | 古典派理論的看法 |
| --- | --- | --- |
| A♭ → Cm | 弱 | 不可 |
| Cm → E♭ | 弱 | 不可 |
| E♭ → B♭ | 不算強，但可用 | 典範 |
| B♭ → Fm | 逆行 | 不可 |
| Fm → A♭ | 弱 | 不可 |''')
note(4,0,'音樂理論的三個層次',three)
note(4,4,'第一次看見不了解的內容','左邊：「雖然不太懂，但總覺得很厲害。」螢幕上的英文「Beef or chicken. That is the question.」意為：「牛肉還是雞肉？這就是問題。」')
note(4,7,'三角形面積公式','「三角形の面積公式」＝「三角形面積公式」：S = ½ab sinθ。a、b 是兩邊長，θ 為其夾角，S 為面積。')
note(4,8,'被規則束縛的創作者', '''上方：「我……不是天才？」
環繞人物的詞語：「正確的音樂」「基本模式」「普遍法則」「偉人們的感性」。''')
note(5,0,'把既有理論重新包裝','左邊：「這樣應該就行了吧？」右邊：「嗯，行得通、行得通。」書堆上的 CLA 指古典理論，JAZZ 指爵士理論，重新貼上的 POPS 則指流行音樂。')
note(5,1,'理論成為創作者的夥伴', '''右邊：「你們的音樂並不是『脫離模式的音樂』，反而是『最新型的音樂』。請讓我把它納入理論的一部分，還請多多指教。」
左邊：「嗯，要是這麼說，感覺倒也不壞。」''')
note(5,2,'容納不同流派的觀點','古典流派：「是 A。」爵士流派：「是 B。」自由派：「……存在這樣的差異，而這是來自接下來要說明的理念差異……」')
note(5,3,'自由派涵蓋的範圍', '''圖中由近代往歷史回溯的學習路徑：
- 第 I～V 章「流行音樂理論」：「首先，當然要從容易親近的流行音樂理論開始。」
- 第 VI 章「爵士的世界」：「只學流行音樂理論還不滿足的人，就來學爵士吧。」
- 第 VII 章「古典的世界」：「了解正統古典音樂的理念，打造更進階的聲響。」
時間標示為 2020、1950、1900、1800；領域標籤為「流行音樂」「現代爵士」「古典派」。''')
note(5,4,'適材適所','「適材適所」：依用途選擇適合的工具，讓各種工具各得其所。')
note(5,6,'和聲法書籍封面', '''封面書名可譯為《明解和聲法〔上卷〕——為了音樂與音樂人》；「作曲講座系列 XI」。英文 HARMONY 意為「和聲」。書名翻譯供理解，查找書籍仍請用原名《明解 和声法［上巻］音楽を志す人々のために》。
封面日本姓名保留原圖，出版社為音楽之友社。原圖中的部分人名及小字職銜不夠清晰，此處不猜補。''')
note(5,7,'爵士理論書籍封面','「ザ・ジャズ・セオリー／THE JAZZ THEORY BOOK」：可譯為《爵士理論》。作者 Mark Levine；出版社 ATN。此為書名理解譯註，查找時可使用封面原名。')
note(6,0,'創作','「制作」＝「創作」：實際創作新的歌曲。')
note(6,1,'學習','「学習」＝「學習」：學習音樂理論。')
note(6,2,'研究','「研究」＝「研究」：用理論分析喜歡的歌曲。')
note(6,3,'掌握理論的循環', '''中心：「掌握理論的循環」。三個環節相互連結：
- 學習：學習音樂理論；理論的輸入、音樂的輸入。
- 研究：用理論分析喜歡的歌曲；理論的輸出、音樂的輸入。
- 創作：實際創作新的歌曲；理論的輸出、音樂的輸出。''')
note(6,5,'有先後依賴的學習順序', '''「旋律篇第 I 章：旋律的基本結構」與「和弦篇第 I 章：和弦的基礎知識」的箭頭，都指向「旋律篇第 II 章：旋律與和弦的關聯性」。也就是先具備前兩項基礎，再進入後者。''')
note(6,6,'各種目標的學習範圍', '''上方羅馬數字 I～VIII 為章別；以下依圖面由上到下翻譯。箭頭終點是圖示的學習範圍參考。
| 音樂類型／目標 | 圖示章別 |
| --- | --- |
| 電子音樂各類型、簡單的搖滾、西洋風格流行音樂、嘻哈 | I |
| 搖滾、簡單的流行音樂 | II |
| 風格較時髦的搖滾 | III |
| J-Pop、吉他自彈自唱、鋼琴自彈自唱 | IV |
| 遊戲音樂、電影配樂、各種技巧性較高的音樂 | V |
| 爵士 | VI |
| 古典時期古典音樂 | IV，另以點線延伸至 VII |
| 近代古典音樂、合唱曲 | V，另以點線延伸至 VII |
| 理解多個流派 | VII |
| 音樂理論愛好者 | VIII |''')
note(6,7,'章末關卡頁面', '''標題：「關卡：和弦篇第 II 章」（Gateway）。
「這裡可以測試自己是否掌握和弦篇第 II 章以前的內容。」
「測驗內容：所有題目都出自和弦篇第 II 章以前的內容，共 15 題；各題分數依難度而異，較難的題目配分較高。」''')

def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=json.loads((ROOT/'_reports/intro-manifest.json').read_text(encoding='utf-8'))
    now=datetime.now(timezone.utc).isoformat()
    writes={}; results=[]
    for item in manifest:
        n=item['unit']; decision=next(d for d in decisions if d['section']=='intro' and d['unit']==n)
        for p,h in decision['reviewed_file_hashes'].items():
            assert sha((ROOT/p).read_text(encoding='utf-8'))==h, f'Changed reviewed file: {p}'
        draft_path=f'_sources/intro/{n:02d}-zh-draft.md'; pub_path=item['zh']
        olddraft=(ROOT/draft_path).read_text(encoding='utf-8'); oldpub=(ROOT/pub_path).read_text(encoding='utf-8')
        draft,pub=olddraft,oldpub
        source=blocks('intro',n,'ja'); oldtarget=blocks('intro',n,'zh')
        sizes=decision.get('target_blocks_per_source',[1]*len(source)).copy()
        protected=json.loads((ROOT/f'_sources/intro/{n:02d}-protected.json').read_text(encoding='utf-8'))
        annotations=[]
        for (unit,token),annotation in NOTES.items():
            if unit!=n:continue
            original=protected[token]
            asset=re.search(r'(_assets/intro/[^)"\s]+)',original).group(1)
            # Insert after the entire image line, including any pre-existing caption.
            marker=token if token in olddraft else asset
            line=next(line for line in draft.splitlines() if marker in line)
            publine=next(line for line in pub.splitlines() if asset in line)
            assert draft.count(line)==1 and pub.count(publine)==1
            assert annotation not in draft and annotation not in pub
            draft=draft.replace(line,line+'\n\n'+annotation,1)
            pub=pub.replace(publine,publine+'\n\n'+annotation,1)
            target_index=next(i for i,b in enumerate(oldtarget) if marker in b)
            cursor=0
            for si,size in enumerate(decision.get('target_blocks_per_source',[1]*len(source))):
                if cursor<=target_index<cursor+size:
                    sizes[si]+=1;break
                cursor+=size
            annotations.append({'token':token,'asset':asset,'asset_sha256':hashlib.sha256((ROOT/asset).read_bytes()).hexdigest(),
                'annotation':annotation,'source_block':si,'review':'assistant_visually_checked_against_original',
                'independent_human_reviewed':False})
        # Removal must recover exact prior prose; image and all other lines stay unchanged.
        clean_draft,clean_pub=draft,pub
        for a in annotations:
            clean_draft=clean_draft.replace('\n\n'+a['annotation'],'',1)
            clean_pub=clean_pub.replace('\n\n'+a['annotation'],'',1)
        assert clean_draft==olddraft and clean_pub==oldpub
        target=re.split(r'\n[ \t]*\n(?![ \t])',re.sub(r'^# [^\n]+\n+','',draft,count=1).strip())
        assert sum(sizes)==len(target),(n,sum(sizes),len(target))
        decision['target_blocks_per_source']=sizes
        for p,t in [(draft_path,draft),(pub_path,pub)]:
            writes[p]=t;decision['reviewed_file_hashes'][p]=sha(t)
        decision.setdefault('review_notes',[])
        # Existing review_notes can be a prose string or a list.
        message=f'2026-11-29：目視核對原圖，新增 {len(annotations)} 則圖下台灣華語譯註；既有正文與原圖不變。本輪僅核定增補內容，非重新審校其他段落。'
        if isinstance(decision['review_notes'],str):decision['review_notes']+='\n'+message
        else:decision['review_notes'].append(message)
        rec_path=f'_reports/localization-review/intro-{n:02d}.json'
        rec=json.loads((ROOT/rec_path).read_text(encoding='utf-8'))
        rec.update({k:v for k,v in decision.items() if k in ['target_blocks_per_source','reviewed_file_hashes','review_notes']})
        mapping=[];cursor=0
        for i,size in enumerate(sizes):
            translation='\n\n'.join(target[cursor:cursor+size])
            mapping.append({'source_block':i,'target_blocks':list(range(cursor,cursor+size)),
                'source':source[i],'translation':translation,'source_sha256':sha(source[i]),'translation_sha256':sha(translation)})
            cursor+=size
        rec['alignment']=mapping;rec['image_annotation_reviewed_utc']=now
        for key,t in [('draft',draft),('published',pub)]:rec['files'][key]['sha256']=sha(t)
        writes[rec_path]=json.dumps(rec,ensure_ascii=False,indent=2)+'\n'
        results.append({'unit':n,'published':pub_path,'draft':draft_path,'annotations':annotations,
            'previous_draft_sha256':sha(olddraft),'previous_published_sha256':sha(oldpub)})
    writes['_translations/localization-review-decisions.json']=json.dumps(decisions,ensure_ascii=False,indent=2)+'\n'
    inventory=[]
    annotated={a['asset'] for result in results for a in result['annotations']}
    for p in sorted((ROOT/'_assets/intro').rglob('*')):
        if p.is_file() and p.parent.name=='images':
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'intro','units':list(range(7)),'updated_utc':now,'status':'completed_with_one_legibility_limit',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','第5篇和聲法封面的小字職銜不清晰，未猜補；書名、副標、系列與可辨姓名已處理。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/intro.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
