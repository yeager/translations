import json
from pathlib import Path
import polib

edits = {
 'announcement5': [
  ('Men jag gläder mig åt att denna dag, på 25-årsdagen av Omnichannels grundande, få meddela att …', 'Det gläder mig dock att denna dag, på 25-årsdagen av Omnichannels grundande, få meddela att …'),
  ('TUXEMON HAR TÄMJTS!', 'TUXEMON ÄR UNDER KONTROLL!'),
 ],
 'theinfo': [('Åh! Var har jag mina manér?', 'Åh! Var tog mitt hyfs vägen?')],
 'a_serious_discussion': [('Åh, var har jag mina manér!', 'Åh, var tog mitt hyfs vägen!')],
 'spyder_omnichannel_radioannounce': [
  ('Det här är FUD Radio. Här är DJ Worm och min bisittare', 'Det här är FUD Radio. Jag är DJ Worm och här är min medprogramledare'),
  ('Jaså, en konspiration säger du?', 'Jaså, en konspiration, säger du?'),
 ],
 'spyder_dragonscave_mallory3': [
  ('och vi hade fått behålla den om inte den förargliga ungen hade stört våra planer.', 'och vi skulle ha fått behålla den om inte den förargliga ungen hade stört våra planer.'),
 ],
 'spyder_wayfarer_granny': [('ena stunden var min Cairfrey frisk, nästa var den sjuk!', 'ena stunden var min Cairfrey frisk, nästa var den sjuk!')],
}
paths=[Path('catalog.po'),Path('delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po')]
catalogs=[polib.pofile(str(p)) for p in paths]
changes=[]
for key,pairs in edits.items():
 for old,new in pairs:
  if old==new: continue
  if all(cat.find(key) is not None and new in cat.find(key).msgstr for cat in catalogs):
   continue
  for cat in catalogs:
   e=cat.find(key)
   assert e is not None and e.msgstr.count(old)==1, (key,old)
   e.msgstr=e.msgstr.replace(old,new)
  changes.append(dict(message_id=key,before=old,after=new,reason='Dialogens grammatik och betydelse jämförda med engelsk källtext'))
for path,cat in zip(paths,catalogs):cat.save(str(path))
if not changes:
 print('Redan rättat')
 raise SystemExit(0)
p=Path('corrections.json'); data=json.loads(p.read_text());data.extend(changes);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print('Rättningar',len(changes))
