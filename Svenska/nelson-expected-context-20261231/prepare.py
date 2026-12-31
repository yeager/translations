from pathlib import Path
import json,re,collections
r=Path(__file__).resolve().parent
src=Path(__file__).resolve().parent.parent/'nelson-sv-web-20261231'
rows=json.loads((src/'ledger.json').read_text())
phrases={
'2D matrix':'En tvådimensionell matris',
'cell of existing filenames':'En cell med befintliga filnamn',
'cell of string':'En cell med strängar',
'cell or string array':'En cellarray eller en strängarray',
'column vector':'En kolonnvektor',
'existing filename':'Ett befintligt filnamn',
'real integer value scalar':'En reell heltalsskalär',
'scalar':'En skalär',
'scalar integer value':'En heltalsskalär',
'valid build configuration value':'Ett giltigt konfigurationsvärde för bygget',
'valid c_flags configuration value':'Ett giltigt konfigurationsvärde för c_flags',
'valid cxx_flags configuration value':'Ett giltigt konfigurationsvärde för cxx_flags',
'valid destination directory':'En giltig målkatalog',
'valid destination library name':'Ett giltigt namn på målbiblioteket',
'valid filename':'Ett giltigt filnamn',
'valid function':'En giltig funktion',
'valid function handle':'Ett giltigt funktionshandtag',
'valid function name':'Ett giltigt funktionsnamn',
'valid generator':'En giltig generator',
'valid generator name':'Ett giltigt generatornamn',
'valid list of c/cpp files':'En giltig lista med C/C++-filer',
'valid list of define':'En giltig lista med definitioner',
'valid list of external libraries':'En giltig lista med externa bibliotek',
'valid list of includes directories':'En giltig lista med inkluderingskataloger',
'valid range':'Ett giltigt intervall',
'valid variable name':'Ett giltigt variabelnamn',
'vector':'En vektor',
'.m filename extension':'Filändelsen .m',
'absolute path':'En absolut sökväg',
'existing module root path':'En befintlig rotsökväg för modulen',
'numeric 2-D matrix':'En tvådimensionell numerisk matris',
'numeric matrix':'En numerisk matris',
'row vector':'En radvektor',
}
changes=[]
for x in rows:
 s=x['source'];m=re.fullmatch(r'(?:A|An) (.+) expected\.',s)
 target=None
 if m and m[1] in phrases:target=phrases[m[1]]+' förväntades.'
 m=re.fullmatch(r'Input argument (#\d+): (.+) expected\.',s)
 if m and m[2] in phrases:target=f'Indataargument {m[1]}: '+phrases[m[2]].lower()+' förväntas.'
 if target and target!=x['target']:
  changes.append({'source':s,'before':x['target'],'after':target})
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('Granskade ändringar',len(changes))
