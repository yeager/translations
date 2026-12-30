import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
targets={
 581:'Aktiv uppsättning (working set)',
 582:'En uppsättning :term:`distributioner <Distribution Package>` som är tillgängliga för import. Det är distributionerna på sökvägen i variabeln ``sys.path``. För varje projekt kan högst en :term:`distribution <Distribution Package>` ingå i uppsättningen.'
}
out=polib.POFile();out.metadata=live.metadata;delta=[]
for i,t in targets.items():
 e=live[i];assert 'read-only' not in e.flags and e.msgstr!=t
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':t})
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'review-text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
