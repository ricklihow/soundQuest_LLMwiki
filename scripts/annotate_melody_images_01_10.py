"""Manually reviewed image text translations for melody units 1–10."""
from pathlib import Path
from datetime import datetime, timezone
import json,re,hashlib,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from localization_review import blocks,sha
ROOT=Path(__file__).resolve().parents[1]
NOTES={}
def note(unit, asset_suffix, title, text):
    protected=json.loads((ROOT/f'_sources/melody/{unit:02d}-protected.json').read_text(encoding='utf-8'))
    matches=[k for k,v in protected.items() if '/images/' in v and asset_suffix in v]
    assert matches,(unit,asset_suffix)
    for occurrence,token in enumerate(matches,1):
        heading=title+(f'（第 {occurrence} 處）' if len(matches)>1 else '')
        NOTES[(unit,token)]='\n'.join(['> [!note] 圖內文字譯註｜'+heading]+['> '+line if line else '>' for line in text.strip().splitlines()])+f'\n> <!-- sq-image-note: melody-{unit:02d}-{re.search(chr(92)+"d+",token)[0]} -->'

note(1,'1-0_4layers.svg','編曲的四個層次','由下往上：「ドラム」＝鼓組；「低音部」＝低音聲部；「ウワモノ」＝低音與鼓組以外的伴奏聲部；「メロディ」＝主旋律。')
note(1,'m1-melody-and-background.svg','旋律與伴奏','橘色標籤「メロディ」＝旋律，指上方連成線的聲部；綠色標籤「伴奏」＝伴奏，指下方方框中的和弦。')
note(1,'c1-kaeru.svg','〈青蛙之歌〉的歌詞','音符下的「かえるのうたが」意為「青蛙的歌聲……」。原圖假名依歌唱音節配置，位置保留。')
phases='「提示」＝呈示；「展開」＝發展；「解消」＝消解。綠色呈示動機，黃色發展，橘色消解。'
for asset in ['m1-line-manekin.svg','m1-line-koukai.svg','m1-line-carmen.svg','m1-melody-3-phases.svg','m1-line-pirates.svg','m1-line-oshaka.svg']:
    note(2,asset,'呈示、發展與消解',phases)
note(2,'m1-melody-3-phases2.svg','旋律的三個階段',phases+'英文依序為 Expose a Motif（呈示動機）、Make Variations（作出變形）、Liquidation（消解）。')
note(2,'m1-line-manekin-contrast.svg','動機與消解的方向','上方：「動機往下走。」下方：「消解往上走。」')
note(2,'m1-line-manekin-fragment.svg','兩段旋律的歌詞','上方「こいをするのは」＝「談戀愛這件事……」；下方「とびこめよ」＝「跳進去吧！」原圖分音節的假名位置保留。')
note(2,'m1-line-tsuiku.svg','兩個動機的變形','由左至右：A（呈示）→A′（變形）→B（呈示）→B′（變形）→X（消解）。')
note(2,'m1-line-pirates-difference.svg','不同的旋律曲線','「異なるカーブ」＝「不同的曲線」，標在第三個單位下方。')
note(2,'m1-line-manekin-inherit.svg','承接前一段的消解','上方「とびこめよ」＝「跳進去吧！」下方「わかすぎる それだけで」＝「太過年輕，光是這樣……」。綠色段落「呈示（同時也是前一段消解的發展）」；黃色段落「發展」。')
note(2,'m1-line-monster.svg','動機的多次發展','綠色「提示」＝呈示；下方三個黃色段落統稱「展開」＝發展。星號標出與原動機不同的音。')
for asset in ['m1-line-re-expose.svg','m1-line-stay.svg']:
    note(2,asset,'再呈示的結構','「前半」「後半」分別為前半段、後半段。由左至右：A（呈示）→A′（變形）→A（再呈示）→X（消解）。')
note(2,'m1-line-koukai-large.svg','較大層次的呈示與發展','由上至下，第一整列為「呈示」，後三列為「發展」；最下列右半另外標為「消解」。這些是不同層次的分組。')
note(2,'m1-line-tentai-sabi-lyric.svg','歌詞切分與動機','圖中的「触れようと手を伸ばしてみた」意為「想要觸碰，便試著伸出了手」。假名與漢字分散在音符下方，保留其對位。出處：BUMP OF CHICKEN〈プラネタリウム〉（2005，可譯為〈星象儀〉）；作詞：藤原基央。')
note(2,'m1-line-haruyo.svg','主歌整體中的消解',phases+'上方括號：「整段 A 段主歌的消解」。')
note(3,'m1-motion-types.svg','旋律進行方向','由左至右：「上行」＝音高往上；「下行」＝音高往下；「保留」＝維持同一音高。')
note(3,'3-mv1_movetype.svg','五種旋律動作','①保留＝同音反覆；②順次上行＝級進上行；③跳躍上行＝跳進上行；④順次下行＝級進下行；⑤跳躍下行＝跳進下行。大分類為「保留」「上行」「下行」。')
note(3,'M1-leap-3-4-5.svg','上行跳進的力度','由左至右：三度跳進上行、四度跳進上行、五度跳進上行。下方「力量與衝擊感」的三角形，由左側「弱」逐漸擴大至右側「強」。')
note(3,'m1-line-watari.svg','跳進位置的歌詞','圖中「とどく」＝「傳達到／抵達」；「はばたい」是「羽ばたく」（展翅）的詞形片段。歌詞位置配合箭頭所指的旋律動作，保留原音節。')
note(3,'pianoroll_soranin.svg','樂句出處','ASIAN KUNG-FU GENERATION〈ソラニン〉（2010）；作曲：後藤正文。')
note(3,'pianoroll_himawari.svg','樂句出處','Mr.Children〈himawari〉（圖中標示 2016；歌名意為「向日葵」）；作曲：桜井和寿。年份依原圖保留。')
note(3,'pianoroll_inmyplace.svg','樂句出處','Coldplay〈In My Place〉（2002）；作曲：Guy Berryman、Jonny Buckland、Will Champion、Chris Martin。')
solfa='圖中的「ド、レ、ミ、ファ、ソ、ラ、シ」對應 Do、Re、Mi、Fa、Sol、La、Si。'
note(4,'m1-doremi-yabakawa.svg','唱名角色',solfa+'階梯由左至右依此順序排列。')
note(4,'m1-scale-degrees.svg','音級的兩種數字寫法','「ローマ数字」＝羅馬數字：i、ii、iii、iv、v、vi、vii。「アラビア数字」＝阿拉伯數字：1～7，圖中數字上方加尖帽，表示音級。')
note(4,'m1-scale-degrees-in-G.svg','G 大調的音級','Key: G＝G 大調。「ローマ数字」＝羅馬數字 i～vii；「アラビア数字」＝阿拉伯數字 1～7，數字上方加尖帽。')
for asset,key in [('m1-scale-degrees-to-solfa.svg','G'),('m1-scale-degrees-to-solfa-inF.svg','F')]:
    note(4,asset,'音級與相對唱名',f'Key: {key}＝{key} 大調。「音度」＝音級；「相対名」＝相對名稱。由第一至第七音級依序對應 Do、Re、Mi、Fa、Sol、La、Si。'+solfa)
note(4,'m1-scale-degrees-to-solfa-and-notes.svg','G 大調的音名、音級與唱名','「音名」＝絕對音名；「音度」＝音級；「相対名」＝相對名稱。G 大調從第一至第七音級的音名為 G、A、B、C、D、E、F♯，依序唱 Do、Re、Mi、Fa、Sol、La、Si。'+solfa)
note(4,'p-kaimei-in-minor-true.svg','A 小調的唱名','Key: Am＝A 小調。由左至右「ラ、シ、ド、レ、ミ、ファ、ソ」＝La、Si、Do、Re、Mi、Fa、Sol。')
note(4,'p-kaimei-in-Cminor.svg','C 小調的音名與唱名','Key: Cm＝C 小調。「音名」一列由左至右為 C、D、E♭、F、G、A♭、B♭；「階名」＝唱名，對應 La、Si、Do、Re、Mi、Fa、Sol。這裡沿用本篇的小調唱名方式。')
note(4,'1-japanesenames.svg','大調的音級名稱','由低至高：「主音」「上主音」「中音」「下屬音」「屬音」「下中音」「導音」「主音」。')
note(4,'p-note-names-in-minor.svg','小調的音級名稱','標題：「以 A 小調為例」。第一至第七音級依序為主音、上主音、中音、下屬音、屬音、下中音、下主音；第七音級的「下主音」對應英文 subtonic。')
note(4,'M1-c-inD.svg','譜例的調','Key: D＝D 大調。')
note(4,'M1-c-inF.svg','譜例的調','Key: F＝F 大調。')
note(5,'1-3_major_zenhan.svg','全音與半音','「全」＝全音；「半」＝半音。由左至右依序為：全、全、半、全、全、全、半。')
note(5,'3-mv1_tokubetsu.svg','傾向音','兩個「傾性音」都譯為「傾向音」，標在 Fa 與 Si 上。')
note(5,'m1-ti-do-resolution.svg','Si 到 Do 的解決','「シ」＝Si，標為「不穩定」；「ド」＝Do，標為「穩定」。箭頭由 Si 指向 Do。')
note(5,'m1-fa-mi-resolution.svg','Fa 到 Mi 的解決','「ファ」＝Fa，標為「不穩定」；「ミ」＝Mi，標為「穩定」。箭頭由 Fa 指向 Mi。')
for asset,key,tones in [('m1-solfa-in-A.svg','A','A、B、C♯、D、E、F♯、G♯'),('m1-scale-degrees-to-solfa-inE.svg','E','E、F♯、G♯、A、B、C♯、D♯')]:
    note(5,asset,'大調音名與唱名',f'Key: {key}＝{key} 大調。「音名」由左至右為 {tones}；「階名」＝唱名，依序為 Do、Re、Mi、Fa、Sol、La、Si。圖中若有「音度」，表示音級 1～7。'+solfa)
note(5,'m1-scale-degrees-to-solfa-inGm.svg','G 小調音名與唱名','Key: Gm＝G 小調。「音名」由左至右為 G、A、B♭、C、D、E♭、F；「階名」＝唱名，對應 La、Si、Do、Re、Mi、Fa、Sol。')
note(5,'m1-solfa-youraisemeup-chorus-fa.svg','歌曲與唱名標籤','Key: C＝C 大調；左側 fa＝Fa、so＝Sol。出處標示為 Celtic Woman〈You Raise Me Up〉（原圖標示 2002），可譯為〈你鼓舞了我〉；演唱者與年份按圖保留。')
note(6,'M1-penta-relative.svg','大小調與五聲音階','上圖：Major＝大調音階，Minor＝小調音階。下圖：Major Pentatonic＝大調五聲音階，Minor Pentatonic＝小調五聲音階。')
note(8,'m1-melody-timing.svg','旋律進入的時機','「メロパート」＝主歌段落；「サビパート」＝副歌段落。括號「メロディが入るタイミング」＝「旋律進入的時機」：①與副歌段落開始同時；②提前進入；③稍後進入。')
note(9,'3-gravi_active_inactive.svg','穩定音與不穩定音','左側「安定音／Stable Tones（st）」＝穩定音；右側「不安定音／Unstable Tones（ust）」＝不穩定音。')
note(9,'m1-st-ust-semitone-resolution.svg','半音移動的解決','「半音移動による解決」＝「透過半音移動解決」。橘色箭頭標示 Fa→Mi、Si→Do。')
note(9,'m1-st-ust-tone-resolution.svg','全音移動的解決','「全音移動による解決」＝「透過全音移動解決」。黃色箭頭標示 Re→Do、Re→Mi，以及 La→Sol。')
note(9,'m1-tone-gravity.svg','音重力','標題「音重力」。右側：「上行增加緊張。」左側：「下行減少緊張。」圖上署名：島岡譲。')
note(9,'M1-tendency-resolution.svg','傾向性與解決方向','「傾性」＝傾向性：綠色「無／微」＝沒有或很弱；黃色「中」＝中等；橘色「強」＝強。實線箭頭「第一の解決」＝第一解決方向；虛線箭頭「第二の解決」＝第二解決方向。')
note(10,'3-gravitation_tikahana.svg','靠近與遠離中心','左側「近付く動き」＝靠近中心的動作；右側「離れる動き」＝遠離中心的動作。')
note(10,'3-gravitation_type1.svg','收束與發散','左側「収束」＝收束；右側「発散」＝發散。數字表示到中心音的度數距離，尖角標記表示中心音所在方向。')
note(10,'3-gravitation_type2.svg','跳進也可以收束','左側「跳躍上行収束」＝跳進上行收束；右側「跳躍下行発散」＝跳進下行發散。')
note(10,'3-gravitation_reach_stride.svg','終止與跨越','由左至右：「跳進上行收束（加上終止）」「級進下行收束（加上終止）」「跳進下行發散（加上跨越）」。str. 為 Stride（跨越）的縮寫。')
note(10,'m1-condiv-stride-comparison.svg','包含跨越的動作','「ストライドあり」＝「有跨越」。括號涵蓋右側兩個例子；跨越指跳過中心音到另一側。')
note(10,'3-gravi_sezon.svg','〈二人セゾン〉的跨越分析','圖中歌詞「きみはセゾン」重複兩次，意為「你是季節」；「僕の前にあらわれて」意為「出現在我的面前」。str.＝跨越（Stride）；數字與尖角標記表示相對中心音的距離與方向。原圖保留歌唱音節位置。')
note(10,'3-gravi_michi.svg','〈道〉的旋律分析','日文「これはじじつ」＝「這是事實」。圖中另存有英文 Every song（每一首歌）及語助詞 uh 的音節標記；原 SVG 部分文字排版重疊，未擅自改動。str.＝跨越（Stride）；數字與尖角表示相對中心音的距離與方向。')
note(10,'3-gravi_nagisa1.svg','〈渚〉副歌前半','圖中「やわらかい日々がなみのおとに染まる」意為「柔和的日子染上了海浪的聲音」。數字及尖角表示相對中心音的距離與方向；歌詞原音節位置保留。')
note(10,'3-gravi_nagisa2.svg','〈渚〉副歌後半','圖中「まぼろしよ さめないで」意為「幻影啊，別醒來」。str.＝跨越（Stride）；數字及尖角表示相對中心音的距離與方向。')
note(10,'melody-categorize.svg','旋律分析的面向', '''「音高方面」：發散／收束（另看跨越／終止）×上行／下行×跳進／級進（級進再分全音／半音）。
「時值與時機方面」：長／短×提前進入／同時進入／稍後進入。''')

def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=[x for x in json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8')) if 1<=x['unit']<=10]
    now=datetime.now(timezone.utc).isoformat()
    writes={}; results=[]
    for item in manifest:
        n=item['unit']; decision=next(d for d in decisions if d['section']=='melody' and d['unit']==n)
        for p,h in decision['reviewed_file_hashes'].items():
            assert sha((ROOT/p).read_text(encoding='utf-8'))==h, f'Changed reviewed file: {p}'
        draft_path=f'_sources/melody/{n:02d}-zh-draft.md'; pub_path=item['zh']
        olddraft=(ROOT/draft_path).read_text(encoding='utf-8'); oldpub=(ROOT/pub_path).read_text(encoding='utf-8')
        draft,pub=olddraft,oldpub
        source=blocks('melody',n,'ja'); oldtarget=blocks('melody',n,'zh')
        sizes=decision.get('target_blocks_per_source',[1]*len(source)).copy()
        protected=json.loads((ROOT/f'_sources/melody/{n:02d}-protected.json').read_text(encoding='utf-8'))
        annotations=[]
        for (unit,token),annotation in NOTES.items():
            if unit!=n:continue
            original=protected[token]
            asset=re.search(r'(_assets/melody/[^)"\s]+)',original).group(1)
            # Insert after the entire image line, including any pre-existing caption.
            marker=token if token in olddraft else asset
            line=next(line for line in draft.splitlines() if marker in line)
            same_asset_tokens=[k for k,v in protected.items() if asset in v]
            occurrence=same_asset_tokens.index(token)
            pubmatches=[m for m in re.finditer(r'^.*$',pub,re.M) if asset in m[0]]
            assert len(pubmatches)==len(same_asset_tokens),(n,asset)
            pubmatch=pubmatches[occurrence]
            assert draft.count(line)==1
            assert annotation not in draft and annotation not in pub
            draft=draft.replace(line,line+'\n\n'+annotation,1)
            pub=pub[:pubmatch.end()]+'\n\n'+annotation+pub[pubmatch.end():]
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
        rec_path=f'_reports/localization-review/melody-{n:02d}.json'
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
    for p in sorted((ROOT/'_assets/melody').rglob('*')):
        if p.is_file() and p.parent.name=='images' and 1<=int(p.parent.parent.name)<=10:
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'melody','units':list(range(1,11)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/melody-01-10.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
