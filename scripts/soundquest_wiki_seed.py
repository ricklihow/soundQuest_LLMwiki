"""Authored synthesis for the first SoundQuest wiki compilation.

Source IDs use global chord unit IDs, not chapter-local numbers.
"""
PAGES=[]
def page(kind,slug,title,sources,text,related=()):
 PAGES.append(dict(kind=kind,slug=slug,title=title,sources=sources,text=text,related=list(related)))

page('concepts','interval','音程與度數',['prerequisite-08','chord-31'],'''音程描述兩個音之間的距離。音名所跨的級數與實際半音距離必須一起看，才足以區分大、小、完全、增、減等音程。

分析時先問「相對於什麼音」：相對調性中心、和弦根音或另一聲部，得到的度數資訊不同。不要把某個固定半音數當成所有情況下唯一的音程拼寫。

實作：選兩個音，同時寫出音名、音程名稱與半音距離；再用等音改寫觀察名稱是否改變。這個練習是 wiki 的學習建議。''',['scale','kernel','shell','polysemy'])
page('concepts','scale','音階與音階構造',['prerequisite-03','prerequisite-05','prerequisite-06','melody-23','melody-27'],'''音階以一組有組織的音與音程排列描述用音材料。全音、半音的排列是比較大小音階及調式的入口；只列出琴鍵位置，仍不足以交代中心音與音的角色。

小音階需要分辨自然、和聲、旋律等形式。教會調式也應連同中心與旋律、和聲環境閱讀，避免把名稱記憶當成聽感理解。''',['tonality','interval','chord-scale'])
page('concepts','tonality','中心音與調性',['prerequisite-04','prerequisite-07','chord-02','chord-106'],'''調性閱讀先辨認中心音與音樂如何圍繞它組織。調號提供用音線索，但調號、音階清單與實際聽到的中心不是同一件事。

教材後段還討論多主音、不定調性等情況。因此，分析的「某調」是需要脈絡支持的判斷，不能只由一個和弦或一個變化音決定。''',['scale','kernel','modulation','meta'])
page('concepts','circle-fifths','五度圈',['prerequisite-09','chord-06','chord-27'],'''五度圈把音與調依五度關係排列，能用來觀察調號、調的親近關係與若干根音移動。

它是一張關係圖，不是要求每段和弦進行都沿圈移動的規則。分析時須分開記錄「圖上的距離」「實際根音方向」與「聽到的功能」。''',['tonality','connection','modulation'])
page('concepts','timbre','音色、泛音與振幅包絡',['prerequisite-10','prerequisite-11','chord-61'],'''聲音的頻率及泛音組成、隨時間變化的振幅包絡，都是理解音色的重要面向。相同音名與和弦代號，不保證不同樂器、音域與奏法會帶來相同的整體聲響。

這也是和弦代號的資訊限制：它適合傳達部分音高關係，不能完整替代音訊、配器與演奏。''',['chord-symbol','voicing'])
page('concepts','motif','動機的呈示、發展與消解',['melody-02','melody-08'],'''動機讓旋律成為可辨認、可延展的單位。呈示、發展與消解提供觀察重複、變化及段落推進的語言。

旋律還要放回時間：同樣音高輪廓，出現位置、伴奏配合與重音不同，聽到的句法也會改變。''',['step-leap','subdivision','accent'])
page('concepts','step-leap','級進、跳進與旋律方向',['melody-03','melody-05','melody-09','melody-10'],'''級進與跳進描述旋律相鄰音的移動方式。教材再把音的傾向性、解決、收束與發散納入分析，避免只用「上行／下行」概括旋律效果。

判斷一句是否收束，應同時看目標音、音域、時間位置與和聲。某個跳進的表情不宜離開曲例直接宣稱為固定情緒。''',['motif','kernel','shell'])
page('concepts','kernel','Kernel：相對調性中心的原質',['melody-09','melody-10','melody-11','melody-12'],'''Kernel 是自由派用來整理音相對於調性中心之性質與角色的概念，譯稿稱為「原質」。它回答旋律音在調性環境中的位置與傾向，不是在問它是眼前和弦的第幾音。

Kernel 的教學描述需要與音域、樂句及實際曲例一起看。不要把一個音的角色簡化成永遠固定的情緒標籤。''',['tonality','shell','ks'])
page('concepts','shell','Shell：相對和弦根音的表質',['melody-15','melody-16','melody-17','melody-20','melody-34'],'''Shell 是旋律音相對於和弦根音的位置所附加的性質與角色，譯稿稱為「表質」。同一個旋律音，在調性中心未變時，仍可能因和弦更換而得到不同 Shell。

教材依根音、三音、五音、七音，以及偶數 Shell 分別討論。這是分析旋律與和聲關係的框架，不能直接等同所有曲風的禁用／可用音表。''',['kernel','ks','parity','reshell'])
page('concepts','ks','K／S 分析',['melody-15','melody-21','melody-49'],'''K／S 分析同時保留兩個座標：旋律音相對調性中心的 Kernel，以及相對當下和弦根音的 Shell。

分析可先標記調與和弦，再逐音記錄兩種位置，觀察換和弦前後何者改變。若調性或和弦解讀尚未確定，先保留候選，不要用一組數字掩蓋不確定性。''',['kernel','shell','polysemy'])
page('concepts','parity','Parity：Shell 的奇偶性',['melody-34','melody-45','melody-46'],'''Parity 指 Shell 的奇偶性，用來初步觀察旋律與和弦的關係，尤其是固定旋律、更換根音時，哪些選擇會保留或改變奇偶。

它是初步判讀工具，不是充分的好聽保證。教材談斜線和弦的 Parity 時，以分子和弦為準；要繼續搭配實際音程、配置與脈絡檢查。''',['shell','reshell','voicing'])
page('concepts','reshell','Re-shell 與替旋律配和聲',['melody-43','melody-47','melody-48','melody-49','melody-50','melody-51'],'''當旋律已經存在，可以反過來選低音與和弦，改變旋律音所形成的 Shell。這與「先有和弦，再選旋律音」的思考方向不同。

教材的過程可讀作：先辨識旋律本身的角色，再試低音與初步 Shell，補入內聲部，最後確認整體和弦與聲部進行。wiki 的實作建議是保留兩個配法，實際比較張力走向，而非只替每個音找一個代號。''',['kernel','shell','parity','voicing'])
page('concepts','chord-symbol','和弦代號與資訊取捨',['chord-07','chord-36','chord-61','chord-107'],'''和弦代號把實際音樂壓縮成名稱：分析時會省略部分資訊，演奏時則要補回配置、節奏與音色等細節。

「怎麼命名」需要考慮用途。樂曲分析與給樂手的演奏指示，不一定追求同一種精確程度。複雜代號不保證比簡單代號更能傳達意圖；同樣也不能為了簡潔而省略關鍵聲響。''',['timbre','voicing','polysemy','chord-scale'])
page('concepts','function','和弦功能與功能和聲',['chord-11','chord-82','chord-102','chord-103'],'''和弦功能描述和弦在調與音樂發展中的角色。入門可用主、下屬、屬等概念理解進行，但不同理論體系對分類依據與替代關係並不完全一致。

讀到 T、S、D 時，先確認當頁採用哪個體系。不能把古典、爵士、黎曼與自由派的同名分類直接合併成一套無例外規則。''',['connection','tonality','meta'])
page('concepts','connection','連接系統與根音移動',['chord-15','chord-16','chord-17','chord-18','chord-19','chord-20','chord-21','chord-23','chord-106'],'''連接系統從根音移動與和弦性質等控制因子觀察進行，整理二度、三度、五度等方向的用法。它提供描述與比較的工具，不把每一種進行都壓進單一功能標籤。

進階到半音階體系時，移動音程與和弦性質需更細分。作品中的文化慣例及實際配置仍需回到曲例確認。''',['circle-fifths','function','voicing'])
page('concepts','borrow','同主音借用與調式互換',['chord-28','chord-29','chord-59','chord-66','melody-40'],'''借用和弦與調式互換，讓用音超出當前基礎音階的範圍。教材分別從流行和弦、爵士分類與旋律 Shell 關係討論。

先記錄「從哪個調／調式借用」與「當前中心是否改變」。不能只因出現一個外來和弦，就直接判定完成轉調。涉及 parallel minor 時，須留意台灣與日本術語的對應。''',['tonality','modulation','shell'])
page('concepts','tension','延伸音與避用音',['chord-12','chord-46','chord-47','chord-48','chord-67'],'''延伸音讓三和弦、七和弦之外的聲響選擇成為可討論的材料。選擇延伸音時，需要辨認和弦性質、調性脈絡與實際音程關係。

「避用音」應連同原教材的風格與配置條件閱讀。它不是宣布該音在所有音域、節奏與演奏方式下都不能出現。''',['shell','voicing','chord-scale'])
page('concepts','modulation','轉調與脈絡改變',['chord-50','chord-51','chord-52','chord-53','chord-54','chord-93','chord-108'],'''轉調討論調性中心如何改變，以及音樂怎麼讓聽者形成新的判斷。半音、全音、三度等調移距離是一種整理方式；古典轉位、等音改寫與樞紐思考則提供其他入口。

分析宜保留前後文與時間順序：後來出現的音，可能改變先前和弦的意義。局部主音化、借用與持續的新調，需要分開判讀。''',['tonality','borrow','polysemy'])
page('concepts','voicing','和弦配置與聲部進行',['chord-37','chord-68','chord-84','chord-85','melody-44','melody-51'],'''配置關心哪些音放在哪個聲部與音域；聲部進行關心它們如何連接。同一個和弦代號可以有多種配置，結果的密度與旋律線條也會不同。

古典四部和聲的標準連接與爵士配置有不同教學前提。應把規則綁定用途與風格，不直接把某體系的禁則當成全部音樂的共同限制。''',['chord-symbol','function','reshell','tension'])
page('concepts','chord-scale','和弦音階理論 CST',['chord-72','chord-73','chord-75','chord-79','chord-80'],'''和弦音階理論把和弦與音階作為相互補充的資訊，協助即興時選擇一組可用的音。只給一、三、五、七度的和弦資訊，不一定交代二、四、六度如何處理。

音階名稱提供材料，不自動生成樂句。仍須決定節奏、目標音、聲部連接與風格；也不應把列出的候選當成唯一合法選擇。''',['scale','tension','chord-symbol','subdivision'])
page('concepts','polysemy','異名同音與和聲多義性',['chord-43','chord-95','chord-100','chord-101','chord-108','chord-109'],'''相同或相近的發聲內容，可能因拼寫、根音、前後文與理論用途而得到不同解讀。多義性關心這些解讀如何並存，以及聽者在時間中如何逐漸確定意義。

實作上先保留音的集合，再分別列出候選根音、前後脈絡及支持音。不要只用「琴鍵一樣」就消除原作者對增六、屬七、拿坡里等分析的區別。''',['interval','modulation','chord-symbol','meta'])
page('concepts','subdivision','拍、拍子與節拍細分',['rhythm-02','rhythm-03','rhythm-10','rhythm-11'],'''拍提供時間單位，拍子組織其週期與層次；細分再把一拍劃成較小格線。先辨認這三層，才能看懂八分、十六分、三連音等節拍型。

教材的「8 Beat」指以八分格線為基礎的節奏型，不是說一小節有八拍。拍號也不能只讀成兩個獨立數字而忽略實際分組。''',['accent','meter','polyrhythm'])
page('concepts','accent','重音、Backbeat 與切分音',['rhythm-04','rhythm-05','rhythm-06'],'''拍子骨架上的強弱位置，與演奏實際放重音的位置，需要分開觀察。Backbeat 常把重音放在四拍子第二、第四拍；正拍／反拍則在教材中討論一拍細分後的位置。

切分可以出現在不同格線層級。分析先固定拍感與細分，再標出發聲與重音，避免把所有不在第一拍的音都稱為同一種反拍。Downbeat／Upbeat 的更廣義用法需另外註明。''',['subdivision','meter','polyrhythm'])
page('concepts','polyrhythm','複節奏與不同分組',['rhythm-07','rhythm-09','rhythm-12','rhythm-13'],'''複節奏觀察不同聲部的週期或細分如何交織。可先畫共同時間軸，再比較各聲部的分組與對齊位置。

Clave、Tresillo、Shuffle 與不規則拍子提供相鄰的節奏閱讀材料，但不應僅憑「不平均」就把它們全部當成同一種複節奏。''',['subdivision','meter','accent'])
page('concepts','meter','拍號、複合拍子與不規則拍子',['rhythm-10','rhythm-11','rhythm-13'],'''拍號是記譜入口，還需要確認單位與分組。六八拍可從每小節兩個大拍、各自三等分理解；若改以每小節六個同層拍閱讀，會遺失原來的層級。

不規則拍子可透過重音分組、旋律起點與弱起幫助聽者追蹤。實作比較同樣音符在不同拍號下的數拍方式，能避免只背分數。''',['subdivision','accent','polyrhythm'])
page('concepts','meta','後設音樂理論與適用極限',['intro-02','intro-05','chord-97','chord-103','chord-106'],'''後設音樂理論把理論本身當作觀察對象：它如何形式化音樂、建立記號、再組織成系統？選定用途與公設時，必然也會省略某些資訊。

因此，體系差異不一定是誰對誰錯；可能是分析、作曲、即興等用途不同。比較時應記錄各自主張與適用條件，不把差異強行消成單一定義。''',['function','chord-symbol','polysemy'])
page('concepts','neo-riemann','新黎曼理論、PLR 與音網',['chord-104','chord-105'],'''新黎曼理論以轉換與網絡觀察和弦關係。教材介紹 P、L、R、音網、六音系統及進一步的幾何表示，讓和弦間的共同音與移動可被不同方式觀看。

命名須附語言慣例：英文 Parallel 與德文 Parallele 並非同一個對應。使用圖上的符號前，先核對該頁的定義與圖例。''',['voicing','polysemy','meta'])

page('comparisons','kernel-shell','Kernel 與 Shell：同一旋律的兩種座標',['melody-15','melody-16','melody-21'],'''| 問題 | Kernel | Shell |
| --- | --- | --- |
| 參照中心 | 調性中心 | 當下和弦根音 |
| 要描述的角色 | 旋律在調中的性質 | 和弦附加給旋律的性質 |
| 固定旋律、改和弦 | 調未變時可維持 | 可能改變 |

兩者不是二選一。先保留調性判斷，再補和弦座標；若和弦有多種解讀，可列出多組 Shell。''',['kernel','shell','ks','reshell'])
page('comparisons','parallel-relative','同主音調、關係調與 parallel 的陷阱',['prerequisite-03','prerequisite-04','chord-28','chord-83','chord-104'],'''| 關係 | 常見台灣說法 | 例子 |
| --- | --- | --- |
| 同主音、大小調不同 | 同主音調 | C 大調與 C 小調 |
| 調號相同、中心不同 | 關係調 | C 大調與 A 小調 |

日文「平行調」通常對應關係調；英語 parallel major/minor 通常對應同主音大小調。新黎曼術語又有德英命名差異，不能看見同一外文片段就批次翻成同一個中文。

序論人工審校 IR-001 已列出相關候選修文。此頁是術語區辨，不代表原譯文的人審已通過。''',['tonality','borrow','neo-riemann'])
page('comparisons','traditions','古典、爵士與自由派：比較使用前提',['intro-02','intro-03','intro-05','chord-62','chord-81','chord-97','chord-103'],'''| 入口 | 在本教材的主要關注 | 比較時要保留的條件 |
| --- | --- | --- |
| 古典和聲教學 | 配置、聲部連接與特定風格的標準 | 並不代表全部古典作品只有一種寫法 |
| 爵士理論 | 即興、和弦音階、延伸音等材料 | 爵士內部也不是只有一個體系 |
| 自由派 | 以流行音樂為優先並比較多流派 | 作者自己的術語與觀點應標示來源 |

這是對本教材學習入口的綜整，不是整個音樂史的完整分類。遇到 T／S／D、避用音或禁則，先說明當下體系，再比較差異。''',['function','voicing','chord-scale','meta'])
page('comparisons','beat-layers','拍子、細分與重音：不要混成同一層',['rhythm-02','rhythm-03','rhythm-04','rhythm-05','rhythm-10'],'''| 層次 | 要回答的問題 | 常見誤讀 |
| --- | --- | --- |
| 拍與拍子 | 時間單位及週期怎樣組織？ | 把第一拍有沒有發聲當成有沒有強拍 |
| 細分 | 一拍分成幾格？ | 把 8 Beat 認成每小節八拍 |
| 發聲與重音 | 樂器在哪一格、如何強調？ | 把 Backbeat 與八分反拍完全畫等號 |

先在同一張格線上分別標出三層，再談切分與律動。此表限定於 SoundQuest 相關單元的教學語境。''',['subdivision','accent','meter'])

page('syntheses','analysis-workflow','把旋律、和弦與節奏放回同一個分析流程',['prerequisite-04','melody-21','melody-49','chord-61','rhythm-03','rhythm-06'],'''以下是根據多篇教材整理的 wiki 分析建議，不是原作者逐字列出的統一流程。

1. 先選短樂句，標出拍、細分與句子邊界。
2. 提出調性中心的候選，保留支持與反對證據。
3. 記錄旋律的 Kernel，再依和弦根音補上 Shell。
4. 比較和弦代號、低音與實際配置是否傳達同一意圖。
5. 標出重音、切分與延音，確認哪些音在聽覺上更突出。
6. 重新聽原音訊；若不同分析都成立，記錄多義性，而非強迫只留一個答案。

音訊、原譜與完整論證保留在來源教材，wiki 不取代它們。''',['ks','chord-symbol','accent','polysemy'])
page('syntheses','learning-path','依任務選擇學習路線',['intro-06','prerequisite-08','melody-43','chord-61','chord-72','rhythm-02'],'''下列路線是 wiki 的導讀安排，不是必修順序。

- 從零建立語言：音名與音階→音程→中心音與調性→五度圈。
- 已有旋律、想配和弦：Kernel／Shell→K／S→Re-shell→配置與前後脈絡。
- 想即興：和弦性質→延伸音→和弦音階→節奏與目標音的實作。
- 想改善律動：拍與拍子→細分→強弱、正反拍→切分→複節奏。
- 遇到理論互相衝突：比較其用途與定義→查對流派→保留適用條件。

每一步都搭配來源的音訊與曲例，不必先背完整套術語才能開始創作。''',['interval','reshell','chord-scale','accent','meta'])
page('queries','melody-harmonization','已有旋律，要怎麼選和弦？',['melody-43','melody-45','melody-48','melody-49','chord-61'],'''先辨認旋律在調中的位置，再挑低音與和弦，使重點音得到希望的 Shell。Parity 可縮小候選，但仍要檢查實際音程、聲部連接與前後文。

試著保留旋律與節奏，只換兩組和弦，比較起點、最高音與句尾的張力。這是本 wiki 提出的練習，不是宣稱每個旋律只有一套正確配法。若名稱變得很複雜，回到實際配置與演奏目的檢查。''',['reshell','parity','voicing','chord-symbol'])
page('queries','same-chord','為什麼同一組音會有不同和弦解讀？',['chord-43','chord-61','chord-100','chord-108','chord-109'],'''和弦分析除了列出發聲音，還會選擇根音、拼寫、脈絡及分類體系。這些選擇不同，就可能出現不同名稱，或同一名稱背後不同的功能。

先把「實際有哪些音」與「這些音被如何解讀」分開。保留前後和弦及旋律，逐一檢查候選；後續發展可能支持其中一種，也可能刻意維持多義。wiki 不把所有異名都判成錯誤。''',['polysemy','function','chord-symbol','meta'])
