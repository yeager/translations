from pathlib import Path
import json,sys
source=Path(sys.argv[1])
out=Path(__file__).resolve().parent
data=json.loads((source/'strings.sv.json').read_text())
fixes={
 'antifeatures.NSFW':'Den här appen innehåller material som inte bör spridas eller visas allmänt',
 'antifeatures.NonFreeNet':'Den här appen främjar en icke-fri nätverkstjänst eller är helt beroende av en sådan tjänst',
 'permissions.permdesc_accessImsCallService':'Tillåter att appen använder IP-multimediesystemet (IMS) för att ringa samtal utan åtgärd från dig.',
 'permissions.permlab_accessImsCallService':'åtkomst till IMS-tjänsten för samtal',
 'permissions.permdesc_accessLastKnownCellId':'Tillåter att appen får åtkomst till den senast kända cellidentiteten som telefonifunktionen tillhandahåller.',
 'permissions.permlab_accessLastKnownCellId':'Åtkomst till senast kända cellidentitet.',
 'permissions.permdesc_disableKeyguard':'Tillåter att appen inaktiverar skärmlåset och tillhörande lösenordsskydd. Telefonen kan till exempel inaktivera skärmlåset vid ett inkommande samtal och aktivera det igen när samtalet avslutas.',
}
report=[]
for path,target in fixes.items():
 keys=path.split('.');node=data
 for k in keys[:-1]:node=node[k]
 k=keys[-1];report.append({'key':path,'before':node[k],'after':target});node[k]=target
for key in ('permdesc_accessCoarseLocation','permdesc_accessFineLocation'):
 n=data['permissions'];before=n[key];n[key]=before.replace('Platstjänster för enheten måste vara aktiverat','Platstjänsterna på enheten måste vara aktiverade').replace('åtkomst till plats.','åtkomst till din plats.')
 assert n[key]!=before
 report.append({'key':'permissions.'+key,'before':before,'after':n[key]})
(out/'strings.sv.json').write_text(json.dumps(data,ensure_ascii=False,indent=4)+'\n')
(out/'changes.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
