from pathlib import Path
import json,re,collections
p=Path(__file__).parent
rows=json.loads((p/'inputs/pairs.json').read_text())
changes=[]
for r in rows:
 key=r['key']
 for form in ['one','other']:
  f=r[form];before=f['swedish'];count='{{count, number}}'
  if key=='folderRule.withdrawNote':
   noun='kreditering' if form=='one' else 'krediteringar'
   after=f'Ångrar {count} {noun} som regeln lade till och tillämpar sedan regeln på det aktuella urvalet.'
  elif key=='javSelection.wantConfirm':
   noun='vald video' if form=='one' else 'valda videor'
   after=f'Lägger till {count} {noun} i Önskade.'
  elif key=='scanFetch.doneToast':
   noun='kod' if form=='one' else 'koder'
   after=f'Skanning och hämtning klar. Identifierade {noun}: {count}. Videor med metadata: {{{{candidates, number}}}}. Automatiskt sparade poster: {{{{autoApplied, number}}}}.'
  elif key=='scanFetch.receipt':
   noun='fil' if form=='one' else 'filer'
   after=f'Skannade {noun}: {count}. Identifierade koder: {{{{identified, number}}}}. Videor med metadata: {{{{candidates, number}}}}. Automatiskt sparade poster: {{{{autoApplied, number}}}}.'
  elif key=='scanFetch.profilesFilled':
   after=f'Profiler för skådespelerskor kompletterade. Alias: {count}. Avatarer: {{{{avatars}}}}.'
  elif key=='completionPrompt.done':
   after=f'Kompletteringen är klar. Hämtade omslag: {count}. Skapade förhandsvisningar: {{{{previews}}}}.'
  else:continue
  tokens=lambda s:collections.Counter(re.findall(r'\{\{\s*([^},\s]+)',s))
  assert tokens(f['source'])==tokens(after),(key,form)
  if after!=before:
   changes.append(dict(component=r['component'],key=key,form=form,source=f['source'],before=before,after=after))
   f['swedish']=after
(p/'inputs/pairs.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(rows),'pluralpar,',len(changes),'ändrade former')
