import json,sys,pathlib,yaml,subprocess
root=pathlib.Path(sys.argv[1])
ledger=pathlib.Path(sys.argv[2])
rows=[json.loads(s) for s in ledger.read_text().splitlines()]
def flat(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from flat(v,(p+'.' if p else '')+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from flat(v,(p+'.' if p else '')+str(i))
    else: yield p,x
cache={f:dict(flat(yaml.safe_load((root/f).read_text())['sv'])) for f in {r['file'] for r in rows}}
differences=[]
for r in rows:
    actual=cache[r['file']].get(r['id'])
    if actual!=r['sv']:
        differences.append(dict(file=r['file'],key=r['id'],source=r['en'],ledger=r['sv'],pr=actual))
expected={( 'config/locales/map_notes.sv.yml','shared_links.map_notes_toggle.hint'): 'Visar texten och tiden för anteckningar om den här perioden, men inte var de skrevs. Anteckningar du skriver senare om perioden visas också.'}
unexpected=[d for d in differences if expected.get((d['file'],d['key']))!=d['pr']]
head=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
report=dict(head=head,files=len(cache),reviewed_pairs=len(rows),matching=len(rows)-len(differences),differences=differences,unexpected=unexpected)
print(json.dumps(report,ensure_ascii=False,indent=2))
if unexpected:sys.exit(1)
