---
title: "偶數Shell的解決方式"
original_title: "偶数シェルの解決作法"
source: https://soundquest.jp/quest/melody/melody-mv4/even-shell-resolution/
language: zh-TW
section: melody
chapter: 4
unit: 34
source_page_count: 1
translation_status: agent-full-text-reviewed
---

# 34. 偶數Shell的解決方式

[旋律篇目錄](../../00-%E6%97%8B%E5%BE%8B%E7%AF%87%E7%9B%AE%E9%8C%84.md) · [本章目錄](../00-%E7%AB%A0%E7%9B%AE%E9%8C%84.md) · [日文原文](../ja/34.md) · [網站原文](https://soundquest.jp/quest/melody/melody-mv4/even-shell-resolution/) · [← 33. 斜線和弦與Shell](33-%E6%96%9C%E7%B7%9A%E5%92%8C%E5%BC%A6%E8%88%87Shell.md) · [→ 35. 2nd Shell的用法](35-2nd%20Shell%E7%9A%84%E7%94%A8%E6%B3%95.md)

## 1. 以旋律為主的理論模型

第四章會進一步擴充 Shell 理論。先確認討論的前提。

內容比第二章深入，重點是**帶有摩擦的偶數度 Shell**。實作上的核心問題是：*出現不合適的摩擦時，該改和弦，還是改旋律？*

[![原文圖解](../../../_assets/melody/34/images/915fccc0d0-M4-nigori.svg)](https://soundquest.jp/files/svg/M4-nigori.svg "原文圖解")

例如 I 上的 Fa，會和和弦音 Mi 碰撞。一般流行理論常解釋為：Fa 在 I 上不宜延長，並把它稱為**避免音（Avoid Note）**。

[![原文圖解](../../../_assets/melody/34/images/0a0634dbe1-M4-nigori-avoid.svg)](https://soundquest.jp/files/svg/M4-nigori-avoid.svg "原文圖解")

> [!note] 圖內文字譯註｜避免音
> Avoid＝避免音；圖中以橘色標出相對 I 和弦的 Fa。
> <!-- sq-image-note: melody-34-001 -->

這個模型優先保護和弦聲響，為了保留 Do、Mi、Sol 的清晰，請 Fa 讓步。其背景主要是即興合奏：和弦已決定，如果有人任意破壞，就不容易合作，因此各人應尊重既定和弦。

但以流行歌曲創作為目標，優先順序未必相同。**如果旋律夠有魅力，和弦也可以讓路。**作曲不必像即興那樣立即反應，可以自己決定、與夥伴討論，慢慢選音。例如把和弦中的 Mi 拿掉，就能替 Fa 留空間。

[![原文圖解](../../../_assets/melody/34/images/f855357462-M4-nigori-avoid-avoid.svg)](https://soundquest.jp/files/svg/M4-nigori-avoid-avoid.svg "原文圖解")

> [!note] 圖內文字譯註｜聲響條件不同的例子
> OK!＝可以。圖中 Fa 改以綠色標出；和弦配置依原圖保留。
> <!-- sq-image-note: melody-34-002 -->

適合哪個模型，取決於情境。自由派將旋律篇、和弦篇分開，於是**旋律篇採旋律優先**，以作曲而非即興為主要模型。

當旋律與和弦衝突，除了讓旋律解決，也會介紹換成相近和弦的方法。如此，遇到「旋律與和弦的大方向都喜歡，卻總有不合適之處」時，就有機會保留旋律。

本章把兩種立場分別稱為*和弦優先型*、*旋律優先型*。

## 2. 複習 Shell

第三章調式內容較多，先回想第二章的 Shell。

旋律相對於和弦的度數很重要，會影響傾向性。基本上，一、三、五、七這些奇數度較穩定；二、四、六這些偶數度摩擦較強，帶來不安定與張力[^sq-1]。

[![原文圖解](../../../_assets/melody/34/images/e72263dfab-melo_icd_tendency.svg)](https://soundquest.jp/files/svg/melo_icd_tendency.svg "原文圖解")

> [!note] 圖內文字譯註｜和弦位置與傾向性
> Root＝根音；3rd／5th／7th＝三／五／七度；2nd／4th／6th＝二／四／六度。左側「減弱傾向性」，右側「增強傾向性」；七度另以中間色標示。
> <!-- sq-image-note: melody-34-003 -->

不只傾向性，三音能放大和弦的大、小色彩，根音帶來直接聲響，也會影響表情。但這不否定 Kernel，也就是相對於調性中心的原有性質。兩者結合，才形成最終效果，第二章稱為雙重位置資訊。

[![原文圖解](../../../_assets/melody/34/images/8f339430fe-melo_modal-chordal-combination.svg)](https://soundquest.jp/files/svg/melo_modal-chordal-combination.svg "原文圖解")

> [!note] 圖內文字譯註｜水平與垂直分析
> Horizontal Analysis＝水平分析：第四音（強傾向性）→第三音（低傾向性）。Vertical Analysis＝垂直分析：四度（強烈混濁）→三度（清澈）。Chord Function＝和弦功能；Tonic＝主功能。
> <!-- sq-image-note: melody-34-004 -->

相對於調中心的位置，是*音階音級*；相對於和弦根音的位置，是*和弦內音級 ICD*。後者帶來的附加性質，就是 **Shell**。Kernel、Shell、ICD 都是作者為便於說明而自訂的名稱。

第二章先掌握奇數度的基本質地，第四章則開始處理*剩下的二、四、六度*。作者預期讀者已實際寫過約十五首練習曲，對 Shell 有些親身經驗，再進入這裡。

## 3. 偶數度 Shell 的解決

二、四、六度統稱**偶數度 Shell（Even Shell）**。它們增加摩擦，讓人期待回到較清楚的聲響；就像屬和弦期待主和弦，**偶數度 Shell 基本上也有解決需求**[^sq-2]。

不過，解決有很多方式，也可以刻意不解決。重點是如何處理張力。先從最小的片段觀察。

![](../../../_assets/melody/34/audio/502f6df49d-3-IV_resolve_0.mp3)

這是一段像主歌開頭的旋律，卻在中途停住。

[![原文圖解](../../../_assets/melody/34/images/420a3f7a4f-3-IV_resolve_0.svg)](https://soundquest.jp/files/svg/3-IV_resolve_0.svg "原文圖解")音檔為 A 調，譜例移至 C 調。

如圖，旋律停在 *ICD 2*。二度帶來摩擦，現在正等待後續方向。試著用不同方式處理。

### 逐級下行解決

這個例子最基本的做法，是**逐級下行**。

[![順次下行](../../../_assets/melody/34/images/a70db61ded-3-IV_resolve_2d.svg)](https://soundquest.jp/files/svg/3-IV_resolve_2d.svg "順次下行")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-007 -->
![](../../../_assets/melody/34/audio/e0d7e54dda-3-IV_resolve_2d.mp3)

第一章介紹過音重力的觀點：通常下行比上行更自然。Shell 也有類似傾向，*二、四、六度的基本解決，都是往下級進*。

[外部媒體（需連線）](https://embed.music.apple.com/jp/song/493196779&app=music&at=1001lKWt)

《K-ON！輕音部》的〈天使にふれたよ！〉，副歌連續使用這種解決，是很容易理解的例子。

[![原文圖解](../../../_assets/melody/34/images/8a6b4b3d8c-tenshini.svg)](https://soundquest.jp/files/svg/tenshini.svg "原文圖解")

> [!note] 圖內文字譯註｜〈天使にふれたよ〉的引用
> 出處：〈天使にふれたよ〉，可譯為〈觸碰到天使了〉；作曲：川口進。ICD＝和弦內音級；上方數字表示旋律相對當下和弦根音的音程度數。
> <!-- sq-image-note: melody-34-009 -->

圖中用表情符號表示張力與釋放，可以看出每一次都細緻地逐級下行。結構如此清楚，也讓聽眾感到旋律自然、舒服。

### 逐級上行解決

這個例子往上級進，能到穩定的三音，因此也有充分解決感。

[![順次上行](../../../_assets/melody/34/images/ab781a4a9b-3-IV_resolve_2u.svg)](https://soundquest.jp/files/svg/3-IV_resolve_2u.svg "順次上行")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-010 -->
![](../../../_assets/melody/34/audio/97bd244502-3-IV_resolve_2u.mp3)

偶數度的摩擦，透過級進解決，最容易讓聽眾掌握其效果。

### 向上跳進解決

不一定非級進不可，刻意跳進也很有趣。跳過三音，直接到五音試試。

[![跳躍上行](../../../_assets/melody/34/images/73ebcb79c9-3-IV_resolve_4u.svg)](https://soundquest.jp/files/svg/3-IV_resolve_4u.svg "跳躍上行")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-012 -->
![](../../../_assets/melody/34/audio/b3d1bb7acd-3-IV_resolve_4u.mp3)

聲響更高昂、有力，比起主歌開頭，更像副歌結尾。摩擦確實消除了，因此也能看成一種解決。

### 向下跳進解決

反過來，跳到下方的七音呢？

[![跳躍下行](../../../_assets/melody/34/images/264d490cac-3-IV_resolve_3d.svg)](https://soundquest.jp/files/svg/3-IV_resolve_3d.svg "跳躍下行")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-014 -->
![](../../../_assets/melody/34/audio/d7c832b876-3-IV_resolve_3d.mp3)

這就多了憂鬱。落點七音在此也是導音，雖屬奇數 Shell，Kernel 卻是強傾向音，因此算不算完全解決，有些微妙。但這種沒有完全說盡的感覺，本身也可能很迷人。

穩穩解決是基本，卻能依表達需要進一步變化，和 Kernel 理論相同。

### 跳到其他偶數度

再往前一步，改到六音。

[![跳躍下行2](../../../_assets/melody/34/images/f49c36677a-3-IV_resolve_4d.svg)](https://soundquest.jp/files/svg/3-IV_resolve_4d.svg "跳躍下行2")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-016 -->
![](../../../_assets/melody/34/audio/86f44d3139-3-IV_resolve_4d.mp3)

有人可能覺得，二音的摩擦沒處理好，又跳到缺乏連結的位置，因此不舒服。但如果正想要這種難以言喻的奇異感，也可以刻意如此。理論是判斷典型與特殊的工具，不是規定唯一正確答案。

### 暫時保留

別忘了，也能*不換音，維持或反覆原音*。

[![保留](../../../_assets/melody/34/images/234daf8663-3-IV_resolve_1.svg)](https://soundquest.jp/files/svg/3-IV_resolve_1.svg "保留")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-018 -->
![](../../../_assets/melody/34/audio/8ab0e69f0e-3-IV_resolve_1.mp3)

這裡的 Re 傾向性不算高，因此能形成舒服的漂浮感。如果是更強的傾向音，就未必這麼容易延長。

---

扣掉保留，基本方向如下。

[![選択肢](../../../_assets/melody/34/images/f328b91d7c-3-IV_choices.svg)](https://soundquest.jp/files/svg/3-IV_choices.svg "選択肢")

> [!note] 圖內文字譯註｜旋律動作的三種選擇軸
> 方向：上行／下行。距離：跳進／級進（原文「順次」）。混濁感：解決／未解決。
> <!-- sq-image-note: melody-34-020 -->

粗略就有八種，實際可能性更不限於此。級進解決最典型，但其他方式都可能因表達目標而成立。

## 4. 內部解決與後續解決

前面的觀察都只限於同一和弦，其實很局部。也可以**延長旋律，等換到下一個和弦後才解決**。

[![後続解決](../../../_assets/melody/34/images/224b736fc4-3-IV_resolve_delayed1.svg)](https://soundquest.jp/files/svg/3-IV_resolve_delayed1.svg "後続解決")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-021 -->
![](../../../_assets/melody/34/audio/24dd641949-3-IV_resolve_delayed1.mp3)

這是很好的例子。延長音原本是二音，換和弦後卻成為摩擦更強的四音，因此張力又增加；累積後，才跨小節解決，發展十分細膩。

這種把張力帶進下一小節的做法很重要，卻沒有特別的名稱。自由派把同小節內的解決稱為**內部解決（Local Resolution）**，後續小節才完成的稱為**後續解決（Inherited Resolution）**。這些詞未必會經常出現，命名主要是希望今天的觀念能留在你的記憶裡。

## 5. 解決的衝突

剛才是清楚的 I→VIm；換別的和弦，情況可能更複雜。

[![遅延解決2](../../../_assets/melody/34/images/3fe3d9581c-3-IV_resolve_delayed2.svg)](https://soundquest.jp/files/svg/3-IV_resolve_delayed2.svg "遅延解決2")

> [!note] 圖內文字譯註｜譜例的和弦內音級
> ICD＝和弦內音級；Root＝根音，2nd／3rd／4th／5th／6th／7th 依序為二／三／四／五／六／七度。圖中箭頭表示旋律動作，連結線表示延音。
> <!-- sq-image-note: melody-34-023 -->
![](../../../_assets/melody/34/audio/ca3f8753e9-3-IV_resolve_delayed2.mp3)

若走 I→V，延長期間摩擦先消失，等旋律以為落地，卻又變成四音。水平與垂直的解決可能互相衝突，第二章已談過。

[![競合](../../../_assets/melody/34/images/d9e1cd392f-3-IV_arch_and_persona_conflict.svg)](https://soundquest.jp/files/svg/3-IV_arch_and_persona_conflict.svg "競合")

> [!note] 圖內文字譯註｜原質、表質與和弦功能
> Kernel＝原質：Supertonic（上主音）→Tonic（主音）。Shell＝表質：五度→四度。TDS＝主／屬／下屬的功能分類；本例維持 Dominant（屬功能）。
> <!-- sq-image-note: melody-34-025 -->

**這絕不是壞事。**爵士與古典理論基本上預設旋律與和聲合作，因此不太承認這類模式；現代音樂卻需要把它們都納入考量。「旋律從容安定，和弦卻情緒高昂」，有些表情正是這個狀態才能呈現。

自由派把水平已解決、垂直卻增加張力，或反過來的情況，稱為**解決衝突（Conflict）**。

---

Shell 的世界真的很深。單單 I 上的 2nd Shell、只有兩個音，就有這麼多選擇；實際還可能經過 Re、Si、Do 三音才解決，變化無限。

所以，最後重要的不只是頭腦，還有身體。透過聽覺、演奏練習，讓自己**不靠數字或樂譜，也能直接聽懂 Kernel 與 Shell 的質地**。

#### 小結

- 二、四、六度會增加摩擦與解決需求。
- 級進解決是基本，但實際上有多種處理。
- 把張力帶到後續小節才解決，稱為後續解決。
- 水平與垂直的解決互相牴觸，稱為解決衝突；爵士與古典理論基本上將它視為不理想的情況。

[^sq-1]: 古典理論也會把七度列入不穩定；本教材此處採較接近現代流行音樂的爵士分類。

[^sq-2]: Jack Perricone《Melody in Songwriting（Berklee Guide）》，第 113 頁。

---

[旋律篇目錄](../../00-%E6%97%8B%E5%BE%8B%E7%AF%87%E7%9B%AE%E9%8C%84.md) · [本章目錄](../00-%E7%AB%A0%E7%9B%AE%E9%8C%84.md) · [日文原文](../ja/34.md) · [網站原文](https://soundquest.jp/quest/melody/melody-mv4/even-shell-resolution/) · [← 33. 斜線和弦與Shell](33-%E6%96%9C%E7%B7%9A%E5%92%8C%E5%BC%A6%E8%88%87Shell.md) · [→ 35. 2nd Shell的用法](35-2nd%20Shell%E7%9A%84%E7%94%A8%E6%B3%95.md)
