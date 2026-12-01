import json
from PIL import Image,ImageDraw
from pathlib import Path
R=Path(__file__).resolve().parents[1];data=json.load(open(R/'src/data/lessons.json'))
for s in range(0,len(data),20):
 out=Image.new('RGB',(1200,1200),'#dce4ec');d=ImageDraw.Draw(out)
 for j,n in enumerate(data[s:s+20]):
  if not n['photos']:continue
  p=n['photos'][0];im=Image.open(R/'public'/p['src']);im.seek(0);im=im.convert('RGB');im.thumbnail((285,200));x=(j%4)*300;y=(j//4)*240
  out.paste(im,(x+(300-im.width)//2,y+30));d.text((x+5,y+5),n['id']+' '+n['name'],fill='black')
 out.save(f'/tmp/nervous-primary-{s//20}.jpg')
