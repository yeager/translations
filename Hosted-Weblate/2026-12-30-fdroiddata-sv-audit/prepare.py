import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
targets={
 200:'Insticksmodul för taggredigering i Vanilla Music',
 201:'Insticksmodul för att hämta omslagsbilder till Vanilla Music',
 202:'Insticksmodul för att söka låttexter i Vanilla Music',
 203:'Insticksmodul för att hämta metadata till Vanilla Music',
 632:'SIP-telefon (VoIP)',
 667:'Modul för MAXS',
}
out=polib.POFile();out.metadata=live.metadata;delta=[]
for i,t in targets.items():
 e=live[i];assert e.msgstr and not e.msgid_plural and e.msgstr!=t
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':t})
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'review-text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
