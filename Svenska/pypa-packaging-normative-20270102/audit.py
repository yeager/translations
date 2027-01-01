from pathlib import Path
import polib,re,json
p=Path(__file__).resolve().parent
po=polib.pofile(str(p/'live.po'))
flags=[]
for e in po:
 t=e.msgstr or ' '.join(e.msgstr_plural.values())
 if re.search(r'\b(must|shall|required|mandatory)\b',e.msgid,re.I) and re.search(r'\b(bör|rekommenderas|kan)\b',t,re.I) and not re.search(r'\b(måste|ska|skall|krävs|krav|kräver|obligatorisk|behöver|nödvändig|får inte)\w*\b',t,re.I):
  flags.append({'source':e.msgid,'target':t})
(p/'normative-findings.json').write_text(json.dumps(flags,ensure_ascii=False,indent=2)+'\n')
print(len(po),'entries',len(flags),'heuristic flags')
