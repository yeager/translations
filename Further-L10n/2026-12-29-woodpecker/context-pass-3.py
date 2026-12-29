from pathlib import Path
import json,csv
root=Path(__file__).resolve().parent
f=root/'sv.json'
catalog=json.loads(f.read_text())
source=json.loads((root/'upstream/web/src/assets/locales/en.json').read_text())
fixes={
'forge_managed_by_env':'Den primära kodvärden styrs av miljövariabler. Vid omstart återgår kodvärden till inställningarna i miljövariablerna.',
'repo.pipeline.debug.metadata_exec_desc':'Ladda ned metadata för pipelinen och kör sedan pipelinen lokalt. Då kan du åtgärda problem och testa ändringar innan du checkar in dem. Woodpeckers CLI måste vara installerat lokalt i samma version som servern.',
'admin.settings.users.admin.admin_warning':'Den här användaren anges i miljövariabeln WOODPECKER_ADMIN. Om administratörsbehörigheten återkallas här gäller det bara till nästa serveromstart. Ta även bort användaren ur miljövariabeln för att återkalla behörigheten permanent.',
'repo.settings.general.cancel_prev.desc':'När en vald händelse inträffar avbryts väntande och pågående pipelines för samma händelse innan nästa pipeline startas.',
'admin.settings.orgs.delete_confirm':'Vill du verkligen ta bort den här organisationen? Då tas också alla kodförråd som organisationen äger bort.',
'forge_delete_confirm':'Vill du verkligen ta bort den här kodvärden? Då tas även dess kodförråd, användare och pipelines bort.',
}
def locate(obj,key):
 parts=key.split('.')
 for p in parts[:-1]:obj=obj[p]
 return obj,parts[-1]
rows=[]
for k,new in fixes.items():
 a,x=locate(catalog,k); b,y=locate(source,k)
 rows.append((k,b[y],a[x],new));a[x]=new
f.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
with (root/'context-pass-3.tsv').open('w',newline='') as out:
 w=csv.writer(out,delimiter='\t');w.writerow(['key','source','previous','revised']);w.writerows(rows)
