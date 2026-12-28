import json,polib
fix={
238872499:"Hämtat från switchens vidarebefordringstabell, där enhetens MAC-adress syntes bakom en av portarna. Enheten kan finnas längre bort än vid en direkt kabelanslutning.",
238872503:"En person angav att enheten finns i andra änden av portens länk.",
238873026:"En Wi-Fi-radio. På en åtkomstpunkt visar L2 de anslutna enheterna som radions trådlösa klienter."
}
rows={x['id']:x for x in json.load(open('scanopy-338-checks.json'))}
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
out=[]
for id,t in fix.items():
 x=rows[id];out.append({'url':x['url'],'source':x['source'][0],'before':x['target'][0],'after':t})
 p.append(polib.POEntry(msgid=x['source'][0],msgstr=t))
p.save('scanopy-339-qa.po');json.dump(out,open('scanopy-339-plan.json','w'),ensure_ascii=False,indent=2)
