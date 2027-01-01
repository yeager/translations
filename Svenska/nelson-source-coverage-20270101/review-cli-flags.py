from pathlib import Path
import json,re
p=Path(__file__).parent
o=json.loads((p/'reviewed-overrides.json').read_text())
m=json.loads((p/'methods.json').read_text())
fixes={
"'--url' and '--port' options require web mode.":'Alternativen ”--url” och ”--port” kräver webbläge.',
'--gui and --cli are mutually exclusive.':'--gui och --cli kan inte användas samtidigt.',
'BuildOptions accepts only the optional --explain-link argument.':'BuildOptions godtar endast det valfria argumentet --explain-link.',
'Missing value after --runtime.':'Värde saknas efter --runtime.',
'Missing value after --support-package.':'Värde saknas efter --support-package.',
'QML windows require the Qt desktop (nelson --gui): this desktop does not run the interpreter on the Qt GUI thread.':'QML-fönster kräver Qt-skrivbordet (nelson --gui). Det här skrivbordet kör inte tolken i Qt:s GUI-tråd.',
}
for k,v in fixes.items():
 assert k in m,k
 o[k]=v
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
(p/'cli-flag-followup.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(fixes))
