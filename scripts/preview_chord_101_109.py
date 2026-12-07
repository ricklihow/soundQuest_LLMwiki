from pathlib import Path
import json,re,io,xml.etree.ElementTree as E
from PIL import Image,ImageOps,ImageDraw
import fitz
root=Path(__file__).resolve().parents[1]
out=root/'_reports/previews/chord';out.mkdir(parents=True,exist_ok=True)
inventory={}
for n in range(101,110):
 r=json.loads((root/f'_reports/chord-{n:02d}-translation.json').read_text(encoding='utf-8'))
 s=(root/r['source_body']).read_text(encoding='utf-8')
 paths=sorted(set(re.findall(r'_assets/[^\s)"<>]+/images/[^\s)"<>]+',s)))
 inventory[str(n)]=paths
 for start in range(0,len(paths),6):
  sheet=Image.new('RGB',(1640,1695),'#eeeeee');d=ImageDraw.Draw(sheet)
  for k,asset in enumerate(paths[start:start+6]):
   p=root/asset
   if p.suffix.lower()=='.svg':
    doc=fitz.open(p);page=doc[0];scale=min(1.6,2400/max(page.rect.width,page.rect.height));pix=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False);im=Image.open(io.BytesIO(pix.tobytes('png')))
   else:
    im=Image.open(p).convert('RGBA');bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);im=bg.convert('RGB')
   box=ImageOps.invert(im.convert('RGB')).getbbox()
   if box:im=im.crop(box)
   im.thumbnail((800,520));x=k%2*820;y=k//2*565
   sheet.paste(im,(x+(820-im.width)//2,y+30+(520-im.height)//2));d.text((x+5,y+5),str(start+k)+':'+p.name,fill='black')
  sheet.save(out/f'{n}-{start//6}.png')
 print(n,len(paths),flush=True)
(out/'101-109-inventory.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2),encoding='utf-8')
