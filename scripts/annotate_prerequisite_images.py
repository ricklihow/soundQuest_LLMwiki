"""One-time, visually reviewed prerequisite image annotation batch."""
from pathlib import Path
import json, re, hashlib, sys
from datetime import datetime, timezone
sys.path.insert(0, str(Path(__file__).resolve().parent))
from localization_review import blocks, sha
from annotate_intro_images import NOTES as INTRO_NOTES

ROOT=Path(__file__).resolve().parents[1]
NOTES={}
def note(unit, token, title, text):
    NOTES[(unit,f'SQPROTECTED{token:03d}TOKEN')]='\n'.join(
        ['> [!note] 圖內文字譯註｜'+title]+['> '+line if line else '>' for line in text.strip().splitlines()])

solfa='由左至右，圖中的「ド、レ、ミ、ファ、ソ、ラ、シ、ド」對應 Do、Re、Mi、Fa、Sol、La、Si、Do。'
note(1,0,'高音譜表的唱名',solfa)
note(1,1,'低音譜表的唱名',solfa)
note(1,2,'兩種譜表的中央 C','「同じ高さ」＝「相同音高」。上下譜表中標出的兩個音，都是同一個中央 C。')
note(1,3,'樂句出處','Coldplay〈In My Place〉（2002）；「作曲」：Guy Berryman、Jonny Buckland、Will Champion、Chris Martin。')
note(1,4,'八度','「這兩個音之間的距離，稱為『八度』。」')
note(1,5,'和音與單音','左側「和音」＝「和弦／和音」；右側「単音」＝「單音」。')
note(1,9,'編曲的四個層次','由下往上：「ドラム」＝鼓組；「低音部」＝低音聲部；「ウワモノ」＝低音與鼓組以外的伴奏聲部；「メロディ」＝主旋律。')
# The same source image was already read in full in the introduction batch.
NOTES[(1,'SQPROTECTED010TOKEN')]=INTRO_NOTES[(1,'SQPROTECTED007TOKEN')]
note(2,0,'日文唱名與音名的對照', '''由左至右：
| 日文唱名 | 台灣常用寫法 | 英文字母音名 | 日本式音名（保留原字） |
| --- | --- | --- | --- |
| ラ | La | A | イ |
| シ | Si | B | ロ |
| ド | Do | C | ハ |
| レ | Re | D | ニ |
| ミ | Mi | E | ホ |
| ファ | Fa | F | ヘ |
| ソ | Sol | G | ト |
| ラ | La | A | イ |''')
note(2,2,'同音異名','「ソ♯ もしくは ラ♭」＝「Sol♯，或 La♭」。兩種名稱指向圖中同一個黑鍵。')
note(3,4,'音階的循環','「これで１ループ」＝「這樣就是一個循環」。括號標示由一個 Do 到下一個 Do 之前的七個音。')
note(3,17,'五線譜上的唱名',solfa)
note(4,5,'有中心的旋律','綠色標籤：「以 La 為中心寫成。」')
note(4,8,'沒有明確中心的旋律','紫色標籤：「看不出中心音。」')
note(4,9,'襯托中心音的配角','「好啦好啦，我們只是附帶的，是用來襯托中心音的配角 B。」')
note(4,11,'以 Mi 為中心的旋律','橘色標籤：「以 Mi 為中心寫成。」')
note(4,16,'〈可愛くてごめん〉旋律分析', '''兩條粗橫線的「中心音」都表示中心音所在的音高，兩者相隔八度；①～④是圖中標出的旋律落點。
圖下日文歌詞的意思依演唱順序為：「啾！太可愛了真抱歉。出生在這世上真抱歉。啾！太有心機了真抱歉。讓你忍不住在意了吧。」假名依音節分散在旋律上，原圖的音節位置保留。
出處：HoneyWorks〈可愛くてごめん〉（2022，可譯為〈太可愛了真抱歉〉）；作詞、作曲：shito。''')
shinjidai='''兩條粗橫線的「中心音」均為中心音所在的音高，兩者相隔八度。圖下「カエテシマエバ」（変えてしまえば）可譯為「只要徹底改變……」，圖中重複兩次；原圖的音節與旋律位置保留。
出處：Ado〈新時代〉（2022）；作詞、作曲：中田ヤスタカ。'''
for token,title in [(17,'〈新時代〉的旋律'),(18,'〈新時代〉第一段副歌'),(19,'〈新時代〉第二段副歌')]:note(4,token,title,shinjidai)
note(4,20,'旋律結尾的位置', '''依原圖的分類與百分比：
- 78%：「落在中心音」。
- 6%：「停在較高的位置，營造情緒高昂的感覺」。
- 16%：「其他，例如停在中心音稍上或稍下的位置，留下餘韻」。''')
major='「全」＝全音；「半」＝半音。由左至右：全音、全音、半音、全音、全音、全音、半音。'
note(5,10,'大調音階的全半音排列',major)
note(5,11,'小調音階的全半音排列','「ラ」＝La；「全」＝全音；「半」＝半音。從 La 往上依序為：全音、半音、全音、全音、半音、全音、全音。')
note(6,0,'大調音階的全半音排列',major)
note(6,4,'固定升高的音','「常に♯」＝「每次都要升半音」。')
note(6,8,'改變中心音','「元々の中心」＝「原本的中心音」；「新しい中心」＝「新的中心音」。本圖由原本的 D 改以 B 為中心。')
note(6,9,'七個大調音階','「major scale」＝「大調音階」。由上至下依序為 C、D、E、F、G、A、B 大調音階。')
note(6,10,'以降記號表示的大調音階','「major scale」＝「大調音階」。由上至下依序為 D♭、E♭、G♭、A♭、B♭ 大調音階。')
note(6,11,'C 大調音階的名稱','「C major scale」＝「C 大調音階」。C 表示「中心音是 Do」；major scale 表示「音程排列為全、全、半、全、全、全、半」。')
note(7,5,'卡拉 OK 的升調','左側：「C 大調」。箭頭：「調高 2 個半音」。右側：「D 大調」。')
note(7,14,'臨時記號的有效範圍', '''橘色箭頭的「効果切れ」＝「效力到此結束」。
上方藍字：「因為高一個八度，所以不受影響。」右側藍字：「因為跨過了小節，所以不受影響。」''')
note(7,16,'提醒用的還原記號','兩處「念のため」都表示「為了提醒／以防看錯」；箭頭指向提醒用的還原記號。')
note(7,20,'譜例中的演奏提示','「simile」＝「同樣地演奏／沿用前面的方式」。')
note(7,21,'相同調號的兩個調','上方「Key: Eメジャー」＝「E 大調」；下方「Key: C♯マイナー」＝「C♯ 小調」。')
note(8,2,'思考時間','「考えてね／THINKING TIME」＝「想一想／思考時間」。')
note(8,3,'相距多少','「どれくらい……？」＝「相距多少呢……？」')
note(8,6,'把起點也算進去的例子','日曆由左至右是 8 月 1 日、8 月 2 日、8 月 3 日；下方「3日間」＝「三天」。')
note(8,11,'上方三度的音','鍵盤上的「ド」＝Do、「ミ」＝Mi。Mi 說：「在與 Do 相隔三度的音之中，我位於 Do 的上方，所以我是『Do 上方三度』的音。」')
note(9,7,'五度圈周圍的大調標籤','「major」表示「大調」。從頂端順時針依序為 C、G、D、A、E、B、F♯、D♭、A♭、E♭、B♭、F 大調。')
note(10,1,'波形圖的座標與週期','縱軸「圧」＝壓力；橫軸「時間（秒）」＝時間（秒）。「1周期」＝一個週期。')
note(10,5,'Spotify 等化器畫面','「イコライザ」＝等化器；「プリセット」＝預設；「ボーカルブースター」＝人聲增強；「リセット」＝重設。')
impressions='''由左至右：
| 波形 | 圖中文字描述的聽感 |
| --- | --- |
| Sine／正弦波 | 安靜、清澈透明 |
| Triangle／三角波 | 稍微有些悶 |
| Square／矩形波 | 明亮，也帶有穿透感 |
| Sawtooth／鋸齒波 | 閃亮而豐富飽滿 |
| White Noise／白噪音 | 隨機；沙沙作響，感覺吵雜 |
原圖附註：「以上是個人的感想。」'''
note(10,10,'基本波形的聽感',impressions)
note(10,12,'聲音的三個要素','橫軸是「時間（秒）」。依原圖的簡化對應：「振幅＝音量」「頻率（周波数）＝音高（ピッチ）」「波形＝音色」。')
note(10,14,'調音器判讀的頻率','黃色箭頭：「調音器所偵測的頻率」。座標：Frequency（Hz）＝頻率（赫茲）；Volume（dB）＝音量（分貝）。')
note(10,16,'低音聲音中的泛音','圖上標示 55、110、165、220、275 Hz。橫軸 Frequency（Hz）＝頻率（赫茲）；縱軸 Volume（dB）＝音量（分貝）。')
note(10,17,'濾除基音以上的成分','綠字：「保留基音」。黃字：「把上方泛音全部切除」。')
note(10,20,'基本波形的頻率成分',impressions+'''
頻譜圖中「基音」為基頻成分，「倍音」指諧波成分；整數 1、2、3……表示基頻的倍數，省略號表示還有更高頻的成分。各波形下方的說明如下：
| 波形 | 原圖的成分說明 |
| --- | --- |
| 正弦波 | 完全沒有上方泛音，只有基音 |
| 三角波 | 只有奇數次諧波；第 n 次成分的振幅為基音的 1/n² |
| 矩形波 | 只有奇數次諧波；第 n 次成分的振幅為基音的 1/n |
| 鋸齒波 | 包含所有整數次諧波；第 n 次成分的振幅為基音的 1/n |
| 白噪音 | 包含所有頻率範圍；隨機起伏 |''')
note(10,28,'泛音理論的發表場景','螢幕：「現在揭曉泛音的真相！！」「和音之謎全部解開了。」講台的英文標語：「我們可以相信的理論」（THEORY WE CAN BELIEVE IN）、「泛音支配世界」（HARMONICS RULE THE WORLD）。')
axes='縱軸 Volume＝音量；橫軸 Time＝時間。'
note(11,1,'小鼓的包絡線','「Envelopes」＝「包絡線」，指圖中沿著各次聲音外緣描出的黃色曲線。')
note(11,5,'起音時間',axes+'Start!＝開始。Attack＝起音時間，箭頭標示從開始到音量達到峰值的時間。')
note(11,10,'釋放時間',axes+'Start!＝開始。Release＝釋放時間；箭頭由釋放階段的起點延伸到音量消退。')
for token,title in [(13,'持續音量'),(15,'銅管音色的持續音量')]:note(11,token,title,axes+'Start!＝開始；End.＝結束。Sustain＝持續音量，垂直箭頭表示維持的音量高低。')
for token,title in [(20,'較短的衰減時間'),(22,'較長的衰減時間')]:note(11,token,title,axes+'Start!＝開始；End.＝結束。Decay＝衰減時間，箭頭標示從音量峰值降到持續音量所需的時間。')
note(11,24,'鋼琴的持續階段疑問',axes+'Start!＝開始；End.＝結束。「Sustain…?」＝「這算是持續階段……嗎？」箭頭指向音量仍逐漸下降的中段。')
note(11,26,'ADSR 四個參數',axes+'''
- Attack：起音時間。
- Decay：衰減時間。
- Sustain：持續音量；綠色箭頭畫在縱向，表示音量高低。
- Release：釋放時間。''')
note(11,27,'區分持續音量與持續時間',axes+'''
Attack＝起音時間；Decay＝衰減時間；Release＝釋放時間。
Sustain Level＝持續音量，是圖中綠色的垂直箭頭；Sustain Time＝持續時間，是圖中綠色的水平箭頭。''')
for token,title in [(28,'正弦波的聲譜圖'),(30,'鋸齒波的聲譜圖'),(32,'鋼琴的聲譜圖'),(34,'合成器音色的聲譜圖')]:note(11,token,title,'Frequency（Hz）＝頻率（赫茲）；Time＝時間；Spectrogram＝聲譜圖；Select a source＝選擇音源。')
note(11,36,'把音樂看成三層積木的圖','外框「音楽」＝音樂；三層由上到下為「旋律」「和聲」「節奏」。人物說：「與其說是這樣……」，意思會接續到下一張圖。')
note(11,37,'從不同角度理解音樂','中央「音楽」＝音樂；周圍標籤為「旋律」「和聲」「節奏」。人物說：「應該是這樣。」箭頭表示從音樂的不同側面擷取這些面向。')

def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=json.loads((ROOT/'_reports/prerequisite-manifest.json').read_text(encoding='utf-8'))
    now=datetime.now(timezone.utc).isoformat()
    writes={}; results=[]
    for item in manifest:
        n=item['unit']; decision=next(d for d in decisions if d['section']=='prerequisite' and d['unit']==n)
        for p,h in decision['reviewed_file_hashes'].items():
            assert sha((ROOT/p).read_text(encoding='utf-8'))==h, f'Changed reviewed file: {p}'
        draft_path=f'_sources/prerequisite/{n:02d}-zh-draft.md'; pub_path=item['zh']
        olddraft=(ROOT/draft_path).read_text(encoding='utf-8'); oldpub=(ROOT/pub_path).read_text(encoding='utf-8')
        draft,pub=olddraft,oldpub
        source=blocks('prerequisite',n,'ja'); oldtarget=blocks('prerequisite',n,'zh')
        sizes=decision.get('target_blocks_per_source',[1]*len(source)).copy()
        protected=json.loads((ROOT/f'_sources/prerequisite/{n:02d}-protected.json').read_text(encoding='utf-8'))
        annotations=[]
        for (unit,token),annotation in NOTES.items():
            if unit!=n:continue
            original=protected[token]
            asset=re.search(r'(_assets/prerequisite/[^)"\s]+)',original).group(1)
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
        rec_path=f'_reports/localization-review/prerequisite-{n:02d}.json'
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
    for p in sorted((ROOT/'_assets/prerequisite').rglob('*')):
        if p.is_file() and p.parent.name=='images':
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'prerequisite','units':list(range(1,12)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/prerequisite.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
