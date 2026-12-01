import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageSequence
R=Path(__file__).resolve().parents[1];lessons=json.load(open(R/'src/data/lessons.json'))
# Coordinates reviewed against each primary course illustration, not reused across views.
pins='''n5 73 57
n6 80 60
n7 67 67
n8 54 24
n9 73 65
n10 76 64
n11 53 14
n12 54 65
n13 51 57
n14 53 39
n15 50 44
n17 31 48
n18 35 57
n19 45 68
n20 39 62
n21 43 62
n22 64 49
n24 47 35
n25 35 43
n26 39 30
n27 63 43
n28 34 60
n29 67 40
n30 49 46
n31 49 37
n32 28 35
n33 41 30
n37 30 66
n38 42 57
n39 42 86
n34 35 43
n35 32 49
n36 34 53
n40 32 75
n41 30 73
n42 53 84
n43 31 60
n44 58 43
n45 66 50
n46 42 46
n52 59 49
n48 54 52
n49 56 54
n50 54 60
n51 54 64
n53 42 51
n54 55 72
n55 57 67
n57 28 81
n58 45 72
n59 41 63
n60 42 55
n63 46 18
n64 47 31
n65 46 37
n66 50 40
n67 45 43
n68 46 47
n69 43 45
n70 62 48
n71 47 56
n72 40 60
n73 61 60
n74 59 62
n75 59 64
n76 46 72
n77 47 66
n79 52 49
n81 50 51
n83 46 55
n84 46 50
n85 46 47
n90 50 49
n80 53 54
n87 52 55
n88 44 50
n89 48 46
n91 50 55
n92 50 46
n93 28 63
n95 54 23
n96 42 49
n97 48 31
n98 65 20
n99 52 23
n100 45 40
n101 44 45
s5 42 9
s6 43 22
s7 49 32
s8 73 32
s9 58 61
s10 64 31
s12 31 17
s13 68 31
s14 79 31
s15 80 48
s17 46 26
s18 46 30
s19 45 74
s20 68 51
s21 23 49
s22 60 18
s23 56 75
s25 74 45
s26 67 29
s27 70 42
s28 41 66
vitreous-humor 41 66
s30 47 5
s31 73 47
s33 30 72
s34 75 26
s35 50 20
s36 50 27
s37 62 43
s38 51 50
s39 70 44
s40 27 78
s41 60 66
s42 45 64
s43 47 63
s44 51 63
s45 25 58
s49 48 48
s50 60 65
s51 68 48
s52 60 51
s53 41 50
s55 62 62
s56 47 24
s57 43 19
s58 49 15
s59 59 25
s60 55 56
s61 69 47
s62 66 43
s63 67 47
s65 61 46
s66 66 32
s67 61 32
s68 61 54
s69 57 40
s70 58 43
s71 57 47
s72 58 40
s73 46 77
s74 68 43
s75 29 59
s76 30 59
s77 43 27
s78 18 57
s79 45 48'''
coords={r.split()[0]:list(map(float,r.split()[1:])) for r in pins.splitlines()}
masks={
'n5':[[38,0,62,39]],'n6':[[60,0,40,32]],'n7':[[46,0,54,18]],'n21':[[0,0,27,27],[66,36,34,18],[76,61,24,20],[0,70,25,30]],'n26':[[0,89,100,11]],'n27':[[0,89,100,11]],'n79':[[63,0,37,37]],'n93':[[37,70,31,30]],
's6':[[0,46,100,15]],'s10':[[0,0,100,17],[0,38,29,62],[32,56,40,9]],'s25':[[77,45,23,18]],'s26':[[0,0,51,35]],'s27':[[73,15,27,23]],'s28':[[20,8,55,14],[17,44,44,32]],'vitreous-humor':[[20,8,55,14],[17,44,44,32]],'s30':[[9,26,60,29]],'s33':[[25,39,48,24],[0,83,15,17]],'s34':[[5,36,58,24]],'s39':[[80,0,20,100],[0,0,32,100],[30,0,50,15]],'s40':[[45,0,55,100]],'s41':[[9,13,48,40]],'s42':[[0,0,100,28]],'s73':[[0,0,100,58],[0,58,23,42],[79,58,21,42]]}
# Whole source plates include a legend outside the target anatomy: conceal it in quizzes.
for k in ['s53','s55','s60','s65','s74']:
 masks[k]=[[0,0,100,18],[0,18,26,82],[73,18,27,82],[0,83,100,17]]
for k in ['s66','s67','s68','s69','s70','s71','s72']:
 masks[k]=[[0,0,47,100],[76,0,24,100],[47,0,29,12],[47,82,29,18]]
# Still images for moving course views; choose the frame with most red target overlay.
for l in lessons:
 for p in l['photos']:
  if p['src'].endswith('.gif'):
   im=Image.open(R/'public'/p['src']);best=None;score=-1
   for f in ImageSequence.Iterator(im):
    rgb=f.convert('RGB');small=rgb.copy();small.thumbnail((180,180));s=sum(1 for r,g,b in small.getdata() if r>100 and r>g*1.5 and r>b*1.35)
    if s>score:best=rgb.copy();score=s
   dst=p['src'][:-4]+'-still.png';best.save(R/'public'/dst);p['studySrc']=p['src'];p['src']=dst
 if l['id'] in coords and l['photos']:
  p=l['photos'][0];p['pin']=coords[l['id']];p['quiz']=True;p['masks']=masks.get(l['id'],[])
# Combined structures are lesson overviews, not misleading duplicate component pins.
for l in lessons:
 if l['id'] in ['n4','n62','vitreous-humor']:
  for p in l['photos']:p['quiz']=False
json.dump(lessons,open(R/'src/data/lessons.json','w'),indent=2)
print('Reviewed image targets',sum(any(p['quiz'] for p in l['photos']) for l in lessons))
