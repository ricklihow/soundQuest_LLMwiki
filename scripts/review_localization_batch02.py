"""Apply the agent's reviewed corrections to prerequisite 4-11.

This is an explicit, one-time editorial batch, not a translation generator.
"""
from pathlib import Path
import json, shutil

ROOT = Path(__file__).resolve().parents[1]
FIXES = {
4: [
('> 多數旋律都有中心音，其他音彷彿圍繞它運行……以某個音為軸組織旋律，能讓音樂更清晰，也避免旋律漫無目的、沒有方向地遊走，所帶來的混亂與挫折感。', '> 多數旋律都有某個中心音；旋律中的其他音，彷彿都圍繞這個音「運行」。（中略）中心音的優點，似乎在於旋律以某個音為中心組織起來之後，會變得更加清晰。這樣的組織方式，可以避免旋律在沒有明確目的或方向的情況下遊走時，經常引起的混亂與挫折感。'),
('若要大量找到無調性作品，最可能的領域就是', '若要大量找到無調性作品，或許唯一的音樂類型就是'),
('最後以另一個短句結束。', '最後以「ざまあ」（活該）這個短句結束。'),
('變色的部分就是各句的收尾。觀察最後一個音，', '變色的部分就是各句的「ごめん」（對不起）。觀察其中「ん」的音高，'),
('實際聽，第二句似乎還會繼續，第四句則有告一段落的感覺。', '實際聽，第二次的「生まれてきちゃってごめん」（對不起，我就這樣出生了）似乎還有後續；第四次的「気になっちゃうよね? ごめん」（讓你忍不住在意了吧？對不起）則有告一段落的感覺。'),
('開頭同一句歌詞唱兩次，', '開頭的「変えてしまえば」（只要將它改變）唱兩次，'),
('第二次落地之後，**又再次離開中心、往下移動**。', '第二次落地之後，唱成「変えてしまえばーあぁぁ⤵︎」這樣的下行收尾，**又再次離開中心、往下移動**。'),
('〔此處依原文分析各句位置，歌詞僅保留辨識所需的短語。〕', '〔此處保留原文用來定位旋律的短句及其中文意思。〕'),
],
5: [],
6: [
('只要間隔排列相同，就能得到相似聲音印象的音階', '只要間隔排列相同，就能得到具有同樣基本聲音印象的音階'),
('中心感涉及認知，因此這兩個音階實際上也可視為構成音相同、沒有硬性界線的同一組素材。', '中心感涉及認知，因此也可以把這兩個音階視為實際上沒有明確界線的同一個存在。'),
],
7: [('不用多管閒事啦！」', '不用多管閒事啦！你是看不起我嗎？」')],
8: [
('Mr.Children 的歌曲裡，也提到這種唱法。', 'Mr.Children 的歌曲裡，也有「だけど3度下を歌いたがった」（但還是想唱低三度）的歌詞。'),
('聲音的高低。可以用 A4、B♭1 等字母與八度編號表示，也能以頻率描述。', '聲音的高低。\n\n可以用 A4、B♭1 等字母與八度編號表示，也能以頻率描述。'),
('衡量兩音間距的單位或計數方式，以跨越的音名數量計算，包含首尾。', '衡量兩音間距的單位或計數方式。\n\n以跨越的音名數量計算，包含首尾。'),
],
9: [
('  \n因此，既能從調號查調，也能查演奏某調時需要哪些黑鍵。', '\n\n因此，既能從調號查調，也能查演奏某調時需要哪些黑鍵。'),
('  \n相反地，兩個升號的組合就在兩點鐘方向，', '\n\n相反地，兩個升號的組合就在兩點鐘方向，'),
],
10: [
('想讓人聲清楚一點，就調整中頻。', '想讓人聲清楚一點，就提高中頻。'),
('波形與頻率成分彼此對應。', '波形與頻率成分彼此對應；知道其中一方，也就能得知另一方。'),
('本教材也會稱第二、第三泛音，編號以基音為第一個計算。', '編號以基音為第一諧波計算，這是原文「第 n 倍音」採用的編號方式。'),
('在這裡介紹的規律樂音中，作為音高依據的基礎頻率，通常是頻譜中最低的主要峰值。', '在一個音的各個頻率峰值中，頻率最低的那一個；人耳把這個頻率的音知覺為該音的音高。〔這是此處原文採用的入門定義。〕'),
('把這些也納入、所有高於基音的成分統稱為**上音（Overtones）**。', '把這些也納入，所有高於基音的成分統稱為**上音（Overtones）**。〔譯註：原文「倍音／Harmonics」在本單元譯為「諧波」，指基音的整數倍；「上音／Overtones」也常稱泛音，則包括高於基音的整數倍與非整數倍成分。兩者的範圍與編號方式不能混用。〕'),
('這不限於貝斯，許多音高明確的樂器也有類似特徵。', '這不限於貝斯，而是音高感明確的樂器音色所共有的特徵。'),
('豐富的泛音與樂器音色的豐富程度密切相連。', '諧波豐富，直接關係到樂器音色的豐富程度。'),
('不過這不是唯一或最主流的定義。', '不過這應該是較少數的定義。'),
('因此特別敏感。', '因此是非常敏感、也帶有風險的主張。'),
],
11: [
('依序是馬林巴木琴、木琴、鐵琴。前兩者較短，鐵琴則長很多。', '依序是馬林巴木琴（marimba）、木琴（xylophone）、顫音琴（vibraphone）。前兩者的釋音較短，顫音琴則長很多。'),
('尤其對無法用五線譜完整表示的電子音樂，很有價值。', '尤其在把無法用五線譜表示的電子音樂化為圖像時，更是不可或缺。'),
('樂譜未呈現的資訊裡，也可能藏著音樂的本質。', '樂譜未呈現的資訊裡，也蘊藏著音樂的本質。'),
],
}

def main():
    manifest = json.loads((ROOT/'_reports/prerequisite-manifest.json').read_text(encoding='utf-8'))
    for n, pairs in FIXES.items():
        item = next(x for x in manifest if x['unit']==n)
        for p in [ROOT/f'_sources/prerequisite/{n:02d}-zh-draft.md', ROOT/item['zh']]:
            backup=ROOT/'_sources/localization-review-before'/p.relative_to(ROOT)
            backup.parent.mkdir(parents=True,exist_ok=True)
            if not backup.exists(): shutil.copy2(p,backup)
            text=p.read_text(encoding='utf-8')
            for old,new in pairs:
                assert text.count(old)==1,(p.name,old,text.count(old))
                text=text.replace(old,new)
            if n==10:
                # Do not replace the translator's explicit overtone explanation.
                prose, note = text.split('〔譯註：原文「倍音／Harmonics」',1)
                note_body, rest = note.split('〕',1)
                text=prose.replace('泛音／諧波','諧波').replace('泛音','諧波')+'〔譯註：原文「倍音／Harmonics」'+note_body+'〕'+rest.replace('泛音／諧波','諧波').replace('泛音','諧波')
            if n==11: text=text.replace('泛音','諧波')
            text=text.replace('translation_status: draft-reviewed','translation_status: agent-full-text-reviewed')
            p.write_text(text,encoding='utf-8')
    print('Applied prerequisite 4-11 editorial corrections.')

if __name__=='__main__': main()
