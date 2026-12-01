import json,copy
from pathlib import Path
R=Path(__file__).resolve().parents[1];d=json.load(open(R/'src/data/lessons.json'));by={l['id']:l for l in d}
fix={'n12':[54,65],'n15':[50,42],'n17':[32,41],'n18':[32,53],'n19':[40,70],'n20':[38,61],'s25':[68,44],'s26':[60,27],'s28':[50,83],'s33':[23,70],'s42':[46,69]}
for k,p in fix.items():by[k]['photos'][0]['pin']=p
by['s10']['photos'][0]['masks']=[[0,0,100,18],[0,35,30,10],[0,43,100,57]]
by['s27']['photos'][0]['quiz']=False
for k,j,pin in [('superior-colliculi',2,[50,46]),('inferior-colliculi',3,[50,51])]:
 for p in by[k]['photos']:p['quiz']=False
 by[k]['photos'][j]['quiz']=True;by[k]['photos'][j]['pin']=pin
# Additional verified source views give practice with orientation changes.
alts={'n5':[(2,[39,14],[[0,77,47,23]])],'n6':[(2,[39,16],[[0,77,47,23]])],'n7':[(2,[44,17],[[0,77,47,23]])],'n8':[(1,[59,31],[])],'n10':[(1,[69,60],[])],'n11':[(3,[49,35],[])],'n21':[(1,[35,56],[])],'n25':[(1,[62,38],[])],'n33':[(1,[80,45],[])],'n34':[(1,[65,32],[])],'n35':[(1,[62,32],[])],'n36':[(1,[57,32],[])],'n37':[(1,[36,38],[])],'n38':[(1,[32,53],[])],'n40':[(1,[31,62],[])],'n41':[(1,[68,74],[])],'n43':[(1,[54,47],[])],'s5':[(1,[58,30],[])],'s8':[(2,[68,43],[])],'s49':[(1,[40,36],[])],'s75':[]}
# Alternate pins remain disabled until individually checked in review; preserve all views in lessons.
for k,entries in alts.items():
 for j,pin,masks in entries:
  p=by[k]['photos'][j];p['pin']=pin;p['masks']=masks;p['quiz']=False
# Both checklist overview categories have explicit definition cards.
for id,name,loc,recognize,decode,hook in [
 ('horns','Horns','Projections of spinal gray matter: dorsal, lateral, and ventral horns.','Identify the gray butterfly projections as a group; a single projection needs its specific horn name.','Horn describes a projecting part.','Horns are gray; columns are white.'),
 ('columns','Columns','Regions of spinal white matter containing bundles of ascending and descending axons.','Look outside the central gray butterfly; individual regions are dorsal, lateral, or ventral columns.','Column describes a longitudinal white-matter region, also called a funiculus.','White columns carry signals along the cord.')]:
 if id in by:continue
 source=by['n79']['source'];d.append(dict(id=id,name=name,location=loc,recognize=recognize,decode=decode,hook=hook,aliases=[],photos=[],source=source,sourceText=by['n79']['sourceText'],script=f'[upbeat] {name}. {loc} {recognize} {decode} [confident] Remember: {hook}'))
g=json.load(open(R/'src/data/groups.json'))
for group in g:
 if group['id']=='cord-gray' and 'horns' not in group['ids']:group['ids'].insert(0,'horns')
 if group['id']=='cord-white' and 'columns' not in group['ids']:group['ids'].insert(0,'columns')
json.dump(d,open(R/'src/data/lessons.json','w'),indent=2);json.dump(g,open(R/'src/data/groups.json','w'),indent=2)
print(len(d),'checklist lessons; image quiz targets',sum(any(p['quiz'] for p in l['photos']) for l in d))
