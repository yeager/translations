from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
live=json.loads(download('nelson','translations','en'))
old=json.loads((p.parent/'nelson-sv-web-20261231/source.json').read_text())
assert live==old,'Weblate source changed; reconcile first'
sv=json.loads((p.parent/'nelson-sv-web-20261231/sv-refined.json').read_text())
root=p.parent/'nelson-source-coverage-20270101'
methods=json.loads((root/'methods.json').read_text())
translated=json.loads((root/'translations.json').read_text())
fixes={
'Conversion to logical from sparse integer is not possible.':'Det går inte att konvertera ett glest heltal till ett logiskt värde.',
'Error calling property.':'Fel vid anrop till egenskapen.',
'Matrix is rank deficient to machine precision:':'Matrisen har inte full rang med maskinprecision:',
'Numbers representing integers greater than or equal to flintmax might not be represented exactly as double-precision floating-point values.':'Heltal som är större än eller lika med flintmax kanske inte kan representeras exakt som flyttalsvärden med dubbel precision.',
'Permission denied.':'Behörighet saknas.',
'Unable to parse numeric value at row %d, column %d.':'Det går inte att tolka talvärdet på rad %d, kolumn %d.',
'Write failed.':'Det gick inte att skriva.',
'argument list or statement list following function name :':'argumentlista eller satslista efter funktionsnamnet:',
'axes graphics object expected.':'Ett grafiskt axelobjekt förväntas.',
'figure or axes handle expected.':'En referens till en figur eller ett axelobjekt förväntas.',
}
changes=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 assert k in live and methods[k]=='reviewed-override'
 if sv[k]==v:continue
 changes.append({'source':k,'before':sv[k],'after':v})
 sv[k]=v
 po.append(polib.POEntry(msgid=k,msgstr=v))
assert sv.keys()==live.keys()
(p/'sv-candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Source keys',len(live),'reviewed updates',len(changes))
