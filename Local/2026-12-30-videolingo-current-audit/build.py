from pathlib import Path
import json,re,collections,polib,csv
r=Path(__file__).parent
en=json.loads((r/'main-en.json').read_text());old=json.loads((r/'pr-sv.json').read_text())
missing=[k for k in en if k not in old]
translations=(r/'translations.txt').read_text().splitlines()
assert len(missing)==len(translations)
new=dict(zip(missing,translations))
new['Install the VideoLingo dependencies']='Installera VideoLingos beroenden'
new.update({
'VoxCPM Service Settings':'Anslutning',
'VoxCPM Voice Settings':'Röstläge',
'VoxCPM Default Voice':'Standardröst',
'VoxCPM Default Voice Caption':'Använd modellens inbyggda röst',
'VoxCPM Voice Clone':'Röstkloning',
'VoxCPM Voice Clone Caption':'Klona en röst från referensljud utan att ange en transkription',
'VoxCPM High-fidelity Clone':'Hög ljudtrohet',
'VoxCPM High-fidelity Clone Caption':'Använd referensljud och dess transkription för att bevara rösten och talstilen',
'VoxCPM Mode Help':'Standardröst skickar bara text. Röstkloning använder det matchande källklippet utan att kräva en transkription. Hög ljudtrohet skickar även den automatiskt igenkända transkriptionen av källklippet. Transkriptionens träffsäkerhet påverkar talets kvalitet.',
'VoxCPM Reference Audio':'Referensljud',
'VoxCPM Reference Audio Help':'Ladda upp ett klipp för att använda dess röst i hela videon. WAV, MP3, FLAC och M4A stöds. Bara de första 120 sekunderna används. Lämna tomt för att automatiskt använda varje matchande källsegment.',
'VoxCPM Reference Audio Ready':'Det uppladdade referensljudet används.',
'VoxCPM Automatic Reference Audio':'Om inget klipp laddas upp används det matchande källsegmentet automatiskt.',
'Clear VoxCPM Reference Audio':'Rensa referensljud',
'VoxCPM Reference Audio Saved':'Referensljudet har sparats och normaliserats.',
'VoxCPM Reference Audio Error':'Det gick inte att bearbeta referensljudet: {error}',
'VoxCPM Reference Transcript':'Matchande transkription',
'VoxCPM Reference Transcript Help':'Ange de exakta orden som sägs i det uppladdade referensklippet. Detta används bara för hög ljudtrohet. Om inget klipp laddas upp används den igenkända transkriptionen för varje källsegment.',
'VoxCPM Reference Transcript Placeholder':'Klistra in de exakta orden som sägs i referensljudet',
'VoxCPM Reference Transcript Required':'Ett referensklipp har laddats upp. Hög ljudtrohet kräver också dess exakta transkription.',
})
out={k:old[k] if k in old else new[k] for k in en}
reviewed=json.loads((r/'language-followup.json').read_text())
assert set(reviewed)<=set(en)
out.update(reviewed)

# Keep the interface label used by the source while translating explanatory prose.
out['whisperx {version} is ready. Select it under Local ASR Backend in the sidebar.']='whisperx {version} är klart. Välj det under Lokal taligenkänningsmotor i sidofältet.'
pat=re.compile(r'(?<!\{)\{[\w.]+(?:![rsa])?(?::[^{}]+)?\}(?!\})')
issues=[]
for k,v in out.items():
 if not v or collections.Counter(pat.findall(en[k]))!=collections.Counter(pat.findall(v)):issues.append(k)
assert not issues,issues
(r/'sv.proposed.json').write_text(json.dumps(out,ensure_ascii=False,indent=4)+'\n')
with (r/'changes.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['status','key','swedish'])
 for k in missing:w.writerow(['added',k,out[k]])
 for k in reviewed:
  if k in old and old[k]!=out[k]:w.writerow(['modified',k,out[k]])
 for k in old:
  if k not in en:w.writerow(['removed',k,old[k]])
p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for k in dict.fromkeys(missing+list(reviewed)):p.append(polib.POEntry(msgid=en[k],msgstr=out[k]))
p.save(str(r/'delta.po'));(r/'text.txt').write_text('\n'.join(out[k] for k in dict.fromkeys(missing+list(reviewed))))
print('Keys',len(out),'added',len(missing),'removed',len(old.keys()-en.keys()),'placeholder errors',len(issues))
