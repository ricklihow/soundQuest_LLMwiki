"""Visually reviewed image translations for melody units 11–20, 2026-12-01."""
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
        ident=re.search(r'\d+',token)[0]
        NOTES[(unit,token)]='\n'.join(['> [!note] 圖內文字譯註｜'+heading]+['> '+line if line else '>' for line in text.strip().splitlines()])+f'\n> <!-- sq-image-note: melody-{unit:02d}-{ident} -->'

for suffix,title,text in [
 ('melo_dai1on.svg','第一音','主音。'),
 ('melo_dai2on.svg','第二音','上主音（第二音級）。'),
 ('melo_dai3on.svg','第三音','中音（第三音級）。'),
 ('melo_dai4on.svg','第四音','下屬音（第四音級）。'),
 ('melo_dai5on.svg','第五音','屬音（第五音級）。'),
 ('melo_dai6on.svg','第六音','下中音（第六音級）。'),
 ('melo_dai7on.svg','第七音','導音（第七音級）。')]:note(11,suffix,title,'圖中標示：'+text)
note(11,'Curwen_Hand_Signs_MT.jpg','調內各音的手勢與性格', '''這張英文史料的頁首為「標準課程」，標題為「調內各音的手勢」。說明提醒：手勢是從教師左側觀看的樣子，不是從正面看；教師尤其要注意這點。
| 原圖唱名 | 常用唱名 | 圖中對聲音性格的描述 |
| --- | --- | --- |
| soh | Sol | 宏偉或明亮 |
| te | Si | 尖銳或敏感 |
| me | Mi | 穩定或平靜 |
| doh | Do | 強壯或堅定 |
| ray | Re | 振奮或充滿希望 |
| lah | La | 悲傷或哭泣般 |
| fah | Fa | 淒涼或令人敬畏 |
頁尾：fe 的手勢，教師把食指水平指向左方；ta 則同樣指向右方。學生所見方向與教師相反，並與 Modulator（唱名音高圖）的方向一致。se 的手勢則把食指直接指向全班。fe、ta、se 保留史料原來的唱名拼法；表中性格描述為該史料的說法。''')
solfa='「ド、レ、ミ、ファ、ソ、ラ、シ」依序對應 Do、Re、Mi、Fa、Sol、La、Si；do／so 分別為 Do／Sol。'
note(12,'m1-range-consume.svg','音域的使用速度','左上「Aメロ」＝A 段主歌。人物：「照這種速度消耗音域，發展撐得到副歌嗎？」')
note(12,'m1-range-division-do-norishiro.svg','共用的中心音','「把它視為同時屬於上下兩個區域的連接處。」箭頭指向上下音域共用的 Do。')
note(12,'m1-range-division-so-border.svg','音域區段','兩個 segment 都表示「音域區段」，由 Sol 作為上下區段共用的分界。')
note(12,'m1-segments-oshakasama.svg','〈おしゃかしゃま〉的音域配置','左側①～④為音域區段編號，do／so 為 Do／Sol。「メロ」＝主歌；「サビ」＝副歌。圖上調性為 D 小調（Key: Dm）。')
note(12,'m1-2segments-pattern.svg','雙區段的兩種選法','左側①～④為區段編號。「ド〜ドで2区画」＝以 Do～高八度 Do 組成兩區段；「ソ〜ソで2区画」＝以 Sol～高八度 Sol 組成兩區段。')
note(12,'m1-2segments-open-close.svg','外向型與內向型','橘色「外向きの組織」＝外向型組織：由內部朝兩端的 Do 移動。綠色「内向きの組織」＝內向型組織：由上下兩側朝中央 Do 移動。①～④為區段編號；do＝Do。')
note(12,'M1-1oct-2seg-open.svg','外向型雙區段','Key: C＝C 大調。左半「較沉穩的區域：朝下方接近中心音」；右半「情緒高昂的區域：朝上方接近中心音」。'+solfa)
note(12,'M1-segments-kawaikute.svg','D 大調中的相對唱名','Key: D＝D 大調。由左至右：Do、Re、Mi、Fa、Sol、La、Si、Do。日文唱名為相對唱名，原圖位置保留。')
note(12,'M1-1oct-close-2seg.svg','內向型雙區段','Key: C＝C 大調。由左至右的唱名為 Sol、La、Si、Do、Re、Mi、Fa、Sol。左半「較沉穩的區域：從下方接近中心音」；右半「情緒高昂的區域：從上方接近中心音」。下方：「也能使用跨越喔！」')
note(12,'M1-close-2seg-yorushika.svg','E 大調中的內向型雙區段','Key: E＝E 大調。由左至右唱名為 Sol、La、Si、Do、Re、Mi、Fa、Sol；日文假名分別為「ソ、ラ、シ、ド、レ、ミ、ファ、ソ」。')
note(12,'m1-3seg-pretender.svg','〈Pretender〉的音域配置','原圖調性為 A♭ 大調。①～④為音域區段，do／so 為 Do／Sol。下方由左至右：「Aメロ」＝A 段主歌；「Bメロ」＝B 段／副歌前段；「サビ」＝副歌。')
note(12,'m1-3seg-haruwo.svg','〈春を告げる〉的音域配置','原圖調性為 D♯ 小調。①～③為音域區段，do／so 為 Do／Sol。下方由左至右：「サビ」＝副歌；「Aメロ」＝A 段主歌；「Bメロ」＝B 段／副歌前段。')
note(12,'m1-1oct-selection-examples.svg','歌曲的八度音域配置','圖中 do／so 為 Do／Sol。由左至右是〈What is Love?〉、〈Welcome to New York〉，以及同列於右側的〈Wonderwall〉、〈ヘビーローテーション〉（Heavy Rotation，意為反覆播放）、〈バニラソルト〉（Vanilla Salt，意為香草鹽）。保留歌曲原名，供對照原文。')
note(12,'M1-1oct-2seg-open-plus-alpha.svg','在八度音域之外增加音','Key: C＝C 大調。由左至右唱名為 Si、Do、Re、Mi、Fa、Sol、La、Si、Do、Re。下方標示依序為「半音解決」「較沉穩的區域」「情緒高昂的區域」「高峰」。兩個弧形箭頭都標示「也能使用跨越喔！」')
note(12,'m1-1oct-expansion-examples.svg','雙區段的擴充範例', '''圖中 do／so 為 Do／Sol。四組由左至右：
- 〈Sing Out!〉：外向型雙區段，加下方延伸。
- 〈桜の木になろう〉（可譯為〈成為櫻花樹〉）：外向型雙區段，加上方延伸。
- 〈Dynamite〉：內向型雙區段，加上方延伸。
- 〈Make You Happy〉：內向型雙區段，加上、下方延伸。
星號註記：「〈Dynamite〉在接近結尾時轉調，因此若以絕對音高計算，整體音域還要再寬一個全音。」''')
# Unit 13's flowchart already has a complete, separately recorded translation.
note(13,'1-4_onmeikaimei.svg','音名與唱名','「音名」由左至右是 Mi、Fa♯、Sol♯、La、Si、Do♯、Re♯、Mi；「階名」＝相對唱名，依序為 Do、Re、Mi、Fa、Sol、La、Si、Do。')
note(13,'m1-rap-tsumetai-hi-lo.svg','語音的高低','「高」「低」分別為較高、較低的音高。「つめたい」意為「冰冷的」：圖中「つ、い」在低處，「め、た」在高處。保留假名與語音音高的對位。')
note(13,'m1-rap-pitch-tsumetai.svg','兩種「つめたい」的音高輪廓','「照準」＝瞄準的音高；「つめたい」意為「冰冷的」。①橘色例子以黃色基準音高為起終點，中間「めた」較高；②藍色例子整體較低，尾音「い」再向下。')
note(13,'m1-rap-pitch-nanimo.svg','饒舌的瞄準音高與詞句','「照準」＝瞄準的音高。詞句「今日は何もいいことがない」＝「今天什麼好事都沒有」。原圖用假名及漢字標示各音節的音高輪廓，保留其位置。')
note(13,'m1-rap-pitch-whoru.svg','詞語與瞄準音高','「照準」＝瞄準的音高。「マフィア」＝黑手黨；「キャリア」＝經歷／資歷。原圖把這兩個詞分音節放在音高線旁。')
stride='由左至右：「跳進上行收束（加上終止）」「級進下行收束（加上終止）」「跳進下行發散（加上跨越）」。str.＝跨越（Stride）。'
note(14,'3-gravitation_reach_stride.svg','終止與跨越',stride)
icdlabels='Root＝根音；3rd＝三度；5th＝五度；7th＝七度；2nd＝二度；4th＝四度；6th＝六度。這些是旋律相對於和弦根音的音程位置。'
nigori=icdlabels+'圖中根音、三度、五度、七度下方「濁りなし」＝沒有混濁；二度、四度、六度下方「濁りあり」＝有混濁。此為原圖的概括分類。'
note(14,'melo_nigori.svg','相對和弦的位置與混濁感',nigori)
note(15,'melo_nigori.svg','相對和弦的位置與混濁感',nigori)
note(15,'M2-vertical-roles.svg','水平與垂直的角色衝突','左側：「要我解決？蛤？現在我可是主角耶。」右側：「就算說我是穩定音，這種身在客場的違和感也太強了……」')
note(15,'3-II_about_icd.svg','和弦內音級','ICD＝和弦內音級（In-Chord Degree）。數字表示旋律相對當下和弦根音的位置；超過七度後，跨八度回到 1。')
tendency=icdlabels+'左側「傾性を弱める」＝減弱傾向性；右側「傾性を強める」＝增強傾向性。七度另以中間色表示。'
note(15,'melo_icd_tendency.svg','和弦位置對傾向性的影響',tendency)
note(15,'melo_modal-chordal-combination.svg','水平與垂直分析的組合', '''Horizontal Analysis＝水平分析；Vertical Analysis＝垂直分析；Chord Function＝和弦功能。
- 水平：第四音（強傾向性）→第三音（低傾向性）。
- 垂直：四度（強烈混濁）→三度（清澈）。
- 和弦功能：Tonic＝主功能。''')
note(15,'melo_modal-chordal-combination2.svg','兩種解決方向不一致', '''Horizontal Analysis＝水平分析；Vertical Analysis＝垂直分析；Chord Function＝和弦功能。
- 水平：導音（強傾向性）→主音（無傾向性）。
- 垂直：三度（清澈）→四度（強烈混濁）。
- 和弦功能：Dominant＝屬功能。''')
note(15,'M2-vertical-resolution.svg','垂直的解決','「（垂直的な）解決」＝「垂直關係上的解決」，表示旋律相對當下和弦的關係獲得解決。')
note(16,'2-3_yami_mu.svg','三音的性質比喻','兩側的「無属性」＝無屬性；中間「闇属性」＝暗屬性；右方「暗い響き」＝陰暗的聲響。圖中以這個比喻表達中間音帶來的和弦色彩。')
note(16,'3-II_kernel-shell.svg','原質與表質','Kernel＝原質，指向內部核心；Shell＝表質，指向外層。沿用本篇的術語。')
note(16,'melo_icd_tendency.svg','和弦位置對傾向性的影響',tendency)
features=icdlabels+'下方「それぞれに特徴がある」＝「各自都有其特徵」。'
note(16,'melo_1357_character.svg','不同 Shell 的特徵',features)
note(17,'melo_1357_character.svg','不同 Shell 的特徵',features)
note(16,'m2-licorice-icd.svg','〈リコリス〉的和弦內音級','出處：Spitz（スピッツ）〈リコリス〉；作曲：草野正宗。ICD＝和弦內音級；數字是旋律相對當下和弦根音的位置，羅馬數字及 m 則保留作為和弦代號。')
for asset,title,text in [
 ('3-II_shell_sample_rt.svg','Root Shell 範例','Rt＝Root，即根音位置。'),
 ('3-II_shell_sample_3rd.svg','3rd Shell 範例','3rd＝三度位置。'),
 ('3-II_shell_sample_5th.svg','5th Shell 範例','5th＝五度位置。'),
 ('3-II_shell_sample_7th.svg','7th Shell 範例','7th＝七度位置。')]:note(16,asset,title,text+'橘色連線標出旋律與和弦根音之間的關係。')
note(19,'m2-5thshell-no-tendency.svg','根音與五度位置','ICD＝和弦內音級；Rt＝根音位置；5th＝五度位置。圖中比較相同旋律在不同和弦下的角色；和弦代號 IV、VIm 保留。')
note(20,'3-7_oblivion.png','譜例中的兩種音程','橘色圓圈「7度」＝七度；藍色圓圈「3度」＝三度。圓圈標出旋律與當下和弦的音程關係。')
note(20,'m2-7thshell-no-tendency.svg','七度位置的例子','ICD＝和弦內音級；7th＝七度位置。圖中三個旋律音都標為七度，底下和弦依序為 IV、IIm、V；顏色依原圖保留。')

def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=[x for x in json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8')) if 11<=x['unit']<=20]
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
        message=f'2026-12-01：目視核對原圖，新增 {len(annotations)} 則圖下台灣華語譯註；既有正文與原圖不變。本輪僅核定增補內容，非重新審校其他段落。'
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
        if p.is_file() and p.parent.name=='images' and 11<=int(p.parent.parent.name)<=20:
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':('existing_annotation_retained' if '50f815ad51-M1-rap-flow-chart.svg' in rel else ('annotated' if rel in annotated else 'no_japanese_explanatory_text')),
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'melody','units':list(range(11,21)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/melody-11-20.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
