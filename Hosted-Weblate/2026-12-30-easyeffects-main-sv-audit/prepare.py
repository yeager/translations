import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
targets={
 240:'Beräkna medelvärdet av den vänstra och den högra ingångssignalen och bearbeta det med en enda DPDFNet-instans i stället för två. Det kan minska processorbelastningen avsevärt för monomikrofoner. Båda utgångskanalerna får samma ljud och stereoseparationen går förlorad.',
 802:'Slå på eller av global förbikoppling'
}
out=polib.POFile();out.metadata=live.metadata;delta=[]
for i,t in targets.items():
 e=live[i];assert e.msgstr!=t and not e.msgid_plural
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':t})
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'review-text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
