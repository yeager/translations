from pathlib import Path
import json
p=Path(__file__).resolve().parent/'proposed/frontend/src/lang/sv-SE.json'
d=json.loads(p.read_text())
d.update({
 'downStack':'Stoppa och ta bort containrar och nätverk',
 'Downed':'Containrar och nätverk borttagna',
 'LongSyntaxNotSupported':'Den här redigeraren stöder inte långformen av syntaxen. Använd YAML-redigeraren.',
})
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
