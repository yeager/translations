import pathlib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'sv.json').read_bytes();sv=json.loads(raw);en=json.loads((r/'en.json').read_bytes())
changes={
 'permissions.permdesc_mediaLocation':'Tillåter att appen läser platsinformation i din mediesamling.',
 'permissions.permlab_mediaLocation':'läs platsinformation i din mediesamling',
}
ledger=[]
for path,after in changes.items():
 a,b=path.split('.');before=sv[a][b];sv[a][b]=after
 ledger.append({'key':path,'source':en[a][b],'before':before,'after':after})
(r/'submitted.json').write_text(json.dumps(sv,ensure_ascii=False,indent=4)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
