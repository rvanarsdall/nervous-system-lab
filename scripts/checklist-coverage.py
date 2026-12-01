from pypdf import PdfReader
from pathlib import Path
import json,re,difflib
R=Path(__file__).resolve().parents[1];ls=json.load(open(R/'src/data/lessons.json'))
terms=[]
for p in PdfReader(R/'scripts/source/byui-exam4.pdf').pages[1:]:
 for l in p.extract_text().splitlines():
  if any(l.strip().startswith(c) for c in ['•','','']):terms.append(l.strip().lstrip('• ').strip())
def norm(s):return re.sub('[^a-z]','',s.lower())
overrides={'Arterial Circle (Circle of Willis)':'n15','Lateral Sulcus (or Fissure)':'n31','I. Olfactory Nerves':'n62','Central Fovea (Fovea Centralis)':'s43','Pinna (Auricle)':'s49','External Auditory (Acoustic) Meatus':'s52','Tympanic Membrane (Called the':'s53','Eustachian (Auditory) Tube':'s55','Auditory Ossicles (Ear Bones)':'s56','Stapediius Muscle':'s61','Fenestra Vestibuli (Oval Window)':'s62','Fenestra Cochlea (Round Window)':'s63','Sccala Media (Cochlear Duct)':'s69','Organ of Corti (Sprial Organ)':'s70','Vestibulocochlear (Auditory) Nerve':'s74','Ampullae (Plural); we say Ampulla if it is':'s79'}
used=set();coverage=[]
for term in terms:
 choices=[l for l in ls if l['id'] not in used and norm(term) in [norm(l['name'].split(' ·')[0]),*[norm(a) for a in l['aliases']]]]
 id=overrides.get(term) or (choices[0]['id'] if choices else None)
 if not id:print('UNMAPPED',term);continue
 used.add(id);coverage.append(dict(checklistTerm=term,lessonId=id))
assert len(coverage)==159
json.dump(coverage,open(R/'src/data/checklist-coverage.json','w'),indent=2)
print('159 checklist entries mapped; additional lesson:',[l['name'] for l in ls if l['id'] not in used])
