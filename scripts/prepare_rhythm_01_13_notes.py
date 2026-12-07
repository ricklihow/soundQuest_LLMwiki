"""Captions for visually inspected rhythm images; keep syllable timing in originals."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
rows=[]
def add(n,s,t,b): rows.append([n,s,t,b])
D='Hihat／Hat：踩鈸；Snare：小鼓；Kick：大鼓。'
B='Bar／小節：小節；Beat／拍：拍。'
O='表拍／表：正拍；裏拍／裏：反拍。'
add(1,'r1-axis_pitch_rhythm.svg','音高與時間','縱軸：音高；橫軸：時間。')
add(1,'r1-drum-essentials.svg','鼓組的三個主要部分','Kick：大鼓；Snare：小鼓；Hi-hat：踩鈸。')
add(2,'R1-beat-grid-omoteura.svg','拍點格線的層次',B+O+'16 分割：十六等分。1/4 格線：四分音符格線；1/8 格線：八分音符格線；1/16 格線：十六分音符格線。'+D)
add(2,'r1-beat-omoteura-count.svg','正拍反拍與數拍',B+O+D+'Count／カウント：數拍。依序數「1、&、2、&、3、&、4、&」，& 是兩個數字之間的反拍。')
add(2,'r1-beat-notes.svg','音符長度的比例','假設四拍子的一個小節長度為［1］……全音符＝［1］；二分音符＝［1/2］；四分音符＝［1/4］；八分音符＝［1/8］。')
UI='畫面左下：力度（Velocity）、機率（Chance）、音色（Timbre）、壓力（Pressure）、增益（Gain）、聲像（Pan）。'
add(2,'r1-beats-grid-4th.png','音樂軟體的格線選擇',UI+'橘色箭頭指向右下方的 1/4 格線設定。琴鍵的 C1～C4 與小節拍點數字保留。')
add(2,'r1-beats-ruler.png','音樂軟體的拍點標尺',UI+'上方框線標示小節與拍的位置，例如 1.1、1.2、1.3、1.4，再接 2.1。數字本身保留原樣。')
add(2,'R1-bars_jp.svg','小節的範圍','括線「1 小節」：一個小節。每組依序包含第 1、2、3、4 拍。')
add(3,'R1-3ren-atonuki-rap.svg','三連音末格留空的口訣',B+'曲名〈100〉與〈做自己〉（ありのまま）。上列口訣「One、Ha-ne、Ha-ne、Ha-ne」；下列「あ・り・の・ま・ま」意為「原本的樣子／做自己」。日文發音與空格是節奏示範的一部分，保留逐格位置；每拍三等分，末格留空。')
for s,t in [('R1-16beat.svg','十六分音符節拍型'),('R1-bar_and_beat.svg','八分音符節拍型')]: add(3,s,t,B+D)
add(3,'R1-3ren-nakanuki.svg','三連音中間格留空',B+'三連：三連音；三連中抜き：三連音中間格留空。上列「タ・カ・タ」可念作「噠・咔・噠」；下列「タ・ッ・カ」可念作「噠・（空）・咔」。促音「ッ」所在的中間格不發聲，原圖口訣與格線對位保留。')
add(3,'R1-subdivision-triplet-fill.svg','三連音過門',B+D+'括線的 3 表示三連音分組。')
add(3,'R1-beat-grid-4th.svg','四分音符格線',B+D+'1/4 グリッド：四分音符格線。')
add(4,'R1-Stress-Strong.svg','小節的強拍','綠旗「強」：強拍，標在每個小節的第一拍。')
add(4,'R1-stresses-triple-meter.svg','三拍子的強弱','每小節依序：強、弱、弱。')
add(4,'R1-Stress-Medium-Weak.svg','四拍子的強弱','每小節依序：強、弱、中強、弱。中強：次強拍。')
add(4,'R1-strong-beat-pops.svg','流行歌曲的重音與歌詞',B+'三列依序為 Christell〈Dubidubidu〉的擬聲口訣、Ado〈吵死了〉（うっせぇわ）、ano〈才不給你笑容〉（スマイルあげない）。\n第二列歌詞：吵死了、吵死了、吵死了啦。第三列：才不給你笑容呢。第一列是無實義的擬聲唱詞，保留發音與格線對位。\n作詞標示：〈吵死了〉syudou；〈才不給你笑容〉ケンモチヒデフミ（Kenmochi Hidefumi）、あの（ano）。')
add(5,'R1-onbeat-offbeat-2_ja.svg','一拍內的 On 與 Off',B+D+'On／Off：在拍點上／拍點之間。每個四分音符拍再分成 On、Off 兩格。')
add(5,'R1-backbeat-grid-4th.svg','反拍重音的四分音符格線',B+'Snare：小鼓；Kick：大鼓。1/4 グリッド：四分音符格線。')
add(5,'R1-onbeat-offbeat-1_ja.svg','四拍層次的 On 與 Off',B+D+'On／Off：在主要拍點上／主要拍點之間。本圖以第 1、3 拍為 On，第 2、4 拍為 Off。')
for s,t in [('R1-omoteac.svg','正拍上的重音'),('R1-uraac.svg','反拍上的重音')]: add(5,s,t,B+O+D)
add(6,'R1-synco-gunjo.svg','〈群青〉的歌詞與切分',B+'YOASOBI〈群青〉，作詞：Ayase。兩列接續的歌詞：依照自己的感受描繪，用自己選擇的顏色。接著只顯示「想睡的……」這個起句片段，後句未完整；原圖各字發音與節奏位置保留。')
add(6,'r1-synco-16th-uptownfunk-build.svg','〈Uptown Funk〉人聲的切分',B+'Vocal：人聲。歌詞片段：都會放克就要獻給你；週六晚上，我們就在現場。演出標示：Mark Ronson〈Uptown Funk〉，Bruno Mars 客串演唱。保留英語歌詞拆音與逐格位置。')
add(6,'r1-synco-16th-uptownfunk.svg','〈Uptown Funk〉的聲部',B+'Guitar：吉他；Clap：拍手；Voice：人聲。演出標示：Mark Ronson〈Uptown Funk〉，Bruno Mars 客串演唱。')
add(6,'R1-synco-42.svg','〈42〉的切分圖',B+D+'演出標示：Coldplay〈42〉。')
add(6,'r1-synco-16th-pacific.svg','〈Pacific State〉的切分圖',B+'Hat：踩鈸；Clap：拍手；Kick：大鼓。圖例中雙菱形：開放踩鈸。演出標示：808 State〈Pacific State〉。')
add(6,'r1-syncopation-robinson.svg','〈Robinson〉的吉他切分','下方標示：Spitz〈Robinson〉（1995）；作曲：草野正宗；吉他：三輪徹也。箭頭所指的音符與鋼琴捲軸格線保留。')
add(6,'r1-synco-16th-supernova.svg','〈Supernova〉的人聲切分',B+D+'Vocal：人聲。可見歌詞是 Supernova 與 hyperstellar 的拆音片段，以及「停不下來」；未把裁切的片段補成完整歌詞。演出：aespa〈Supernova〉；作詞：Kenzie。保留英語拆音與逐格位置。')
add(6,'R1-synco-memory.svg','依記憶解讀節奏',B+D+'人物：「循著累積的記憶，在腦中解讀節奏的結構！」')
add(6,'R1-synco-immigrant.svg','〈Immigrant Song〉的切分圖',B+D+'Led Zeppelin〈Immigrant Song〉：齊柏林飛船〈移民之歌〉。歌名為中文意譯。')
add(6,'r1-synco-music.svg','〈Music〉的切分圖',B+'Hat：踩鈸；Kick：大鼓；Synth：合成器。演出標示：魚韻（サカナクション）〈Music〉（ミュージック，音樂）。')
for s in ['R1-333322.svg','R1-clave-bossa32.svg','R1-clave-23.svg','R1-tresillo.svg','R1-333322-structure.svg','R1-clave-bossa23.svg','R1-clave-32-doubled.svg','R1-clave-23-doubled.svg','R1-clave-jersey.svg','R1-tresillo-doubled.svg','R1-clave-32.svg','R1-tresillo-332.svg']:
 add(7,s,'Clave 節奏圖的欄位',B+'Claves：響棒。括線、數字及發聲位置保留原圖。')
add(7,'R1-clave-bossa23-doubled-snare.svg','倍速 Clave 與鼓組',B+'Claves：響棒；Snare：小鼓；Kick：大鼓。')
add(7,'R1-clave-matome.svg','Clave 類型總表',B+'上組：3–2；下組：2–3。Son Clave：頌樂 Clave；Bossa Clave：巴薩諾瓦 Clave；Tresillo：Tresillo 三擊節奏型；Jersey Club：澤西俱樂部節奏型。名稱保留原文方便與正文對照，發聲位置不變。')
for s,t in [('R1-shuffle0.svg','等分的節奏'),('R1-halfshuffle1.svg','Half-time Shuffle'),('R1-shuffle1.svg','Shuffle 節奏'),('R1-halfshuffle2.svg','Half-time Shuffle 的小節')]:
 add(9,s,t,B+D+'圖下比例 1:1 表示等長；2:1 表示長短為二比一；以原圖各自標示為準。')
add(9,'R1-swing-kitsui.svg','Ride 鈸的 Swing',B+'Ride：疊音鈸（Ride 鈸）。')
add(10,'R1-8bunno6.svg','六八拍的兩層框架',B+D+'拍の枠 1：第一層拍框架（每小節兩拍）；拍の枠 2：第二層框架（每拍三等分）。強弱依序：強、弱、弱、中強、弱、弱；原圖「中」表示中強。')
add(10,'R1-8bunno6_1.svg','六八拍的強弱',B+D+'強弱：強、弱，對應每小節的兩個大拍。')
add(10,'R1-8bunno6_2.svg','改以三拍分組',B+D+'各小節強弱依序：強、弱、弱。')
add(10,'R1-kyoujaku.svg','強弱與正反拍的不同層次',B+D+O+'強弱依序：強、弱、中強、弱；原圖「中」表示中強。')
add(11,'R2-2_4tasu2.svg','加法拍號','以四拍子為基礎，再增加兩拍。')
add(11,'R2-2_compari2.svg','四四拍與二二拍的數法','上列四四拍：「一、二、三、四」。下列二二拍：把「一——、二——」拉長來數。保留原圖長音與音符的對應位置。')
add(11,'R2-2_22.svg','二二拍拍號的意義','分子 2：兩個為一組。分母 2：以二分音符為基準。')
add(11,'R2-2_bunsu_meanings.svg','四四拍與六八拍拍號的意義','上：四個為一組，以四分音符為基準。下：六個為一組，以八分音符為基準。')
add(12,'R2-polyrhythm-43.svg','鼓與吉他的複節奏',B+'ドラム：鼓；ギター：吉他。')
add(12,'R2-polyrhythm-thelahun.svg','兩把吉他的節奏分組','小節：小節；ギター 1：吉他 1；ギター 2：吉他 2。每列的分割與末端箭頭保留原樣。')
add(12,'R2-polyrhythm-bolero.svg','〈波麗露〉的兩個聲部',B+'フルート：長笛；スネア：小鼓。長笛「タ——／タ・ラ」可念作「噠——／噠・啦」；小鼓「タッッ／タカタ」可念作「噠（空）（空）／噠・咔・噠」。這些是擬聲節奏口訣，沒有詞義；保留原圖逐格長度與發音位置。')
add(12,'R2-polyrhythm-43-86.svg','三四拍與六八拍的對照','小節：小節；カウント：數拍。上列：三四拍；下列：六八拍。兩列使用不同的擬聲口訣，上列以兩格為一組，下列以三格為一組；擬聲詞沒有獨立詞義，原圖逐格發音與空格保留。ズ可念「茲」、ン／ッ為收音或空格、チャ為「恰」、タ為「噠」、カ為「咔」。')
add(13,'R2-10cells_3322.svg','五拍子的十格重音',B+O+'アクセント：重音。下方分組為 3＋3＋2＋2。')
add(13,'R2_auftakt_sample.svg','弱起的範例','auftakt：弱起。各組英文依序為「讓我看看……」「它是免費的嗎……」「我喜愛……」。原圖最後一組尾字只顯示 gree…，句意未完整，未補成完整歌詞。框出的弱起音、字音位置與原圖符號保留。')
for s in ['R2-10cells.svg','R2-10cells_bad.svg']: add(13,s,'五拍子的節奏格線',B+O+D)

# Reuse only the same content-addressed filename across unit folders.
pool=list(rows)
inv=json.loads((R/'_reports/previews/rhythm/01-13-inventory.json').read_text(encoding='utf-8'))
for ns,assets in inv.items():
 n=int(ns)
 for asset in assets:
  name=Path(asset).name
  if any(x[0]==n and name.endswith(x[1]) for x in rows): continue
  match=next((x for x in pool if name.endswith(x[1])),None)
  if match: rows.append([n,*match[1:]])
assert not [(n,s) for n,s,*_ in rows if not any(a.endswith(s) for a in inv[str(n)])]
rows.sort(key=lambda x:(x[0],x[1]))
(R/'scripts/rhythm_01_13_notes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Prepared',len(rows),'caption rows')
