"""Record explicit semantic decisions after reading and revising units 14–18."""
import json
from pathlib import Path
from localization_review import blocks, sha

root=Path(__file__).resolve().parents[1]
path=root/'_translations/localization-review-decisions.json'
decisions=json.loads(path.read_text(encoding='utf-8'))
manifest=json.loads((root/'_reports/melody-manifest.json').read_text(encoding='utf-8'))
splits={14:{34:2,37:3},15:{},16:{23:2,55:2},17:{14:2,16:2,31:2,38:2},18:{74:2,78:2}}
notes={
14:['完整比對水平／垂直、奇偶度數、各曲風例子與宇多田光樂句及替代音列，譯文資訊完整。'],
15:['完整比對 ICD 定義、兩種傾向性、V 和弦上 Do→Si 與雙重解決的例子及註腳。','將 Perricone 引文由摘要補為完整中譯，保留首要／次要關係與出處。'],
16:['完整比對 Kernel／Shell 雙層結構、四種 Shell 試聽、和弦進行、導引音及結論。','修正和弦大／小性質與調性的混淆，移除五音支撐響度的額外說法。'],
17:['完整比對 Root Shell 特質、限制及所有西洋／日本歌曲案例與時間點。','補回 Adele、Creepy Nuts、back number 與無詞哼唱的分析定位。'],
18:['完整比對所有古典、爵士、流行、EDM、配樂案例、音列、時間點及三音的限制。','補回副歌結尾與君をのせて的歌詞定位；統一和弦大／小性質的用語。']}
for n,extra in splits.items():
    assert not any(x['section']=='melody' and x['unit']==n for x in decisions),n
    sizes=[extra.get(i,1) for i in range(len(blocks('melody',n,'ja')))]
    assert sum(sizes)==len(blocks('melody',n,'zh')),(n,sum(sizes))
    paths=[f'_sources/melody/{n:02d}-{x}.md' for x in ['body','translation-template','zh-draft']]
    paths.append(next(x['zh'] for x in manifest if x['unit']==n))
    decisions.append(dict(section='melody',unit=n,review_notes=notes[n],target_blocks_per_source=sizes,
                          reviewed_file_hashes={p:sha((root/p).read_text(encoding='utf-8')) for p in paths}))
path.write_text(json.dumps(decisions,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

