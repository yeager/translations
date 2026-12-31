import pathlib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'sv.json').read_bytes();sv=json.loads(raw);en=json.loads((r/'en.json').read_bytes())
changes={
 'permdesc_accessCoarseLocation':'Den här appen kan få åtkomst till din ungefärliga plats från platstjänster när appen används. Enhetens platstjänster måste vara aktiverade för att appen ska få åtkomst till platsinformation.',
 'permdesc_accessFineLocation':'Den här appen kan få åtkomst till din exakta plats från platstjänster när appen används. Enhetens platstjänster måste vara aktiverade för att appen ska få åtkomst till platsinformation. Detta kan öka batteriförbrukningen.',
 'permdesc_startForegroundServicesFromBackground':'Tillåter att en tillhörande app startar förgrundstjänster när appen är i bakgrunden.',
 'permlab_startForegroundServicesFromBackground':'starta förgrundstjänster när appen är i bakgrunden',
 'permdesc_accessLocationExtraCommands':'Tillåter att appen använder extra kommandon för platskällor. Detta kan göra det möjligt för appen att störa GPS eller andra platskällor.',
 'permlab_accessLocationExtraCommands':'använda extra kommandon för platskällor',
}
ledger=[]
for k,after in changes.items():
 path='permissions.'+k;a=sv['permissions'];before=a[k];a[k]=after
 ledger.append(dict(key=path,source=en['permissions'][k],before=before,after=after))
(r/'submitted.json').write_text(json.dumps(sv,ensure_ascii=False,indent=4)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
