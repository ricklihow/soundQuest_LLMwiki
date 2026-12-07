from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=R/'scripts/prepare_rhythm_01_13_notes.py'
p.write_text(p.read_text(encoding='utf-8').replace('把沉睡的……','想睡的……'),encoding='utf-8')
s=(R/'scripts/annotate_chord_images_101_109.py').read_text(encoding='utf-8').replace('chord','rhythm').replace('101_109','01_13').replace('101-109','01-13').replace('range(101,110)','range(1,14)')
s=s.replace('notes[n]=[]',"plans[n]['image_annotation_review']='assistant_visually_checked' if n!=8 else 'no_translatable_text'\n        notes[n]=[]")
(R/'scripts/annotate_rhythm_images_01_13.py').write_text(s,encoding='utf-8')
s=(R/'scripts/verify_chord_image_annotations.py').read_text(encoding='utf-8').replace('chord','rhythm')
(R/'scripts/verify_rhythm_image_annotations.py').write_text(s,encoding='utf-8')
(R/'_reports/節奏篇圖片台灣華語譯註進度.md').write_text('# 節奏篇圖片台灣華語譯註進度\n\n2026-12-05：13 篇目視核對完成，圖下譯註準備發布與驗證。\n',encoding='utf-8')
