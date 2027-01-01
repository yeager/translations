from pathlib import Path
import json,re,collections,polib
p=Path(__file__).parent
root=p.parent/'nelson-source-coverage-20270101'
def read(n):return json.loads((root/n).read_text())
def write(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
cache=read('translations.json');methods=read('methods.json');overrides=read('reviewed-overrides.json')
fixes={
"Decompositions of type 'qr' are not supported.":'Dekompositioner av typen ”qr” stöds inte.',
"Disk decomposition count must be 0, 4, 6, or 8.":'Antalet diskdekompositioner måste vara 0, 4, 6 eller 8.',
"Invalid decomposition option.":'Ogiltigt alternativ för dekomposition.',
"Only supported for decompositions of type 'qr'.":'Stöds endast för dekompositioner av typen ”qr”.',
"Preconditioner factorization failed.":'Faktoriseringen av förkonditioneraren misslyckades.',
"QZ decomposition failed.":'QZ-dekompositionen misslyckades.',
"Schur decomposition failed.":'Schur-dekompositionen misslyckades.',
"The eigenfunction index must be a positive integer.":'Egenfunktionsindexet måste vara ett positivt heltal.',
}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 assert k in cache
 if cache[k]==v:continue
 changes.append(dict(source=k,before=cache[k],after=v))
 cache[k]=v;methods[k]='reviewed-override';overrides[k]=v
 focus.append(polib.POEntry(msgid=k,msgstr=v))
for n,obj in [('translations.json',cache),('methods.json',methods),('reviewed-overrides.json',overrides)]:write(root/n,obj)
for src in root.glob('*en_US.json'):
 data=json.loads(src.read_text())
 result={k:cache[v or k] for k,v in data.items()}
 assert result.keys()==data.keys()
 write(root/src.name.replace('en_US','sv_SE'),result)
write(p/'changes.json',changes)
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Reviewed',len(changes),'messages; remaining',sum(v=='machine-review-required' for v in methods.values()))
