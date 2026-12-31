import pathlib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'sv.json').read_bytes();sv=json.loads(raw);en=json.loads((r/'en.json').read_bytes())
changes={
 'antifeatures.NSFW':'Den här appen innehåller material som inte bör spridas eller visas överallt',
 'antifeatures.NonFreeNet':'Den här appen främjar användningen av eller är helt beroende av en icke-fri nätverkstjänst',
 'package.signed_by_developer':'Den byggs och signeras av den ursprungliga utvecklaren och garanteras motsvara <a href="{{ source_code_url }}">det här källkodsarkivet</a>.',
 'package.signed_by_fdroid':'Den byggs och signeras av F-Droid och garanteras motsvara <a href="{{ source_code_url }}">det här källkodsarkivet</a>.',
 'package.built_by_fdroid':'Den byggs av F-Droid och garanteras motsvara <a href="{{ source_code_url }}">det här källkodsarkivet</a>.',
}
ledger=[]
for path,after in changes.items():
 a,b=path.split('.');before=sv[a][b];sv[a][b]=after
 ledger.append({'key':path,'source':en[a][b],'before':before,'after':after})
(r/'submitted.json').write_text(json.dumps(sv,ensure_ascii=False,indent=4)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
