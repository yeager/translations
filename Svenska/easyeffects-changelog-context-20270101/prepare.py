from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
98:'EasyEffects ska inte längre krascha när användarens språkinställningar är felaktigt konfigurerade.',
152:'Rättade ett fel som kunde få insticksprogrammet Spectrum att krascha.',
174:'Beroende på värdena för ingångs- och utgångsförstärkning kunde motsvarande nivåstaplar hamna ur linje.',
193:'Rättade några segmenteringsfel som kunde inträffa när en profil för automatisk inläsning av förinställningar skapades eller förinställningar togs bort.',
}
changes=[];f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
for i,v in fix.items():
 e=p[i]
 if not e.msgid.endswith('.'): v=v.rstrip('.')
 assert e.msgstr and e.msgstr!=v
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
