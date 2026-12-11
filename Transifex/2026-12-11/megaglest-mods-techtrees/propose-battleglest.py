import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
base=[r for r in rows if r['resource']=='battleglest' and not r['translated']]
T={
'battleglest':'Battleglest','fur':'päls','textile':'textil','bronze':'brons','runes':'runor','holy runes':'heliga runor','dark runes':'mörka runor','blessing':'välsignelse','creep':'kryp','physical':'fysisk','darkness':'mörker','my deathtime':'Tid till återupplivning',
'creeps':'Kryp','creep':'kryp','creep_':'kryp','healcircle':'Basförsvarare','mega creep':'Megakryp','lvl 1':'Nivå 1','lvl 2':'Nivå 2','lvl 3':'Nivå 3','lvl 4':'Nivå 4','lvl 5':'Nivå 5','lvl 6':'Nivå 6','lvl 7':'Nivå 7','lvl 8':'Nivå 8','lvl 9':'Nivå 9','lvl 10':'Nivå 10','angriff':'Anfall','view':'Sikt','creeps neutral':'Neutrala kryp','bug':'Skalbagge','hydra':'Hydra','portal':'Portal','attack stopped':'Stoppa anfall','tingorn':'Tingorn','creeps rot':'Röda kryp','heros':'Hjältar',
'armour of the woods':'Skogarnas rustning','aros boots':'Aros stövlar','aros ring':'Aros ring','azoth':'Azoth','basic boots':'Enkla stövlar','basic wand':'Enkel trollstav','boots of speed':'Hastighetsstövlar','burning boots':'Brinnande stövlar','dagger':'Dolk','defence boots':'Försvarsstövlar','elixir of life':'Livselixir','glittering wand':'Glittrande trollstav','legendary sword':'Legendariskt svärd','light armour':'Lätt rustning','philosophers stone':'De vises sten','ring of mist':'Dimring','runed boots':'Runristade stövlar','soul ring':'Själens ring',
'beehive':'Bikupa','attack off':'Stäng av attack','attack on':'Aktivera attack','fireaura':'Eldaura','iceaura':'Isaura','rain diamond':'Regndiamant','shop':'Butik','relicts':'Reliker','boots':'Stövlar','armor':'Rustning','magic items':'Magiska föremål','melee items':'Närstridsföremål','shop armor':'Rustningsbutik','back':'Tillbaka','shop boots':'Stövelbutik','shop energy':'Energibutik','shop life':'Hälsobutik','shop living weapons':'Butik med levande vapen','shop magic':'Magibutik','shop melee':'Närstridsbutik','shop relicts':'Relikbutik','life items':'Hälsoföremål','energy items':'Energiföremål','sword':'Svärd','umbrella':'Paraply','wand':'Trollstav',
'arbol alma':'Själsträd','gehe':'Gå','halte position':'Håll positionen','zu baum':'Byt till trädform','arbol alma_':'Själsträd (trädform)','zu seele':'Byt till själsform','bai zaa':'Bai Zaa','throw a stone':'Kasta en sten','ulti':'Specialattack','golden knight':'Gyllene riddare','charge':'Storma','stop him':'Stoppa honom','met the beekeeper':'Met, biodlaren','healing honey':'Läkande honung','saurian':'Saurian','ice aura':'Isaura','attack icicle':'Kasta en istapp','selected':'Vald','selector arbol alma':'Själsträd','previous':'Föregående','use this':'Använd den här','next':'Nästa','selector arbol alma_':'Själsträd (trädform)','selector bai zaa':'Bai Zaa','selector bai zaa_':'Bai Zaa','selector golden knight':'Gyllene riddare','selector golden knight_':'Gyllene riddare','selector met the beekeeper':'Met, biodlaren','selector met the beekeeper_':'Met, biodlaren','selector saurian':'Saurian','selector saurian_':'Saurian','selector shadow monk':'Skuggmunk','selector shadow monk_':'Skuggmunk','selector shyria':'Shyria','selector shyria_':'Shyria','selector xatum':'Xatum','selector xatum_':'Xatum','shadow monk':'Skuggmunk','blow of the shadow':'Skuggslag','into the shadows':'In i skuggorna','shyria':'Shyria','rain':'Frammana regn','magic ball':'Magisk kula','xatum':'Xatum','fire aura':'Skapa eldaura'
}
def norm(s):return ' '.join(s.replace('_',' ').lower().split())
OVERRIDES={
 ('UnitTypeName_arbol_alma_','arbol_alma_'):'Själsträd (trädform)',
 ('UnitTypeName_selector_arbol_alma_','selector_arbol_alma_'):'Själsträd (trädform)',
 ('CommandName_living_sword','living_sword'):'Levande svärd',
 ('CommandName_living_wand','living_wand'):'Levande trollstav',
 ('CommandName_living_umbrella','living_umbrella'):'Levande paraply',
}
out={};missing=[]
for r in base:
 k=r['key'];src=r['source_forms'].get('other');target=OVERRIDES.get((k,src),T.get(norm(src)))
 if target is None:missing.append((k,src))
 else:out[k+'\t'+src]=target
if missing:raise SystemExit('MISSING '+json.dumps(missing,ensure_ascii=False))
if len(base)!=147 or len(out)!=len(base):raise SystemExit(f'count mismatch {len(base)} {len(out)}')
(D/'proposal-battleglest.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'base_rows':len(base),'proposals':len(out),'unique_targets':len(set(out.values()))},ensure_ascii=False))
