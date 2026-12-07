"""Transcribe and translate visually inspected diagram labels; prepare publication data."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[1]
rows=[]
def add(n,s,t,b):rows.append([n,s,t,b])
add(61,'c4-B-dim7-umeru.svg','未指定的音與演奏者的選擇','未指定的座位＝演奏者可能會自行決定，把音填進去。')
add(61,'c4-chordname-purpose.svg','和弦名稱的不同用途','左：彈奏和弦。『希望容易搜尋，也容易按。』\n右：即興獨奏。『希望能從名稱看出，應該怎麼演奏。』')
add(61,'c4-chord-encode-decode.svg','從分析到演奏','由左至右：音樂→「分析」→和弦名稱→「演奏」→音樂。')
add(61,'c4-chordname-include-melody.svg','是否把旋律算進和弦名稱','上方聲部：旋律；下方聲部：吉他。下方比較列：音樂整體／只有伴奏。兩列分別把旋律納入或排除後標記和弦。')
add(61,'c4-III5-empty.svg','省略三音留下的空位','「空位」。箭頭指向未由和弦名稱指定的三音位置。')
add(61,'c4-chordnames-precise-or-simple.svg','和弦名稱的精確與簡潔','上列：更精確；下列：更簡潔。各欄比較同一組聲響的兩種標記方式。')
add(61,'c4-c-flat13-omit5.svg','複雜和弦名稱的讀法','「C 降十三，省略五音……？」人物把 C(♭13, omit5) 的名稱念出來。')
add(61,'c1-music-to-chordname.svg','音樂轉成和弦名稱時的資訊量','左：音樂。『正在發聲的音樂本身；時間與聲音的資料；資訊量非常龐大。』\n中間箭頭：語言化。\n右：和弦名稱。『簡單寫下來的描述；文字資料；資訊量較少。』')
add(61,'key-f-or-e-sharp.svg','同一琴鍵的不同音名','F，或 E♯。')
add(61,'c4-III5-forbidden.svg','把未指定改成禁止','「禁止入座」。叉號表示這個音的位置被明確排除；與前圖的「空位」不同。')
add(62,'ttj-scale_choices.svg','即興時的音階選擇','由左順時針：Melodic（旋律小音階系）、Harmonic（和聲小音階系）、Wholetone（全音音階）、Altered（變化音階）。CT：和弦音；NCT：非和弦音。')
add(62,'ttj-scale_choices_compose.svg','作曲時對不同用音的稱呼','左：最常用的那一種。上：旋律要用 Si 時的那一種。右：小調色彩較強的那一種。CT：和弦音；NCT：非和弦音。')
add(62,'jazzology.jpg','書封文字：Jazzology','Jazzology：爵士樂學。副標：供所有音樂人使用的爵士樂理百科全書。作者：Robert Rawlins、Nor Eddine Bahha。出版社：Hal Leonard。此處書名為中文意譯。')
add(62,'the-jazz-theory.jpg','書封文字：The Jazz Theory Book','The Jazz Theory Book：爵士樂理教本。作者：Mark Levine。下方文字：〈The Jazz Piano Book〉（爵士鋼琴教本）的作者。出版社：Sher Music Co.。書名為中文意譯。')
add(62,'chord-daizen.jpg','書封文字：和弦理論大全','日文書名與英文副標均為「和弦理論大全」之意。作者：清水響。出版社：Rittor Music。')
add(62,'chord-scale-theory.jpg','書封文字：The Chord Scale Theory & Jazz Harmony','書名意譯：和弦音階理論與爵士和聲。作者：Barrie Nettles、Richard Graf。出版社標誌：Advance Music。')
add(62,'the-berklee-book.jpg','書封文字：The Berklee Book of Jazz Harmony','書名意譯：伯克利爵士和聲教本。作者：Joe Mulholland、Tom Hojnacki。上方分類：和聲／爵士；附音訊資源。出版社：Berklee Press。')
add(63,'ttj-parallelminor-function.svg','同主音小調的功能縮寫','TM：小調主功能；SDM：小調下屬功能。依圖由左至右：I−7＝TM、IIø＝SDM、♭IIIΔ＝TM、IV−7＝SDM、V−7＝？、♭VIΔ＝SDM、♭VII7＝SDM。問號保留原圖對 V−7 的標記。')
add(63,'ttj-chordsymbol.svg','爵士和弦符號對照','由上而下：無附加符號＝大三和弦；−＝小三和弦；Δ＝大七和弦；−7＝小七和弦；7＝屬七和弦；−Δ＝小大七和弦；ø＝半減七和弦；o＝減七和弦。')
add(63,'ttj-jazz_concept.svg','一般理論與爵士理論的觀點','左：一般理論的認知。三音是決定和弦性質的要素，七音視為附加物。\n右：爵士理論的認知。三音與七音都是決定和弦性質的要素。原圖以藍色括線標示決定要素，以橘色括線標示附加物。')
add(64,'ttj-ii-V-I-motion.svg','ii–V–I 的局部進行','ii–V–I motion（key: F）：F 調的 ii–V–I 進行。全段仍以左側標示的 C 調為分析背景。')
add(64,'ttj-V-I-motion.svg','V–I 的局部進行','V–I motion（key: F）：F 調的 V–I 進行。')
add(64,'ttj-VI7-itabasami.svg','被夾在大小調之間的 VI7','左上：『大哥！讓小弟我跟著你吧！讓他們看看 D 大調的骨氣！』\n中上：『喔、喔……』\n右下心聲：『今天本來是打算以 D 小調的身分來的啊……不過既然小弟都這麼說了，也只好走 D 大調了吧。』\nii–V motion（key: D）：D 調的 ii–V 進行。')
add(66,'ttj-mi-me.svg','Mi 降低的和弦','標題：Mi 加上降記號的和弦。圖例：實心音符＝和弦音；空心音符＝延伸音。')
add(66,'ttj-mi-te.svg','Si 降低的和弦','標題：Si 加上降記號的和弦。圖例：實心音符＝和弦音；空心音符＝延伸音。')
add(66,'ttj-mi-le.svg','La 降低的和弦','標題：La 加上降記號的和弦。圖例：實心音符＝和弦音；空心音符＝延伸音。')
add(66,'ttj-mi-2flats.svg','兩個音降低的和弦','上方三組標題由左至右：Mi、Si 加降記號；Mi、La 加降記號；Si、La 加降記號。實心音符＝和弦音；空心音符＝延伸音。')
add(66,'ttj-mi-Lydian.svg','C 利底亞調式','C Lydian Scale：C 利底亞調式音階。')
add(66,'ttj-mi-phrygian.svg','C 弗里吉安調式','C Phrygian Scale：C 弗里吉安調式音階。')
add(66,'M3-major-gypsy.svg','改變音階成員後的名稱','上：C Major，C 大音階。下：C ?????，C 的某種尚未命名音階；問號為原圖刻意留待辨識的名稱。')
add(66,'ttj-mi-IIb.svg','借用和弦前後的音階','前後的 C Major Scale：C 大音階。中間 C ???：名稱暫時留白的 C 音階，問號保留原圖。')
add(66,'ttj-mi-neapolitan-minor.svg','C 拿坡里小音階','C Neapolitan Minor Scale：C 拿坡里小音階。')
add(66,'ttj-taikei-upgrade.svg','逐步擴充理論體系','由左至右：較狹窄的體系→較廣的體系→更廣的體系……\n三個人物的對話由左至右：『看不懂。』『稍微懂了。』『懂得更多了。』')
add(66,'ttj-mi-mirasi-flat.svg','名稱尚未揭示的音階','C ??? Scale：名稱尚未揭示的 C 音階；問號保留原圖。')
add(66,'ttj-mi-Fis.svg','和弦進行中的音階變換','由左至右：C ????（尚未揭示名稱的 C 音階）→C major（C 大音階）→C Melodic Minor（C 旋律小音階）。')
add(66,'math_evolve.svg','數學符號的擴充','圖中由簡單運算逐步擴充至較複雜的數學記號。km/h：公里／小時；其餘公式與運算符號保留原樣。')
add(67,'ttj-tension-VI7-choice-9th.svg','VI7 的九度音選擇','左：忠於原調。右：暫時轉調的感覺較強。')
add(67,'ttj-tension-2nd-dominants.svg','副屬和弦的延伸音圖例','黑色實心音符：和弦音；黑色空心音符：延伸音；橘色空心音符：九度延伸音（約等於抵銷變位）。')
add(67,'ttj-tension-2nd-dominants-major-minor.svg','副屬和弦的大小調傾向','左：大調系（V7、I7、II7）；右：小調系（III7、VI7、VII7）。')
add(67,'ttj-tension-subV.svg','替代屬和弦的延伸音圖例','實心音符：和弦音；空心音符：延伸音。')
add(67,'ttj-tension-VI7-choice-13th.svg','VI7 的十三度音選擇','左：忠於原調，也忠於 II−7。右：讓人聯想到以 II 為主音的大調。原圖的 II？保留不確定標記。')
add(68,'M3-approach-note.svg','趨近音的標記','星號標示趨近音；箭頭指向它所趨近的目標音。')
add(69,'ttj-no-side-stepping.png','沒有側移的旋律','No Stepping：沒有側移。虛線框指出比較的旋律範圍。')
add(69,'ttj-yes-side-stepping.png','加入側移的旋律','Side Stepping!：加入側移！黃色虛線框指出側移的旋律範圍。')
add(69,'ttj-momentsnotice.svg','和弦進行中的側移','Side Stepping!：側移！橘色括線標出的 E 調 ii–V，接到 E♭ 調的 ii–V–I。')
add(72,'ttj-genus-to-mode.svg','從音列到調式','左：沒有中心、模糊的一串音。右：具有中心、有組織的一串音＝調式。W：全音；H：半音。右圖以 Re 為第一音級 i，其餘依序標示 ii～vii。')
add(72,'ttj-mode-in-use.svg','使用調式概念的音樂體系','左上：古希臘音樂；右上：非西方的民族音樂；左下：中世紀的葛利果聖歌；右下：和弦音階理論。')
add(72,'ttj-churchmodes1.svg','教會調式一至四','由上至下：C Ionian Scale，C 伊奧尼安調式；D Dorian Scale，D 多利安調式；E Phrygian Scale，E 弗里吉安調式；F Lydian Scale，F 利底亞調式。')
add(72,'ttj-churchmodes2.svg','教會調式五至七','由上至下：G Mixolydian Scale，G 混合利底亞調式；A Aeolian Scale，A 愛奧利安調式；B Locrian Scale，B 洛克里安調式。')
add(72,'ttj_parent_child.svg','母音階與七個調式','上：C 大調「母音階」。下方由左至右：C 伊奧尼安、D 多利安、E 弗里吉安、F 利底亞、G 混合利底亞、A 愛奧利安、B 洛克里安調式。\n圖例：黑色＝和弦音；綠色＝延伸音；紅色三角標記的音＝避用音。')
add(72,'ttj-mi-Fis-answer.svg','音階名稱揭曉','由左至右：C Lydian：C 利底亞調式；C major：C 大音階；C Melodic Minor：C 旋律小音階。')
add(72,'ttj-scale_choices_compose_jazzed.svg','把用音選擇換成調式名稱','左：E♭ Lydian，E♭ 利底亞調式，取代畫線的「最常用的那一種」。\n上：E♭ Lydian Augmented，E♭ 增五度利底亞調式，取代「旋律要用 Si 時的那一種」。\n右：E♭ Ionian，E♭ 伊奧尼安調式，取代「小調色彩較強的那一種」。CT＝和弦音；NCT＝非和弦音。')
add(72,'ttj-chord-scale-unity.svg','和弦與音階的互相轉換','左 Chord：和弦；右 Scale：音階。A dorian scale：A 多利安調式音階。雙向箭頭表示把同一組音垂直堆疊或水平排列。')
add(72,'ttj-2-5-1-pms.svg','共用的母音階','C Major Scale：C 大音階。下方長箭頭涵蓋整個 ii–V–I 進行。')
add(73,'ttj-chordscale-majorkey.svg','大音階衍生的調式總表','標題：由大音階衍生的調式。由上而下：IV 利底亞、I 伊奧尼安、V 混合利底亞、II 多利安、VI 愛奧利安、III 弗里吉安、VII 洛克里安。\n右側和弦分類由上而下：大七、屬七、小七、半減七和弦。Light：明亮；Dark：陰暗。')
add(73,'2-6_three.svg','三個主要和弦與代理和弦','左：三個主要和弦（I、IV、V）；右：代理和弦（VIm、IIm、IIIm）。')
add(73,'melo_4thshell_interval.svg','四度音殼的音程','P4：完全四度；+4：增四度。橘色標示 IV 和弦的增四度。')
add(73,'ttj-chordscale-input.svg','把調式記進腦中','左上 Ionian：伊奧尼安；中央 Dorian：多利安；右上 Phrygian：弗里吉安。Input!：記進腦中！')
# Individual mode panels: every heading and parent-scale subtitle is translated.
panels={
72:[('ttj-chordscale-ionian.svg','C 伊奧尼安調式','C 大音階，第 I 調式')],
73:[('ttj-chordscale-mixolydian.svg','G 混合利底亞調式','C 大音階，第 V 調式'),('ttj-chordscale-aeolian.svg','A 愛奧利安調式','C 大音階，第 VI 調式'),('ttj-chordscale-phrygian.svg','E 弗里吉安調式','C 大音階，第 III 調式'),('ttj-chordscale-dorian.svg','D 多利安調式','C 大音階，第 II 調式'),('ttj-chordscale-locrian.svg','B 洛克里安調式','C 大音階，第 VII 調式'),('ttj-chordscale-lydian.svg','F 利底亞調式','C 大音階，第 IV 調式')],
74:[('cst-Dmixo.svg','D 混合利底亞調式','G 大音階，第 V 調式'),('cst-ionian-s5.svg','C 升五級伊奧尼安調式',None),('cst-Eaeolian.svg','E 愛奧利安調式','G 大音階，第 VI 調式'),('cst-Emixo.svg','E 混合利底亞調式','A 大音階，第 V 調式'),('cst-BbLyd.svg','B♭ 利底亞調式','F 大音階，第 IV 調式'),('cst-Cmixo.svg','C 混合利底亞調式','F 大音階，第 V 調式'),('ttj-chordscale-ionian-6th.svg','C 伊奧尼安調式（六和弦）','C 大音階，第 I 調式'),('ttj-chordscale-ionian-sus4.svg','C 混合利底亞調式（掛留四音）','F 大音階，第 V 調式')],
75:[('cst-mm1.svg','C 旋律小音階','C 旋律小音階，第 I 調式'),('cst-mm2.svg','D 降二級多利安調式','C 旋律小音階，第 II 調式'),('cst-mm3.svg','E♭ 升五級利底亞調式','C 旋律小音階，第 III 調式'),('cst-mm4.svg','F 降七級利底亞調式','C 旋律小音階，第 IV 調式'),('cst-mm5.svg','G 降六級混合利底亞調式','C 旋律小音階，第 V 調式'),('cst-mm6.svg','A 降五級愛奧利安調式','C 旋律小音階，第 VI 調式'),('cst-mm7.svg','B 超洛克里安調式','C 旋律小音階，第 VII 調式')],
76:[('cst-hm1.svg','C 和聲小音階','C 和聲小音階，第 I 調式'),('cst-hm2.svg','D 本位六級洛克里安調式','C 和聲小音階，第 II 調式'),('cst-hm3.svg','E♭ 升五級伊奧尼安調式','C 和聲小音階，第 III 調式'),('cst-hm4.svg','F 升四級多利安調式','C 和聲小音階，第 IV 調式'),('cst-hm5.svg','G 弗里吉安屬音階','C 和聲小音階，第 V 調式'),('cst-hm6.svg','A♭ 升二級利底亞調式','C 和聲小音階，第 VI 調式'),('cst-hm7.svg','B 變化超洛克里安調式','C 和聲小音階，第 VII 調式')],
77:[('cst-dim.svg','C 減音階',None),('cst-Cis-diatonic-dim.svg','C♯ 調內減音階',None),('cst-A7-forCisDim.svg','A 弗里吉安屬音階（±9）',None),('cst-domi-dim.svg','C 屬減音階',None),('cst-domi-dim-7.svg','C 屬減音階（用於屬七和弦）',None)],
78:[('cst-gypsymaj.svg','C 阿拉伯音階','C 阿拉伯音階，第 I 調式'),('cst-hmaj1.svg','C 和聲大音階','C 和聲大音階，第 I 調式'),('cst-wholetone.svg','C 全音音階',None),('cst-altereddominant.svg','C 變化屬音階',None)]}
for n,ps in panels.items():
 for suffix,title,parent in ps:add(n,suffix,'音階標題：'+title,title+'。'+('副標：'+parent+'。' if parent else ''))
add(74,'ttj_two-five-with-scale.svg','各和弦採用的調式','八個和弦上方由左至右交替標示：多利安、混合利底亞、多利安、混合利底亞、多利安、混合利底亞、多利安、混合利底亞。')
add(74,'cst-D7-prog.svg','進行中的調式縮寫','Ion＝伊奧尼安；Aeo＝愛奧利安；Mixo＝混合利底亞。D7 下方的問號為待辨識的調式。')
add(74,'cst-Ewhat.svg','待辨識的 E 音階','上方 E ?????：名稱暫未揭示的 E 音階。副標「?? 大音階－第 ?? 調式」中的問號保留原圖。')
add(75,'cst-mm-parent.svg','旋律小音階的母體與子代','C Melodic Minor "Parent" Scale：C 旋律小「母音階」。下方七個音名後的問號為待辨識的調式名稱，保留原圖。')
add(75,'cst-major-minor-relationship.svg','大、小音階的關係','由上而下：大音階；第二層由左至右為混合利底亞、和聲大音階、旋律小音階；第三層為降六級混合利底亞、多利安、和聲小音階；最下方為自然小音階。')
add(75,'cst-layer-a-p-l.svg','降低音級後的調式關係','由上而下：Aeolian＝愛奧利安；Phrygian＝弗里吉安；Locrian＝洛克里安。')
add(75,'cst-layer-a-p-a-l.svg','愛奧利安與相鄰調式','上方 Aeolian：愛奧利安；中間左側 Phrygian：弗里吉安；右側 Aeolian ♭5 / Locrian ♮2：降五級愛奧利安／本位二級洛克里安；下方 Locrian：洛克里安。')
add(75,'cst-lydaug-suploc.svg','升降一個音後的調式','左上 Lydian Augmented：增五度利底亞；左下 Lydian：利底亞。右上 Locrian：洛克里安；右下 Super Locrian：超洛克里安。')
add(75,'cst-natural-minor.svg','自然小音階的母體與子代','上方：A 自然小「母音階」。下方由左至右：A 愛奧利安、B 洛克里安、C 伊奧尼安、D 多利安、E 弗里吉安、F 利底亞、G 混合利底亞。\n圖例：黑色＝和弦音；綠色＝延伸音；紅色三角標記的音＝避用音。')
add(75,'cst-melodicminor-modes.svg','旋律小音階的七調式總表','標題：由旋律小音階（上行型）衍生的調式。由上而下：III 增五度利底亞；IV 利底亞屬音階；V 降六級混合利底亞；I 旋律小音階；II 降二級多利安；VI 降五級愛奧利安；VII 超洛克里安。\n右側分類由上而下：增大七、屬七、小大七、小七、半減七和弦。Light：明亮；Dark：陰暗。')
add(76,'cst-phrygian-dominant.svg','弗里吉安與弗里吉安屬音階','上：E Phrygian，E 弗里吉安調式；下：E Phrygian Dominant，E 弗里吉安屬音階。')
add(76,'cst-hm-parent.svg','和聲小音階的母體與子代','C Harmonic Minor "Parent" Scale：C 和聲小「母音階」。下方七個音名後的問號為待辨識的調式名稱，保留原圖。')
add(76,'cst-loc-loc-loc.svg','洛克里安系列的變化','由上至下：B 洛克里安→B 超洛克里安→B 變化超洛克里安。')
add(76,'cst-harmonic-minor-modes.svg','和聲小音階的七調式總表','標題：由和聲小音階衍生的調式。由上而下：III 增五度伊奧尼安；VI 升二級利底亞；V 弗里吉安屬音階；I 和聲小音階；IV 升四級多利安；II 本位六級洛克里安；VII 變化超洛克里安。\n右側分類由上而下：增大七、大七、屬七、小大七、小七、半減七、減七和弦。Light：明亮；Dark：陰暗。')
add(77,'cst-keys-dim0.svg','減七和弦的琴鍵圖','Diminished Seventh：減七和弦。')
add(78,'cst-keys-superloc.svg','超洛克里安的琴鍵圖','E Super Locrian：E 超洛克里安調式。')
add(78,'cst-keys-altered.svg','變化屬音階的琴鍵圖','E Altered Dominant：E 變化屬音階。')
add(79,'cst-A7-what.svg','A7 對應音階的待答名稱','A ??????：名稱暫時留白的 A 音階。問號為原圖的提問；和弦標示含 9、−13。')
add(79,'cst-A7-what2.svg','改用降九度後的待答名稱','A ??????：名稱暫時留白的 A 音階。問號保留原圖；和弦標示改為 −9、−13。')
add(79,'modetree-A7what-1.svg','沿著和弦性質尋找音階','maj＝大三和弦；min＝小三和弦；dim＝減三和弦；−M7＝小大七和弦；M7＝大七和弦。箭頭沿大三和弦方向，再走向小七音。')
add(79,'modetree-A7-found.svg','找到降六級混合利底亞','Mixolydian：混合利底亞；Mixolydian ♭6：降六級混合利底亞。右側縮寫 Mixo＝混合利底亞，Phry.＝弗里吉安。MM-V：旋律小音階第 V 調式。')
add(79,'cst-A7-phrydomi.svg','沿調式樹改變九度音','上：Mixolydian ♭6，降六級混合利底亞（MM-V，旋律小音階第 V 調式）。\n下：Phrygian Dominant（HMP5b），弗里吉安屬音階（HM-V，和聲小音階第 V 調式）。\n右側 Mixo＝混合利底亞；Phry.＝弗里吉安。圖中路徑把 9 改為 −9，保留 −13。')
add(79,'cst-A7-phrydomi-direct.svg','直接比較兩個調式','上：降六級混合利底亞，旋律小音階第 V 調式。下：弗里吉安屬音階（HMP5b），和聲小音階第 V 調式。箭頭直接把九度延伸音 9 改為 −9。')
add(80,'ttj-modalinterchange-lydian.svg','這次替換的音階','由左至右：C Lydian Scale，C 利底亞調式；C Major Scale，C 大音階；C Melodic Minor Scale，C 旋律小音階。')
add(80,'cst-mi-modaltonic.svg','以各和弦根音命名的調式','由左至右：F♯ Locrian，F♯ 洛克里安；F Lydian，F 利底亞；E Phrygian，E 弗里吉安；E♭ Lydian Aug.，E♭ 增五度利底亞。')
add(80,'modmap-minor7th.svg','小七和弦區域的調式名稱','由左上至右上：Dorian ♯4，升四級多利安；Dorian，多利安。中左：Dorian ♭2，降二級多利安；中右：Aeolian，愛奧利安；左下：Phrygian，弗里吉安。\n來源標記 HM＝和聲小音階、MJ＝大音階、MM＝旋律小音階；後方數字是該母音階的調式序號。')
add(80,'cst-mi-aeolian-to-flat5.svg','愛奧利安轉至降五級愛奧利安','上：Aeolian，愛奧利安（MJ-6，大音階第 VI 調式）。下：Aeolian ♭5 / Locrian ♮2，降五級愛奧利安／本位二級洛克里安（MM-6，旋律小音階第 VI 調式）。')
add(80,'cst-mi-aeolian-to-hmin.svg','從半減區域轉到小大七區域','由上而下：Harmonic Minor，和聲小音階（HM-1）；Aeolian，愛奧利安（MJ-6）；Aeolian ♭5 / Locrian ♮2，降五級愛奧利安／本位二級洛克里安（MM-6）。箭頭先由愛奧利安往降五級愛奧利安，再往和聲小音階。')
add(80,'cst-funk-kouho.svg','屬七音階候選的取捨','上方 Lydian Dominant：利底亞屬音階（MM-4，旋律小音階第 IV 調式）。被劃掉的兩個選項旁分別寫著：「太普通了」與「13 音互相衝突」。')

# Complete vocabulary for the large tree and map, including all mode headings.
vocab='Lydian ♯2＝升二級利底亞；Lydian Augmented／Lydian ♯5＝增五度利底亞／升五級利底亞；Ionian Augmented／Ionian ♯5＝增五度伊奧尼安／升五級伊奧尼安；Lydian＝利底亞；Ionian＝伊奧尼安；Harmonic Major＝和聲大音階；Arabic＝阿拉伯音階；Lydian Dominant＝利底亞屬音階；Mixolydian＝混合利底亞；Mixolydian ♭6＝降六級混合利底亞；Phrygian Dominant（HMP5b）＝弗里吉安屬音階；Altered Dominant＝變化屬音階；Dominant Diminished＝屬減音階；Wholetone＝全音音階；Melodic Minor＝旋律小音階；Harmonic Minor＝和聲小音階；Dorian ♯4＝升四級多利安；Dorian＝多利安；Dorian ♭2＝降二級多利安；Aeolian＝愛奧利安；Phrygian＝弗里吉安；Aeolian ♭5 / Locrian ♮2＝降五級愛奧利安／本位二級洛克里安；Locrian ♮6＝本位六級洛克里安；Locrian＝洛克里安；Super Locrian＝超洛克里安；Diminished＝減音階；Altered Super Locrian＝變化超洛克里安。'
legend='Qualities：音程性質。Perfect＝完全；Major＝大；Minor＝小；Augmented＝增；Diminished＝減。符號與音程數字保留原圖。'
origins='來源縮寫：MJ（樹圖作 M）＝大音階；MM＝旋律小音階；HM＝和聲小音階；HMJ＝和聲大音階；AR＝阿拉伯音階；WT＝全音音階；AL／ALT＝變化屬音階；DD＝屬減音階；DM＝減音階。後方羅馬數字或數字為母音階中的調式序號。'
add(79,'modemap.svg','調式地圖：全部名稱與圖例','Mode Map：調式地圖。副標：二十七種主要調式之間的關係。\n'+vocab+'\n'+legend+'\n'+origins+'\nDominant Diminished (as dim)：把屬減音階用於減和弦。右上羅盤上方 ♯、下方 ♭ 表示升、降方向。頁尾：第 1 修訂版，Yuta Yoshimatsu 製作。')
add(79,'modetree.svg','調式樹：全部名稱與圖例','Mode Tree：調式樹。副標：二十七種主要調式的分支圖。\n和弦家族（Family）：Augmented M7＝增大七；Major Seventh＝大七；Dominant Seventh＝屬七；Augmented Seventh＝增七；Minor M7＝小大七；Minor Seventh＝小七；Half Diminished＝半減七；Diminished Seventh＝減七。\n'+vocab+'\n'+legend+'\n'+origins+'\n樹根及枝幹縮寫：maj＝大三和弦；min＝小三和弦；dim＝減三和弦；Ion＝伊奧尼安；Lyd＝利底亞；Mixo＝混合利底亞；Phry＝弗里吉安；Loc＝洛克里安；Alt＝變化屬音階。Dominant Diminished (as dim)：把屬減音階用於減和弦。頁尾：第 1 修訂版，Yuta Yoshimatsu 製作。')

# Reuse a checked caption only for the same content-addressed image filename.
pool=list(rows)
for p in sorted((R/'scripts').glob('chord_*_notes.json')):
 if p.name=='chord_61_80_notes.json':continue
 pool.extend(json.loads(p.read_text(encoding='utf-8')))
inv=json.loads((R/'_reports/previews/chord/61-80-inventory.json').read_text(encoding='utf-8'))
for ns,assets in inv.items():
 n=int(ns)
 for asset in assets:
  name=Path(asset).name
  if any(x[0]==n and name.endswith(x[1]) for x in rows):continue
  match=next((x for x in pool if name.endswith(x[1])),None)
  if match:rows.append([n,*match[1:]])
rows.sort(key=lambda x:(x[0],x[1]))
(R/'scripts/chord_61_80_notes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Prepared',len(rows),'caption rows')
