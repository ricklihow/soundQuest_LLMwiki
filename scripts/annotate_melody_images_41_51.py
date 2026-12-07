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


DATA=[[41, 'M3-churchmodes-relative.svg', '調式與大小調的關係', '大調類：升 Fa 為利底安，不變為大調，降 Si 為混合利底安。小調類：升 Fa 為多利安，不變為小調，降 Si 為弗里吉安。圖中唱名 Do、Re、Mi、Fa、Sol、La、Si 對應ド、レ、ミ、ファ、ソ、ラ、シ。'], [41, 'M4-major-chromatic-approach.svg', '改動音階的實驗', '上方 C Major＝C 大調；下方 C ?????＝C（名稱待定），原圖以問號表示。橘色標示改動的音，不另替原圖命名。'], [41, 'M3-major-gypsy.svg', '改動後的音階', '上方 C Major＝C 大調；下方 C ?????＝C（名稱待定），原圖保留問號。橘色標示降低的第二音與第六音。'], [41, 'M4-arabic-diatonic.svg', '音階內和弦的分類', '下方依序：「主」＝主和弦；「特」＝特性和弦；「共」＝共通和弦；「特」＝特性和弦；最後三個「変」＝變化和弦。和弦符號保留。'], [41, 'M4-kaimei-relative-oriented.svg', '關係調視角的唱名', '標題：關係調取向的大小調觀。上列大調唱 Do、Re、Mi、Fa、Sol、La、Si；下列小調唱 La、Si、Do、Re、Mi、Fa、Sol。'], [41, 'M3-minor-scale-dorigian.svg', '音階名稱', 'C Natural min.＝C 自然小音階；C Dorigian 為原圖為混合音階所用的名稱 Dorigian，保留其拼寫。'], [41, 'M4-chromatic-tones-goninchi.svg', '原意與誤認', '左側「本来の意図」＝原本的意圖；右側「誤認知の発生」＝產生誤認。'], [41, 'M4-kaimei-super-relative-oriented.svg', '依循傳統的唱名', '標題：忠於傳統與歷史的唱名安排。C 大調唱 Do、Re、Mi、Fa、Sol、La、Si；C 小調唱 La、Si、Do、Re、Mi、Fa、Sol；C 多利安唱 Re、Mi、Fa、Sol、La、Si、Do。'], [41, 'M4-enigmatic-scale.svg', '謎音階的上下行', 'Enigmatic Scale＝謎音階；Ascend＝上行；Descend＝下行。上下行音列依原譜保留。'], [41, 'M4-prescribe-make-dorian.svg', '音階之間的改動', 'Major＝大調；Melodic min.＝旋律小音階；Mixo＝混合利底安；Dorian＝多利安。箭頭依序呈現大調到旋律小音階、混合利底安到多利安的改動。'], [41, 'M4-altshell-Aflats-risk.svg', '增二度的產生', '使用 La♭ 的和弦時，如果不把 Si 降低，就會產生增二度。'], [41, 'M4-kaimei-parallel-oriented.svg', '同主音視角的唱名', '標題：同主音取向的大小調觀。上列 Do、Re、Mi、Fa、Sol、La、Si；下列 Do、Re、Mi♭、Fa、Sol、La♭、Si♭。兩種音階都以 Do 為主音。'], [41, 'M1-tendency-resolution.svg', '傾向性與解決', '傾向性由綠到橘依序為「無、微、中、強」。實線箭頭為第一解決，虛線箭頭為第二解決。ド、レ、ミ、ファ、ソ、ラ、シ＝Do、Re、Mi、Fa、Sol、La、Si。'], [42, 'M3-blues-superimposed.svg', '疊加藍調音階', 'C minor pentatonic＝C 小調五聲音階；C major＝C 大調。圖示把小調五聲音階疊在大調和弦之上。'], [42, 'M4-melo-cancellation1.svg', '旋律保留自然音', '兩處「シャープしない」均為「不升半音」，指箭頭所示的旋律音。'], [43, 'M4-shell-R6-or-m6-compare.svg', '兩種 Shell 的比較', '左圖 R/6 表示根音與六度音構成的 Shell；右圖 m6 表示小六度 Shell。ド＝Do。斜線配置與音域保留。'], [43, 'M5-rehamo-without-reshell.svg', '不改變 Shell 的重新和聲配置', '標題：不改變 Shell 的重新和聲配置（Reharmonizing without Reshelling）。ド＝Do；m7＝小七度。'], [43, 'M5-shelling-voicing.svg', '由旋律到和弦配置', '由左至右：原質的產生→配置 Shell（表質）→配置和弦（加上聲部配置）。Shelling＝配置 Shell；Voicing＝聲部配置。ド＝Do；m7＝小七度。'], [44, 'M4-shellchange-gerbera-1.svg', '歌詞片段', '三次「ハロー」均為「你好」。歌唱音節與三度標示保留。'], [44, 'M4-cop-tegami.svg', '歌曲譜例資訊', '〈明日への手紙〉可譯為〈給明天的信〉；作曲：池田綾子。Key: C（移調）＝移調至 C 大調；切分節奏已省略。圖中的 R 為根音，各數字為 Shell 度數。'], [44, 'M4-shellchange-gerbera-3.svg', '歌詞片段', '「つながってる」＝「連結著」。音節位置與七度標示保留。'], [44, 'M4-contrary-motion.svg', '反向進行', '左例：旋律上行、低音下行。右例：旋律下行、低音上行。'], [44, 'M4-shellchange-gerbera-2.svg', '歌詞片段', '「よろしくね」＝「請多指教」。音節位置與五度標示保留。'], [44, 'M4-shellchange-14th.svg', '歌詞片段', '「つぎの」＝「接下來的……」。Rt＝根音；3、5 為三度、五度。音節位置保留。'], [44, 'M4-cop-kubetsu.svg', '兩種理論的辨別方式', '「接続系理論」＝和弦連接理論；「移動種別」＝進行類型。前者不區分這兩種例子；後者把左例視為反向、右例視為平行，認為兩者完全不同。'], [44, 'M4-contrary-parallel.svg', '同方向的進行', '左例：旋律與低音皆上行。右例：旋律與低音皆下行。'], [44, 'M4-contrary-oblique.svg', '斜向進行的四種情況', '由左至右：旋律上行、低音不動；旋律下行、低音不動；旋律不動、低音上行；旋律不動、低音下行。'], [44, 'm4-pureparallel-direct.svg', '平行與直行的分類', '上層 Parallel＝廣義的同向進行；下分 Pure Parallel＝等距平行，同方向且同度數；Direct＝直行，同方向但度數不同。'], [44, 'M4-shellchange-endaaaa.svg', '歌唱擬音', '「エンダー／イアー」以日文擬音記錄 And I… 的拉長唱法，意思是「而我……」。原圖音節與延音位置保留。'], [44, 'm4-parallel-similar.svg', '不同流派的命名', '流派 1：Parallel 指同方向移動，不問度數。流派 2：Same Direction（同方向）再分 Parallel（同向、同度數）與 Similar／Direct（同向、不同度數）。'], [44, 'M4-shellchange-14th-P.svg', '歌詞片段', '「欠ける」＝「缺少／缺損」。原圖音節與三、三、四度的標示保留。'], [45, 'M5-reshell-drop-elevate.svg', '三度移動', '指向右側的箭頭：三度下行；指向左側的箭頭：三度上行。'], [45, 'M5-reshell-close.svg', '二度移動', '「2度上行」＝二度上行；「2度下行」＝二度下行。'], [45, 'M5-reshell-active-basic.svg', '五度移動', '「5度下行」＝五度下行；「5度上行」＝五度上行。'], [45, 'M5-basic-3737.svg', '五度下行的例子', '箭頭：五度下行。下方附註：最後 III 的和弦性質改變，只是為了讓聲音好聽，與 Shell 理論無關。'], [45, 'shell-parity-mark.svg', '奇偶性的符號', '左：奇數 Shell，記為 o；右：偶數 Shell，記為 e。'], [46, 'M5-intervals-tendency.svg', '音程的傾向性', '傾向性依圖中由弱至強分為「無、弱、中、強」。R＝根音；M／m＝大／小；P＝完全；+＝增；o＝減，後接音程度數。'], [46, 'M5-do-nokemono.svg', 'Do 被排擠的漫畫', '第一格：Do：「今天我們搭檔，請多指教。」Sol：「你好。」Sol 心想：「不太熟，好緊張啊……」旁白：P4 Shell 產生，已經有緊張感。\n第二格：Re：「嗨嗨，抱歉遲到了。」Do 心想：「總覺得情況不太妙……」旁白：Re 登場，Vsus4 完成。\n第三格：Si：「蛤？Do？低音明明是 V，你怎麼在這？一拍內給我解決啦！」Do 驚慌得支支吾吾。Re 心想：「還是聽強者的吧……」Sol 心想：「開始了……我跟 Si 比較好，Do 可以消失嗎……」旁白：Si 登場，不協和與緊張增加，也就是傾向性增加。'], [46, 'M5-fa-ti-tendency.svg', '緊張與傾向性', '「緊張の解消」＝解除緊張；「傾性の減少」＝傾向性減少。'], [46, 'M5-do-gyakuten.svg', 'Do 逆轉局面的漫畫', '第一格：Do：「今天我們搭檔，請多指教。」Sol：「你好。」Sol 心想：「不太熟，好緊張啊……」旁白：P4 Shell 產生，已經有緊張感。\n第二格：Mi：「嗨嗨，抱歉遲到了。」Do：「好朋友來啦！！！」Sol 心想：「咦，Mi……？今天怎麼特別像 sus……」旁白：Mi 登場，開始遠離 V。\n第三格：Do：「怎麼看我都是和弦根音吧？有意見嗎？要表決嗎？」Mi：「五音先生你好，今天位置特別低呢。」Sol 驚慌得支支吾吾。旁白：使用的音確定為 I/V，Do 轉為穩定。'], [46, 'M5-tendency-3phases.svg', '傾向性形成的三階段', '依閱讀順序：①原質產生傾向性（旋律性傾向）；②Shell 產生傾向性（低音性傾向）；第三階段為 Shell 傾向性增減（和聲性傾向），原圖此處也標作②。Shelling＝配置 Shell；Harmonizing＝和聲配置。「強傾性」＝強傾向性；「傾性増加」＝傾向性增加。'], [46, 'M5-P4shell-voicing.svg', '旋律上方的三音', '「伴奏隊」＝伴奏聲部；「メロディ」＝旋律；「ベース」＝低音。「メロより高い位置に置かれた3rd」＝配置在旋律上方的三音。'], [47, 'M5-organizing-chords-tag.svg', '以標籤整理和弦', '帳號名稱：腦內和弦整理機器人（@chord_matome）；Share＝分享。貼文：「IVm△7(9,+11,13)，真的超有情感。」標籤依序：根音 IV、下屬功能、調外和弦、同主音小調、降系、m△7、感傷、La♭。'], [47, 'M5-organizing-chords-folder.svg', '以資料夾整理和弦', '最上層：腦。分類資料夾：調內和弦、次屬和弦、掛四和弦、減七和弦、三全音代理、轉位、持續低音、同主音小調。\n同主音小調下的音階資料夾：自然小音階（三個降記號）、多利安（兩個）、和聲小音階（兩個）、混合利底安降六（兩個）、和聲大音階（一個）、旋律小音階（一個）、混合利底安（一個）。\n選取檔案 IVm△7.chord；延伸音：9、+11、13；最後使用日期：2020 年 2 月 22 日；プレビュー＝預覽。和弦檔名與符號保留。'], [47, 'M5-organizing-chords-filtering.svg', '腦內和弦搜尋介面', '標題：腦內和弦搜尋；取消。基本設定：旋律 Do；奇偶性僅選奇數；根音範圍 I～VII。功能選項：主、屬、下屬；變位選項：無、升系、降系。下方按鈕：篩選。'], [47, 'M5-inner-voice-tendency.svg', '內聲部的對話', '左側：「怎樣，有意見嗎？」右側：「別以為帶著夥伴就能那麼囂張！」m2＝小二度。'], [48, 'M5-haromize1-list.svg', 'Shell 配置的方向', '由上至下唱名為 Si、Sol、Mi、Re；R＝根音，其他數字表示度數。向右為三度下行，向左為三度上行。'], [48, 'M5-haromize-tension-resolve.svg', '預期的傾向性', '「傾性想定①」「傾性想定②」＝預期傾向性①、預期傾向性②。'], [48, 'M5-haromize1-paritycheck.svg', '配置結果的檢查', '依圖標示：「問題なし」＝沒問題；「良い緊張と弛緩」＝良好的緊張與放鬆；「終わり方に難あり」＝結尾方式有問題。'], [48, 'M5-haromize1-paritycheck2.svg', 'Sol 的狀態', '圖中標示依序為：兩者皆穩定；Sol 解決；Sol 緊張。'], [48, 'M5-haromize-priority.svg', '安排穩定度的優先順序', '各處標語：「在開頭，如何呈現很重要」；「兩個之中至少一個要穩定」；「怎樣都可以」；「需要穩定」。'], [49, 'M5-harmonize3-6565.svg', '題材編號', '「題材②-2」＝素材②-2。'], [49, 'M5-harmonize2-IonIII.svg', '度數的簡寫', '附註：因為版面太擠，以簡略的度數方式記載。R＝根音；斜線上下的位置與原圖一致。'], [49, 'M5-harmonize2-5454.svg', '題材編號', '「題材②-1」＝素材②-1。'], [49, 'M5-harmonize2-prioritize.svg', '預期的傾向性', '「傾性想定」＝預期傾向性。'], [50, 'M5-markednotes.svg', '和弦音、延伸音與避免音', '左例：Do 是和弦音，Si 是延伸音。中例：Do 是避免音，Si 是和弦音。右例：Do、Si 都是和弦音。'], [51, 'M5-harmonize-cliche-creative-Vm-1.svg', '和弦性質的完成', '「Vm7のクオリティが完成」＝Vm7 的和弦性質完成。'], [51, 'M5-harmonize-cliche-creative-Vm-5.svg', '向下方避開', '「下方避難」＝向下方避開。'], [51, 'M5-harmonize-cliche-creative-Vm-6.svg', '向下方避開', '「下方避難」＝向下方避開。'], [51, 'M5-harmonize-cliche-creative-Vm-7.svg', '建構和弦', '「Imを構築」＝建構 Im 和弦。'], [51, 'M5-harmonize-cliche-creative-Vm-2.svg', '這次真的完成', '「Vm7がホントに完成」＝Vm7 這次真的完成。'], [51, 'M5-harmonize-combination.svg', '音數與連結數', '「音数」＝音數；「ネットワーク」＝連結網絡。2、3、4、5、6 個音，各有 1、3、6、10、15 組兩音連結。'], [45, 'M4-cop-tegami.svg', '歌曲譜例資訊', '〈明日への手紙〉可譯為〈給明天的信〉；作曲：池田綾子。Key: C（移調）＝移調至 C 大調；切分節奏已省略。圖中的 R 為根音，各數字為 Shell 度數。'], [45, 'M4-shellchange-14th.svg', '歌詞片段', '「つぎの」＝「接下來的……」。Rt＝根音；3、5 為三度、五度。音節位置保留。'], [45, 'M4-shellchange-endaaaa.svg', '歌唱擬音', '「エンダー／イアー」以日文擬音記錄 And I… 的拉長唱法，意思是「而我……」。原圖音節與延音位置保留。']]
for row in DATA: note(*row)


note(46,'3-IV_arch_and_persona_conflict.svg','原質、表質與和弦功能','Kernel＝原質：Supertonic（上主音）→Tonic（主音）。Shell＝表質：五度→四度。TDS＝主／屬／下屬的功能分類；本例維持 Dominant（屬功能）。')
note(46,'M5-do-2ten-kaiketsu.svg','緊張與傾向性','「緊張の解消」＝解除緊張；「傾性減少」＝傾向性減少。')
for u in [47,48]:note(u,'M5-intervals-to-parity.svg','從音程到奇偶性','Interval＝音程；Parity＝奇偶性。左組奇數 Shell 記為 o，右組偶數 Shell 記為 e。R＝根音；M／m＝大／小；P＝完全；+＝增；o（音程前綴）＝減，後接度數。')

def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=[x for x in json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8')) if 41<=x['unit']<=51]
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
        if p.is_file() and p.parent.name=='images' and 41<=int(p.parent.parent.name)<=51:
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'melody','units':list(range(41,52)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/melody-41-51.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
