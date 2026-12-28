import json,polib
fix={
238837413:'Det går inte att ta bort det sista villkoret i en grupp. Ta bort gruppen i stället.',
238837901:'Det gick inte att spara regeln',
}
rows={x['id']:x for x in json.load(open('nextcloud-budget-341-checks.json'))}
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
out=[]
for id,t in fix.items():
 x=rows[id];out.append({'url':x['url'],'source':x['source'][0],'before':x['target'][0],'after':t})
 p.append(polib.POEntry(msgid=x['source'][0],msgstr=t))
p.save('budget-341-qa.po');json.dump(out,open('budget-341-plan.json','w'),ensure_ascii=False,indent=2)
