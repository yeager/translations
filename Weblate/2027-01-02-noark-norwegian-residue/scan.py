import polib,re,json
from pathlib import Path
p=polib.pofile('original.po')
# Distinctive Norwegian words, excluding shared words and code markup.
words=r'\b(?:ikke|eller?så|gjennom|hvilke|hvilken|hvilket|sammen|samtidig|opplysninger|oppgitt|tilgjengelig|tilgjengelige|behandlingstid|behandlingstiden|saksbehandler|saksbehandlere|saksbehandlere|saksbehandlingen|arkivverket|arkivdeler|arkivdelen|arkivert|dokumentene|dokumenter|mottatt|sendt|gjeldende|gjeldende|påkrevd|påkrevet|nødvendig|brukeren|brukerne|brukar|velges|velje|lagres|lagret|opprettes|opprettet|slettes|slettet|bevares|bevart|overføres|overført|finnes|finnes|søkjer|søkeresultat|løpende|løp|regelverket|tilhørende|tilhøyrer|gjeld|ansvarlig|ansvarlege|skjemaet|skjemaene|endringer|endringene|endring|hendelser|hendelsen|bevaring|bevaringsplan)\b'
rx=re.compile(words,re.I)
clean=lambda s:re.sub(r'``.*?``|https?://\S+|<[^>]*>|\{[^}]*\}', ' ',s)
a=[]
for i,e in enumerate(p):
 t=clean(e.msgstr);hits=sorted(set(rx.findall(t)),key=str.casefold)
 if hits:a.append({'index':i,'hits':hits,'source':e.msgid,'target':e.msgstr})
Path('findings.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))
print('entries',len(p),'candidates',len(a))
