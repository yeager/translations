import polib
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p.parent/'neoipc-reports-sv-audit/catalog.po'))
matches=[e for e in live if e.msgid.startswith('The following summary presents key surveillance metrics for this report.')]
assert len(matches)==1
e=matches[0]
assert e.msgstr.count('anger den den exakta nämnaren')==1
target=e.msgstr.replace('anger den den exakta nämnaren','anges den exakta nämnaren')
out=polib.POFile();out.metadata=live.metadata
out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=target,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'));(p/'text.txt').write_text(target+'\n')
