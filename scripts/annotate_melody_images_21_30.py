"""Visually reviewed image translations for melody units 21–30, 2026-12-01."""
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

note(21,'3-14_score-hetapii1.png','K／S 分析的譜例標記','Root＝根音位置；3rd＝三度位置；5th＝五度位置。右側橘字「下属音のムダ撃ち」＝「不必要地使用下屬音」，圈出作者認為多餘的音。')
note(21,'3-14_score-hetapii2.png','K／S 分析的譜例標記','Root＝根音位置；3rd＝三度位置；5th＝五度位置。彩色方框標出旋律相對和弦的位置。')
note(21,'3-14_score-hetapii3.png','K／S 分析的譜例標記','Root＝根音位置；5th＝五度位置。彩色方框標出旋律相對和弦的位置。')
note(22,'M1-hamori-classification-kanji.svg','和聲音程的質地分類', '''原圖以「濁、柔、硬」概括三類質地：混濁、柔和、硬朗。右側「近」「遠」表示聲部距離較近或較遠。上下箭頭表示副聲部在主旋律的上方或下方。
| 質地 | 較近的配置 | 較遠的配置 |
| --- | --- | --- |
| 混濁 | 上／下二度 | 上／下七度 |
| 柔和 | 上／下三度 | 上／下六度 |
| 硬朗 | 上／下四度 | 上／下五度 |''')
note(22,'M1-hamori-classification-kanji-full.svg','完整的和聲音程分類', '''「濁」＝混濁：近距離為二度，遠距離為七度。「柔」＝柔和：近距離為三度，遠距離為六度。「硬」＝硬朗：近距離為四度，遠距離為五度。「澄」＝清澈：近距離為同音，遠距離為八度。各類都可放在主旋律上方或下方。
下方「トライトーン」＝三全音，另外列出，不歸入一般四度／五度的硬朗類型。''')
note(22,'M1-hamori-classification-juu.svg','四種柔和配置','標題「柔の配置」＝柔和配置。欄位「近」「遠」為較近、較遠；列標「上」「下」表示上方、下方。較近為上／下三度，較遠為上／下六度。')
note(22,'M1-hamori-classification-octave-up.svg','把下方和聲移到上方','「把下方和聲升高一個八度，變成上方和聲。」圖中下二度→上七度；下三度→上六度；下四度→上五度。')
note(22,'M1-hamori-classification-octave-down.svg','把上方和聲移到下方','「把上方和聲降低一個八度，變成下方和聲。」圖中上二度→下七度；上三度→下六度；上四度→下五度。')
note(22,'M2-hamori-enkin-illustration.svg','聲部距離的聽感','左側「近の配置」＝較近的配置：「重視輪廓」。右側「遠の配置」＝較遠的配置：「重視寬廣感」。附註：「本圖僅為示意。」')
note(22,'M1-hamori-ue-tendency.svg','上方和聲的突出程度','左側「穩定音 Do」：「不太引人注意」。右側「強傾向音 Fa」：「相當引人注意」。')
note(22,'M2-hamori-parity.svg','主副聲部的奇偶組合','黑色實心音符「主」＝主旋律；空心音符「副」＝副聲部。o＝奇數度，e＝偶數度。由左至右的主／副組合為奇／奇、奇／偶、偶／奇、偶／偶。')
note(22,'M2-hamori-parity-ishiki.svg','奇偶音級與穩定感','原圖分組：根音、三度、五度標為「穩定」；七度為「稍微不穩定」；二度、四度、六度為「不穩定」。o／e 分別表示奇數度／偶數度。')
note(22,'melo_icd_tendency.svg','和弦位置與傾向性','Root＝根音；3rd／5th／7th＝三／五／七度；2nd／4th／6th＝二／四／六度。「傾性を弱める」＝減弱傾向性；「傾性を強める」＝增強傾向性。七度另以中間色標示。')
note(22,'m2-hamori-kakehashi-kou.svg','〈栄光の架橋〉的上方和聲', '''上方註記：「下方是主旋律，上方是和聲。」歌詞片段意為「走到這裡，才有此刻」；保留原圖截取的音節位置。
人物：「若覺得七度的混濁感礙事，就用『硬朗』的配置。」R＝根音位置，5＝五度位置。
出處：〈栄光の架橋〉（可譯為〈通往榮耀的橋梁〉）；作詞、作曲：北川悠仁。''')
note(22,'M2-hamori-fix-cheat.svg','不動的副聲部','人物說明：「明明完全沒動，卻做了各式各樣的工作。」下方數字與向下箭頭依序表示主旋律下方四度、三度、二度、六度、五度。')
note(22,'m2-shell-aerosmith.svg','主旋律與副聲部','Key: D＝D 大調；Main＝主旋律，實心音符；Sub＝副聲部，空心音符。mi、re、so 分別是 Mi、Re、Sol 的相對唱名。')
note(23,'3-II_lt_tsuyoshi.svg','導音帶來的解決感','兩例都標示「解決感很強」，右例另外加上驚嘆號強調。')
note(23,'3-II_lt_compari.svg','解決感的比較','左側「解決感強し」＝解決感很強；右側「解決感そうでもない」＝解決感沒那麼強。')
note(23,'C3-augmented-2nd.svg','增二度','「増2度」＝增二度，箭頭標出圖中 F 到 G♯ 的音程。')
note(23,'M4-shell-lovelovelove.svg','〈LOVE LOVE LOVE〉的歌詞','圖中「つたえたいだけ」意為「只是想告訴你」，前方另保留前句末的「だ」。出處：〈LOVE LOVE LOVE〉；作詞：吉田美和；作曲：中村正人。原圖音節位置保留。')
note(23,'M3-A-minor-to-major.svg','四種 A 音階的比較','由上至下：A Natural Minor＝A 自然小音階；A Harmonic Minor＝A 和聲小音階；A Melodic Minor＝A 旋律小音階；A Major＝A 大音階。')
note(24,'M3-bluenote-scale.svg','藍調音音階','C blue note scale＝以 C 為中心的藍調音音階。')
note(24,'M3-blues-scale.svg','藍調音階','C blues scale＝C 藍調音階。')
note(24,'M3-blues-superimposed.svg','把小調五聲音階疊在大調和弦上','上方 C minor pentatonic scale＝C 小調五聲音階；下方 C major key chords＝C 大調的和弦；中間 superimposed over＝疊加在其上。')
note(24,'M3-bluenote-pitchbend.png','用彎音降低音高','橘字「ピッチを下げる操作（Pitchbend）」＝降低音高的操作（彎音）。黑色音符上的「ミ」＝Mi；藍色曲線顯示彎音變化。')
note(24,'M3-bluenote-position.svg','介於 Mi♭ 與 Mi 之間的音高','左端「ミ♭」＝Mi♭；右端「ミ」＝Mi。兩端間的箭頭、中央波浪及三角標記保留，表示圖中介於兩者之間的音高位置。')
note(25,'m1-st-ust-semitone-resolution.svg','半音移動的解決','「半音移動による解決」＝透過半音移動解決。圖中橘色箭頭為 Fa→Mi、Si→Do。')
note(25,'melo_enharmonic1.svg','上行的傾向','「上昇指向」＝向上移動的傾向；圖中箭頭由 G♯ 指向 A。')
note(26,'M3-wholetone_intervals.svg','全音音階中的音程','左側「増四度関係」＝增四度關係；右側「長三度関係」＝大三度關係。')
note(26,'M3-wholetone-G7.svg','G 全音音階','G Whole Tone Scale＝G 全音音階；下方 Gaug7 保留作為和弦代號。')
note(27,'3-III_churchmodes1.svg','前四種教會調式','由上至下：アイオニア旋法／Ionian Mode＝伊奧尼安調式；ドリア旋法／Dorian Mode＝多利安調式；フリジア旋法／Phrygian Mode＝弗里吉安調式；リディア旋法／Lydian Mode＝利底安調式。括號內另一種日文拼法與英文指同一調式。')
note(27,'3-III_churchmodes2.svg','後三種教會調式','由上至下：ミクソリディア旋法／Mixolydian Mode＝混合利底安調式；エオリア旋法／Aeolian Mode＝愛奧利安調式；ロクリア旋法／Locrian Mode＝洛克里安調式。括號內另一種日文拼法與英文指同一調式。')
note(27,'3-II_difference.svg','音階相同嗎','兩處「同じ音階では??」都表示「這不是同一個音階嗎？」用問號強調疑問。')
note(28,'3-III_dorian_and_minor.svg','多利安與小音階','上方 D dorian＝D 多利安調式；下方 D minor scale＝D 小音階。橘色箭頭連結兩者不同的第六音。')
note(28,'3-III_dorian_compare.svg','多利安、大小音階的比較','由上至下：D dorian＝D 多利安調式；D major scale＝D 大音階；D minor scale＝D 小音階。')
note(28,'3-III_dorian_minor.svg','以小和弦呈現多利安','D dorian＝D 多利安調式；Dm＝D 小和弦。')
note(28,'3-III_dorian_common_no.svg','不屬於原小調的和弦','橘字：「A 小調裡沒有這樣的和弦。」箭頭指向圖中加入升記號的 V△7。')
note(29,'3-mv3_maj_tetratone.svg','傾向性','兩處「傾性」都表示「傾向性」，沿橘色箭頭分別指向較低、較高的穩定音。')
note(29,'3-II_mixo_melody-gravity.svg','混合利底安的旋律傾向','「終止」＝終止；「弱傾性」＝弱傾向性。原圖將 B♭→C 標作終止，E 上方另標弱傾向性。')
note(29,'3-II_mixo_melody.svg','不同風格的旋律構成','左半「ロック風の構成」＝搖滾風格的構成；右半「ポップ風の構成」＝流行音樂風格的構成。')
note(29,'3-II_Cmixo_mediant.svg','與小音階的關鍵差別','「マイナースケールとの決定的な差別化要素」＝與小音階形成決定性區別的要素。箭頭指向圖中的 E。')
note(29,'3-II_mixo_compari.svg','中心音相同，音階不同','上方：G 混合利底安調式；下方：G 大音階。兩處人物都說：「我是領頭的！」箭頭指向各自的中心音 G。')
note(29,'3-II_Cmixo_compari.svg','C 大調、混合利底安與小調','由上至下：Cメジャー＝C 大調；Cミクソリディアン＝C 混合利底安調式；Cマイナー＝C 小調。')
note(30,'3-11_flow_phrygia.svg','弗里吉安調式','「フリジア旋法」＝弗里吉安調式。藍色箭頭從圖中 B♭ 指向 A。')
note(30,'3-11_flow_normal.svg','一般小音階','「通常の短音階」＝一般小音階。橘色箭頭由圖中 B 指向 C。')
note(30,'3-II_Ephry_compari.svg','E 弗里吉安與 E 小調','上方 E Phrygian＝E 弗里吉安調式；下方 E minor＝E 小調。雙向箭頭連結兩者不同的第二音 F 與 F♯。')
note(30,'M3-major-vs-phrygian-up.svg','上行時的全半音排列','「全」＝全音；「半」＝半音。由低到高，E 大音階的排列為：全、全、半、全、全、全、半。字母音名與箭頭保留。')
note(30,'M3-major-vs-phrygian-down.svg','下行時的全半音排列','「全」＝全音；「半」＝半音。圖中由高 E 往低 E，下行排列為：全、全、半、全、全、全、半；音列為 E、D、C、B、A、G、F、E。')


def main():
    decisions_path=ROOT/'_translations/localization-review-decisions.json'
    decisions=json.loads(decisions_path.read_text(encoding='utf-8'))
    manifest=[x for x in json.loads((ROOT/'_reports/melody-manifest.json').read_text(encoding='utf-8')) if 21<=x['unit']<=30]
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
        if p.is_file() and p.parent.name=='images' and 21<=int(p.parent.parent.name)<=30:
            rel=p.relative_to(ROOT).as_posix()
            inventory.append({'asset':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
                'status':'annotated' if rel in annotated else 'no_japanese_explanatory_text',
                'inspection':'visual_review; SVG text also inspected where available'})
    report={'section':'melody','units':list(range(21,31)),'updated_utc':now,'status':'completed',
        'asset_files_inspected':len(inventory),'annotations_added':sum(len(x['annotations']) for x in results),
        'limits':['獨立人工審校未完成。','未在 Obsidian 實際逐頁檢視。'],
        'units_detail':results,'inventory':inventory}
    writes['_translations/image-annotations/melody-21-30.json']=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
    for p,t in writes.items():(ROOT/p).write_text(t,encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k not in ['units_detail','inventory']},ensure_ascii=False))

if __name__=='__main__':main()
