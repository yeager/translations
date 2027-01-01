from pathlib import Path
import polib,json,hashlib
p=Path(__file__).parent
live=polib.pofile(str(p/'R-live.po'))
changes={
 'Equivalence Mass Table':('Tabell över sannolikhetsmassa för ekvivalens','R-koden använder texten som tabellrubrik för prior- och posterior-massa.'),
 'I ranges from %1$s to %2$s':('Intervallet I sträcker sig från %1$s till %2$s','I är intervallets beteckning.'),
 "I ranges from %1$s to %2$s on the Cohen's d scale":('Intervallet I sträcker sig från %1$s till %2$s på skalan för Cohens d','Förtydligar intervallets beteckning.'),
 "I ranges from %1$s to %2$s on the raw scale (corresponding to [%3$s, %4$s] on the Cohen's d scale)":('Intervallet I sträcker sig från %1$s till %2$s på ursprunglig skala (motsvarar [%3$s, %4$s] på skalan för Cohens d)','Förtydligar intervallets beteckning och behåller skalorna.'),
}
import re
focus=polib.POFile();focus.metadata=live.metadata;ledger=[]
for src,(target,reason) in changes.items():
 e,=[e for e in live if e.msgid==src and not e.obsolete]
 assert e.translated() and not e.fuzzy
 assert sorted(re.findall(r'%\d+\$s',src))==sorted(re.findall(r'%\d+\$s',target))
 ledger.append(dict(source=src,before=e.msgstr,after=target,reason=reason))
 e.msgstr=target;focus.append(polib.POEntry(msgid=src,msgstr=target))
live.save(str(p/'R-merged.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
(p/'baseline.sha256').write_text(hashlib.sha256((p/'R-live.po').read_bytes()).hexdigest()+'\n')
