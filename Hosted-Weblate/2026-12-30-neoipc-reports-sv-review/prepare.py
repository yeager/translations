import polib
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
translations={
 'Review copy of {date}. Preliminary figures. Not for distribution or citation.':'Granskningskopia från {date}. Preliminära siffror. Får inte spridas eller citeras.',
 '{title} (Review Copy)':'{title} (granskningskopia)',
}
out=polib.POFile();out.metadata=live.metadata
for source,target in translations.items():
 matches=[e for e in live if e.msgid==source and not e.obsolete]
 assert len(matches)==1 and not matches[0].translated()
 e=matches[0]
 out.append(polib.POEntry(msgid=source,msgstr=target,msgctxt=e.msgctxt,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'));(p/'text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
