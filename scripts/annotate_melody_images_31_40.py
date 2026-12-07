"""Visually reviewed image translations for melody units 31–40, 2026-12-03."""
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

note(31,'M3-churchmodes-relative.svg','以大小調與變化音整理調式', '''左欄「メジャー系」＝大調類；右欄「マイナー系」＝小調類。各列如下：
| 變化 | 大調類 | 小調類 |
| --- | --- | --- |
| Fa♯ | 利底安 | 多利安 |
| 無變化 | 大調 | 小調 |
| Si♭ | 混合利底安 | 弗里吉安 |
中央雙向箭頭表示大、小調之間的關聯。唱名「ド、レ、ミ、ファ、ソ、ラ、シ」＝Do、Re、Mi、Fa、Sol、La、Si；小調列從 La 開始。''')
note(31,'3-III_churchmodes_chart.svg','七種教會調式總表', '''原圖由上至下：
| 調式 | 圖中的特徵說明 |
| --- | --- |
| Lydian／利底安 | Fa 升高，具有漂浮感 |
| Ionian／伊奧尼安 | 就是一般大音階，標準的明亮感 |
| Mixolydian／混合利底安 | Si 降低，與主音相距全音，具有力量感 |
| Dorian／多利安 | 小調唱名的 Fa 升高，帶有異國情調 |
| Aeolian／愛奧利安 | 就是一般小音階，標準的陰暗感 |
| Phrygian／弗里吉安 | 小調唱名的 Si 降低，與主音相距半音，沉重而低沉 |
| Locrian／洛克里安 | 小調唱名的 Mi 降低，與主音形成減五度，最陰暗且不穩定 |
原圖這張表以各調主音為 Do 描述變化：多利安寫 La 升高、弗里吉安寫 Re 降低、洛克里安寫 Sol 降低；上表另交代本教材小調以 La 為主音時的對應，避免混淆。
major group＝大調類：大三度＋完全五度；minor group＝小調類：小三度＋完全五度；extra minor＝額外的小調類：小三度＋減五度。表情描述為原圖的概括。''')
legend='圖下分類標記：「主」＝主和弦；「特」＝特性和弦；「共」＝共通和弦；「変」＝變化類；「補」＝補助和弦。括號也依原圖保留，表示作者另加的限定。'
for asset in ['3-III_dorian_allchords.svg','3-III_phrygia_allchords.svg','3-III_mixo_allchords.svg']:note(31,asset,'調式和弦的分類標記',legend)
note(31,'3-III_locrian-nakama.svg','B 小調與 B 洛克里安','上方 B Minor＝B 小調；下方 B Locrian＝B 洛克里安調式。藍色連線標出兩者共通的第三、第四與第七音。')
note(31,'3-III_locrian-compari.svg','三種以 B 為主音的音階','由上至下：B 小音階、B 弗里吉安調式、B 洛克里安調式。色帶依序標出第二音與第五音降低的位置。')
note(31,'m3-diatonic-scale.svg','全音階的圓形配置','「ダイアトニックスケール」＝全音階。do、re、mi、fa、sol、la、si 為 Do、Re、Mi、Fa、Sol、La、Si；W＝全音，H＝半音。')
note(31,'3-II_blues_C7.svg','C 混合利底安音階','C Mixolydian Scale＝C 混合利底安音階；左側 C7 是和弦代號。')
note(32,'M3-A-natural-minor.svg','A 小音階的唱名','A Minor Scale＝A 小音階。由左至右「ラ、シ、ド、レ、ミ、ファ、ソ」＝La、Si、Do、Re、Mi、Fa、Sol。')
note(32,'M3-so-la-gravitation.svg','大小調中的主從關係','左側「長調での主従関係」＝大調中的主從關係；右側「短調での主従関係」＝小調中的主從關係。箭頭方向依原圖保留。')
note(32,'M3-minor-fa-resolution.svg','大小調中的解決方向','上排「長調の場合」＝在大調中；下排「短調の場合」＝在小調中。')
note(32,'c1-popular-monism-yurayura.svg','大小調之間的擺盪','左側「長調」＝大調；右側「短調」＝小調。monism＝一元論，沿用本篇對同一音組在大小調間擺盪的討論。')
note(32,'m3-la-tendency-thegetaway-iii.svg','歌詞與落點','圖中英文「we will do our thing tonight」意為「今晚我們要做自己的事」。保留原圖的歌詞配置與落點。')
note(32,'m3-la-tendency-thegetaway-v.svg','歌詞與落點','圖中英文「through the future」意為「穿越未來」。原圖把 future 拆成 fu－ture，保留音節位置。')
note(32,'m3-la-tendency-guetta.svg','短句中的落點','Key: Cm＝C 小調。圖中兩次「girls at」是歌曲句尾片段，意為「女孩們在哪裡」這個問句的末尾；保留原片段與音節位置。')
note(32,'m3-la-tendency-minato.svg','〈みなと〉的歌詞片段','原圖拆散的歌詞片段：「ふねに」＝「在船上／到船上」；「いる」＝「在、停留」；「わけじゃなく」＝「並不是……」；「だけど」＝「不過」。這裡逐一對照圖中片段，不補成圖外的完整歌詞；原音節位置保留。出處：Spitz（スピッツ）〈みなと〉，可譯為〈港口〉；作詞：草野正宗。')
note(33,'M4-shell-slash.svg','Shell 的雙重位置標記','R＝根音。斜線左側表示相對於和弦本體的位置，右側表示相對於低音的位置。R/6＝根音／六度；3/R＝三度／根音；5/3＝五度／三度；2/7＝二度／七度。')
note(33,'M4-shell-R6-autocomplete.svg','由雙重標記推知低音','「I の……」＝「I 和弦的……」；「ベースが3rdと自動的に分かる」＝「便能自動知道低音是三音」。圖中 R/6 表示旋律為和弦根音，並與低音相距六度。')
note(33,'M4-shell-double-position.svg','簡稱的寫法','「I の R/6」＝「I 和弦的 R/6 Shell」。R 代表根音，6 表示相對低音的六度關係。')
note(33,'M4-shell-3R.svg','3/R Shell 的例子','3/R 表示旋律是和弦的三音，同時也是斜線低音的根音位置。四個例子都以相同方式標記。')
note(33,'M4-shell-3R-kinsoku.svg','古典派理論的禁則','「古典派理論での禁則」＝「古典派理論中的禁則」。括號涵蓋兩個 3/R 例子；這是原圖所呈現的流派規則。')
note(34,'M4-nigori-avoid.svg','避免音','Avoid＝避免音；圖中以橘色標出相對 I 和弦的 Fa。')
note(34,'M4-nigori-avoid-avoid.svg','聲響條件不同的例子','OK!＝可以。圖中 Fa 改以綠色標出；和弦配置依原圖保留。')
note(34,'melo_modal-chordal-combination.svg','水平與垂直分析','Horizontal Analysis＝水平分析：第四音（強傾向性）→第三音（低傾向性）。Vertical Analysis＝垂直分析：四度（強烈混濁）→三度（清澈）。Chord Function＝和弦功能；Tonic＝主功能。')
note(34,'melo_icd_tendency.svg','和弦位置與傾向性','Root＝根音；3rd／5th／7th＝三／五／七度；2nd／4th／6th＝二／四／六度。左側「減弱傾向性」，右側「增強傾向性」；七度另以中間色標示。')
note(34,'3-IV_choices.svg','旋律動作的三種選擇軸','方向：上行／下行。距離：跳進／級進（原文「順次」）。混濁感：解決／未解決。')
note(34,'3-IV_arch_and_persona_conflict.svg','原質、表質與和弦功能','Kernel＝原質：Supertonic（上主音）→Tonic（主音）。Shell＝表質：五度→四度。TDS＝主／屬／下屬的功能分類；本例維持 Dominant（屬功能）。')
note(34,'tenshini.svg','〈天使にふれたよ〉的引用','出處：〈天使にふれたよ〉，可譯為〈觸碰到天使了〉；作曲：川口進。ICD＝和弦內音級；上方數字表示旋律相對當下和弦根音的音程度數。')
icd='ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。'
for a in ['3-IV_resolve_1.svg','3-IV_resolve_2d.svg','3-IV_resolve_2u.svg','3-IV_resolve_3d.svg','3-IV_resolve_4d.svg','3-IV_resolve_4u.svg','3-IV_resolve_delayed1.svg','3-IV_resolve_delayed2.svg']:note(34,a,'譜例的和弦內音級',icd)
note(35,'melo_2ndshell_interval.svg','二度的完整音程','「長2」＝大二度；「短2」＝小二度。I、IIm、IV、V、VIm 上為大二度；IIIm 上為小二度。')
note(35,'melo_2ndshell_archetype.svg','二度 Shell 的傾向性','「長2」＝大二度；「短2」＝小二度。依圖中 I、IIm、IIIm、IV、V、VIm 的順序，傾向性標為「中等、微弱、最強、微弱、（中等）、強」。')
for a in ['3-IV_maj2shell.svg','3-IV_M2_resolve.svg','3-IV_M2_resolve_62.svg']:note(35,a,'大二度 Shell 的音程標記','M2＝大二度；Root＝根音；3rd＝三度。和弦代號及箭頭方向依原圖保留。')
note(35,'3-IV_thislove.svg','〈This Love〉的譜例','出處：Maroon 5〈This Love〉（原圖標示 2002）；作曲：Adam Levine、Jesse Carmichael。ICD＝和弦內音級，上方數字是旋律相對和弦根音的度數。年份依原圖保留。')
for a in ['3-IV_resolve_min2_IIIm_local.svg','3-IV_resolve_min2_IIIm_inherited.svg']:note(35,a,'譜例中的 ICD','ICD＝和弦內音級。數字表示旋律相對當下和弦根音的度數；表情與箭頭依原圖保留。')
note(36,'melo_4thshell_IIIm.svg','旋律已經落地','「メロは着地済み」＝「旋律已經落地了」。P4＝完全四度。')
note(36,'melo_4thshell_avoid.svg','與和弦音相距半音','兩處「半音上」＝「高半音」。圖中曲線連結和弦音與其上方、跨八度配置的旋律音。')
for a in ['melo_4thshell_analogy.svg','melo_4thshell_interval.svg','melo_4thshell_I.svg','melo_4thshell_V.svg','3-IV_M4_resolve_I.svg','3-IV_d4_resolve.svg']:note(36,a,'四度相關音程標記','P4＝完全四度；+4＝增四度；M2＝大二度；M3＝大三度；P5＝完全五度；3rd／5th＝三度／五度。圖中只採用其中對應的標記。')
for a in ['3-IV_4thshell_IIIm_modal.svg','3-IV_4th_usesus4.svg']:note(36,a,'譜例中的 ICD','ICD＝和弦內音級。數字表示旋律相對當下和弦根音的音程度數。')
note(36,'3-IV_4thshell_umaberasu.svg','歌曲譜例的出處','MONKEY MAJIK × サンドウィッチマン〈ウマーベラス〉（2018）；作曲：Maynard、Blaise。團名及歌名保留原文供查找；ICD＝和弦內音級。')
note(37,'melo_6thshell_IIm.svg','小和弦上的大六度','M6＝大六度；「マイナーコード」＝小和弦。')
note(37,'3-IV_6th_V_resolve.svg','V 和弦上六度的三種走法','由左至右：「平緩地落地」「適度的感傷」「帶有情感的上升」。音程標記 M6＝大六度、P5＝完全五度、M3＝大三度、m7＝小七度。')
note(37,'M4-shell-R6-or-m6-compare.svg','R/6 與小六度的區別','左側 R/6＝相對和弦本體為根音、相對低音為六度；右側 m6＝小六度。兩者標記不能混為一談。')
for a in ['melo_6thshell_m6s.svg','melo_6thshell_interval.svg','melo_6thshell_IIm_a4.svg','3-IV_6thshell_IIm_resolve.svg','3-IV_6thshell_VIm6_inherited.svg','3-IV_6thshell_IIm6_sample.svg']:note(37,a,'六度相關音程標記','M6＝大六度；m6＝小六度；M7＝大七度；m7＝小七度；M3＝大三度；M2＝大二度；P5＝完全五度；+4＝增四度。ICD（若有標示）＝和弦內音級；各圖採用其中相應的標記。')
note(38,'M4-shell-natural-or-altered.svg','自然 Shell 與變位 Shell','「自然シェル」＝自然 Shell；「変位シェル」＝變位 Shell。由左至右為自然、變位、自然、自然、變位、自然。音程標記 Rt＝根音、m3＝小三度、m2＝小二度、P4＝完全四度、+5＝增五度、m7＝小七度。')
note(38,'M4-shell-altered-root.svg','變位根音位置的使用頻率','Rt＝根音。四例上方由左至右：「稍微少見」「稍微少見」「少見」「相當少見」。')
note(38,'M4-shell-altered-5th-TypeA.svg','可自然使用的五度位置','「普通に使える」＝「可以正常使用」。P5＝完全五度。')
note(38,'M4-shell-altered-5th-TypeB.svg','需要留意的變化五度','「要注意」＝「需要注意」。+5＝增五度；o5＝減五度。')
note(38,'M4-shell-altered-7th.svg','兩種七度 Shell','左側「変位シェル」＝變位 Shell，m7＝小七度；右側「自然シェル」＝自然 Shell，M7＝大七度。')
note(38,'M4-shell-III7-arrange.svg','同一旋律的伴奏方式','由上至下：「メロディ」＝旋律；「単音伴奏」＝單音伴奏；「コード伴奏」＝和弦伴奏。❶～❺為五種例子的編號。')
note(39,'M4-pd-fukusyu.svg','兩種調外和弦','左側「二次ドミナント」＝次屬和弦；右側「パッシング・ディミニッシュ」＝經過減和弦。')
note(39,'M4-altshell-tendency-change.svg','變位改變了音之間的距離','左上與右下：「平滑的半音移動」。右上：「有力的全音移動」。左下保留問號，表示原本的半音動作在變位後引發疑問。')
note(39,'M4-melo-cancellation1.svg','旋律不跟隨升高','兩處「シャープしない」＝「不升半音」。紫色箭頭指出旋律保留自然音的位置。')
note(39,'M4-cancel-sharp-or-flat.svg','升系與降系的抵銷音','左側：「升系：抵銷音位於變位音下方半音。」右側：「降系：抵銷音位於變位音上方半音。」')
note(39,'M4-shell-altered-chigau.svg','反例中的歌詞','「ちがう」＝「不對／不一樣」，假名依三個音配置，位置保留。')
note(39,'M4-cancel-wrong-music.svg','批評反例的戲劇化台詞','人物：「這一頁放的音樂是錯的音樂，是胡來的音樂！！」講台標語 THEORY WE CAN BELIEVE IN＝「我們可以相信的理論」；MUSIC THEORY RULES THE WORLD＝「音樂理論支配世界」。這是原圖的戲劇化台詞。')
note(39,'M4-cancel-III7-rakujitsu.svg','〈落日〉中的抵銷音','調性為 D♭ 大調。上方唱名「ラ、ソ、ファ、ミ」＝La、Sol、Fa、Mi；下方歌詞片段「たどるか」意為「是否循著……」。出處：東京事変〈落日〉（原圖標示 2012）；作詞、作曲：椎名林檎。年份與截取片段按圖保留。')
note(40,'C2-rental-from-where.svg','借用音階的選擇', '''依原圖由上至下：
- 三個降記號：Natural Minor＝自然小音階。
- 兩個降記號：Harmonic Minor＝和聲小音階；Dorian＝多利安調式；Mixolydian ♭6＝混合利底安降六調式。
- 一個降記號：Melodic Minor＝旋律小音階；Harmonic Major＝和聲大音階；Mixolydian＝混合利底安調式。''')
for a in ['M4-major-minor-station.svg','M4-major-minor-step.svg','M4-major-minor-leap.svg']:note(40,a,'大小調兩條音列','Major Line＝大調線；Minor Line＝小調線。共同音為 Do、Re、Fa、Sol；大調線其餘為 Mi、La、Si，小調線則為 Mi♭、La♭、Si♭。圖中的假名「ド、レ、ミ、ファ、ソ、ラ、シ」依序為 Do、Re、Mi、Fa、Sol、La、Si；箭頭與圈選保留。')
note(40,'M4-altshell-Aflats.svg','La♭ 與 Si♭ 的連動','「使用 La♭ 的一方，傾向也把 Si 加上降記號。」圖中旋律為 La♭→Si♭→Do。')
note(40,'M4-altshell-Aflats-risk.svg','不降低 Si 的結果','「使用 La♭ 的和弦時，如果不把 Si 降低，就會產生增二度。」')
note(40,'M4-altshell-Aflats-dotido.svg','Do、Si、Do 的半音動作','「Do－Si－Do 是平滑的半音移動。」')
note(40,'M4-shell-henna-leap.svg','線條中的變化音程','「減4」＝減四度；「増2」＝增二度；「増4」＝增四度；「増1」＝增一度。原圖紅色標記指出這些特殊音程的位置。')
note(40,'M4-rental-from-where.svg','三個音階世界','由上至下：「大調世界」「自然小調世界」「和聲小調世界」。下方「増二」＝增二度，標示 La♭ 到 Si 的間距。')
note(40,'M4-VIIb-choice.svg','兩種自然的旋律動作','左側「自然な動き」＝自然的動作；右側「これも自然な動き」＝這也是自然的動作。')
note(40,'M4-shell-aiko-kizukare.svg','歌曲譜例的文字','歌詞片段「になるけど」意為「雖然會變成……」。出處：AIKO〈気づかれないように〉（2006，可譯為〈為了不被察覺〉）；作詞、作曲：AIKO。原圖的音節位置保留。')


def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=[x for x in json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8')) if 31<=x['unit']<=40]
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
        message=f'2026-12-03：目視核對原圖，新增 {len(annotations)} 則圖下台灣華語譯註；既有正文與原圖不變。本輪僅核定增補內容，非重新審校其他段落。'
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
        if p.is_file() and p.parent.name=='images' and 31<=int(p.parent.parent.name)<=40:
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'melody','units':list(range(31,41)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/melody-31-40.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
