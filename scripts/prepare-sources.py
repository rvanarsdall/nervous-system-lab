import json,re,hashlib,urllib.request,urllib.parse,concurrent.futures,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
R=Path(__file__).resolve().parents[1]
bases={'nervous':'https://content.byui.edu/file/53352255-ee2f-4410-8f01-c72bde38944d/1/nervous-system-lab/','senses':'https://content.byui.edu/file/a8fce727-c02c-4141-ae56-9d798f8eb48f/1/eyes-ears-lab/'}
nodes=[]
def walk(xs,k):
 for x in xs:
  if x.get('type')=='img':nodes.append(dict(x,kind=k))
  walk(x.get('children',[]),k)
for k in bases:
 for s in json.load(open(R/f'scripts/source/{k}-data.json'))['sections']:walk(s['data'],k)
assets={}
for n in nodes:
 for b in n.get('buttons',[]):
  p=b.get('img')
  if not p:continue
  url=bases[n['kind']]+urllib.parse.quote(p)
  key=hashlib.sha256(url.encode()).hexdigest()[:12]+Path(p).suffix.lower()
  assets[key]={'url':url,'file':key}
  b['local']='course/'+key;b['original']=url

def fetch(a):
 p=R/'public/course'/a['file']
 if not p.exists():
  try:
   subprocess.run(['curl','-fsSL','--retry','2','--max-time','50',a['url'],'-o',str(p)],check=True,capture_output=True)
  except Exception as e:return (a['url'],str(e))
 return None
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
 errors=[e for e in pool.map(fetch,assets.values()) if e]
print('assets',len(assets),'errors',errors)
json.dump(nodes,open(R/'scripts/source/nodes.json','w'),indent=2)
json.dump(list(assets.values()),open(R/'scripts/source/assets.json','w'),indent=2)
# Contact sheets: every source image, with unique term index and photo index.
thumbs=[]
for n in nodes:
 for j,b in enumerate(n.get('buttons',[])):
  if 'local' not in b:continue
  try:
   im=Image.open(R/'public'/b['local']);im.seek(0);im=im.convert('RGB');im.thumbnail((220,165))
   tile=Image.new('RGB',(240,205),'#e5eaf0');tile.paste(im,((240-im.width)//2,23));d=ImageDraw.Draw(tile);d.text((5,4),f"{n['kind'][0]}{n['id']}:{j} {n['label']}"[:39],fill='black');thumbs.append(tile)
  except Exception as e:print('invalid',b['local'],e)
for i in range(0,len(thumbs),30):
 sheet=Image.new('RGB',(1200,1230),'white')
 for j,t in enumerate(thumbs[i:i+30]):sheet.paste(t,((j%5)*240,(j//5)*205))
 sheet.save(f'/tmp/nervous-contact-{i//30}.jpg')
print('nodes',len(nodes),'photos',len(thumbs))
