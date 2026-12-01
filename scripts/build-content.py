import json,re
from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parents[1]
nodes={n['kind'][0]+str(n['id']):n for n in json.load(open(R/'scripts/source/nodes.json'))}
rows={}
for line in open(R/'scripts/lessons.tsv'):
 p=line.rstrip().split('\t');assert len(p)==6,(len(p),p);rows[p[0]]=p[1:]
groupspec=[
 ('brain-wraps','Brain coverings','Brain', ['n4','n5','n6','n7']),
 ('dural-folds','Folds & venous drainage','Brain',['n8','n9','n10','n11']),
 ('brain-arteries','Brain blood supply','Brain',['n12','n13','n14','n15']),
 ('ventricles','Ventricles & fluid','Brain',['n17','n18','n19','n20','n21','n22']),
 ('cerebral-surface','Cerebral surface','Brain',['n24','n25','n26','n27','n28','n29']),
 ('lobes','Lobes & dividing grooves','Brain',['n30','n31','n32','n33','n37','n38','n39']),
 ('motor-sensory','Move & feel landmarks','Brain',['n34','n35','n36']),
 ('cerebellum','Cerebellum','Brain',['n40','n41','n42','n43']),
 ('white-bridges','Central white-matter arches','Brain',['n44','n45','n46','n52','n22']),
 ('diencephalon','Deep brain & glands','Brain',['n48','n49','n50','n51','n53','n54','n55']),
 ('brainstem','Brainstem & four bumps','Brain',['n57','n58','n59','n60','superior-colliculi','inferior-colliculi']),
 ('smell-sight','Smell & sight pathways','Cranial nerves',['n62','n63','n64','n65','n66','n67']),
 ('cranial-3-6','Cranial nerves III–VI','Cranial nerves',['n68','n69','n70','n71']),
 ('cranial-7-12','Cranial nerves VII–XII','Cranial nerves',['n72','n73','n74','n75','n76','n77']),
 ('cord-gray','Cord gray matter & horns','Spinal cord & neurons',['n79','n81','n83','n84','n85','n90']),
 ('cord-white','Cord pathways & roots','Spinal cord & neurons',['n80','n87','n88','n89','n91','n92','n93']),
 ('neuron-body','Neuron body & branches','Spinal cord & neurons',['n95','n96','n97','n98','n99']),
 ('neuron-insulation','Insulation & gaps','Spinal cord & neurons',['n100','n101','endoneurium']),
 ('eye-outside','Outside of the eye','Eye',['s5','s6','s7','s8','s9','s10']),
 ('tears','Tear drainage','Eye',['s12','s13','s14','s15']),
 ('eye-straight','Straight eye muscles & lid','Eye',['s17','s18','s19','s20','s21']),
 ('eye-oblique','Oblique eye muscles','Eye',['s22','s23']),
 ('eye-fluid','Eye spaces & fluids','Eye',['s25','s26','s27','s28','vitreous-humor']),
 ('eye-coats','Eye coats & focusing ring','Eye',['s30','s31','s33','s34','s35','s36']),
 ('eye-light','Light entry & retinal edge','Eye',['s37','s38','s39','s40','s41']),
 ('retina','Retinal landmarks & nerve','Eye',['s42','s43','s44','s45']),
 ('outer-ear','Outer ear','Ear',['s49','s50','s51','s52','s53']),
 ('middle-ear','Middle ear & ossicles','Ear',['s55','s56','s57','s58','s59']),
 ('ear-windows','Middle-ear muscles & windows','Ear',['s60','s61','s62','s63']),
 ('cochlea-spaces','Cochlea & its chambers','Ear',['s65','s66','s67','s68','s69']),
 ('hearing-cells','Hearing membranes & cells','Ear',['s70','s71','s72','s73','s74']),
 ('balance','Balance loops','Ear',['s75','s76','s77','s78','s79'])]
extras={
'superior-colliculi':['Superior colliculi','The upper pair of bumps on the dorsal midbrain, involved in visual orienting reflexes.','Find the upper two of the four posterior midbrain bumps, below the pineal region.','Superior means above; colliculi means small hills.','Superior hills help orient to sights.'],
'inferior-colliculi':['Inferior colliculi','The lower pair of bumps on the dorsal midbrain, involved in auditory processing.','Find the lower two of the four posterior midbrain bumps, nearer the cerebellum.','Inferior means below; colliculi means small hills.','Inferior hills help process sounds.'],
'endoneurium':['Endoneurium','Delicate connective tissue surrounding individual peripheral nerve fibers.','Identify the thin connective tissue around a single nerve fiber, not the myelin membrane itself.','Endo means within; neurium relates to nerves.','Endoneurium envelopes each individual fiber.'],
'vitreous-humor':['Vitreous humor','The transparent gel filling the large eye cavity behind the lens.','Identify the gel occupying the vitreous chamber; the chamber is the space and the humor is its contents.','Vitreous means glass-like; humor means fluid.','Big back chamber, glass-like gel.']}
rows.update(extras)
aliases={'n15':['Circle of Willis','Arterial circle of Willis'],'n31':['Lateral fissure'],'n32':['Parieto-occipital sulcus'],'n49':['Interthalamic adhesion'],'n51':['Mamillary body','Mammillary bodies'],'n53':['Pineal gland'],'n62':['Olfactory nerves','I Olfactory nerve'],'n65':['II Optic nerve'],'n68':['III Oculomotor nerve'],'n69':['IV Trochlear nerve'],'n70':['V Trigeminal nerve'],'n71':['VI Abducens nerve'],'n72':['VII Facial nerve'],'n73':['VIII Vestibulocochlear nerve'],'n74':['IX Glossopharyngeal nerve'],'n75':['X Vagus nerve'],'n76':['XI Accessory nerve'],'n77':['XII Hypoglossal nerve'],'n100':['Myelin sheath','Schwann cell'],'n101':['Nodes of Ranvier'],'s6':['Palpebra','Eyelids'],'s17':['Levator palpebrae superioris'],'s28':['Viterous chamber'],'vitreous-humor':['Viterous humor'],'s43':['Fovea centralis','Central fovea'],'s44':['Optic disk'],'s49':['Auricle'],'s52':['External acoustic meatus','External auditory canal','External acoustic canal'],'s55':['Auditory tube','Eustachian auditory tube'],'s56':['Ear bones'],'s62':['Fenestra vestibuli'],'s63':['Fenestra cochlea','Fenestra cochleae'],'s67':["Reissner membrane"],'s69':['Cochlear duct'],'s70':['Spiral organ'],'s74':['Auditory nerve','Vestibulocochlear nerve'],'s76':['Horizontal semicircular canal'],'s77':['Anterior semicircular canal'],'s79':['Ampulla']}
# Context suffixes are display aids, not required in an exam answer.
for k in ['n28','n29','n79','n80','s45','s74']:
 aliases.setdefault(k,[]).append(rows[k][0].split(' ·')[0])
# Explicit course examples for checklist subtargets missing their own source-menu item.
for k in ['superior-colliculi','inferior-colliculi']:nodes[k]=dict(nodes['n60'])
nodes['vitreous-humor']=dict(nodes['s28'])
# Endoneurium is defined by the checklist but absent from the course image menu.
# Teach it honestly in a concept card; do not invent a specimen pin.
nodes['endoneurium']={'buttons':[],'kind':'nervous'}
used=list(dict.fromkeys(k for _,_,_,ids in groupspec for k in ids))
lessons=[];groups=[]
for gid,title,unit,ids in groupspec:groups.append(dict(id=gid,title=title,unit=unit,ids=ids))
for k in used:
 name,location,recognize,decode,hook=rows[k];n=nodes[k];photos=[]
 for j,b in enumerate(n.get('buttons',[])):
  if 'local' not in b or any(p['src']==b['local'] for p in photos):continue
  im=Image.open(R/'public'/b['local']);w,h=im.size
  photos.append(dict(id=f'{k}-{j}',src=b['local'],original=b['original'],label=b.get('label',f'Course view {j+1}'),width=w,height=h,pin=None,quiz=False))
 source='https://content.byui.edu/file/'+ ('53352255-ee2f-4410-8f01-c72bde38944d/1/nervous-system-lab/' if n['kind']=='nervous' else 'a8fce727-c02c-4141-ae56-9d798f8eb48f/1/eyes-ears-lab/')
 lesson=dict(id=k,name=name,location=location,recognize=recognize,decode=decode,hook=hook,aliases=aliases.get(k,[]),photos=photos,source=source+'index.html',sourceText=source+('Pages/12_1_1_intro_nervous.html' if n['kind']=='nervous' else 'Pages/13_1_1_intro_special_senses.html'),script=f'[upbeat] {name.split(" ·")[0]}. {location} {recognize} {decode} [confident] Remember: {hook}')
 lessons.append(lesson)
json.dump(lessons,open(R/'src/data/lessons.json','w'),indent=2)
json.dump(groups,open(R/'src/data/groups.json','w'),indent=2)
print(len(lessons),'lessons',len(groups),'groups',sum(len(x['photos']) for x in lessons),'views')
