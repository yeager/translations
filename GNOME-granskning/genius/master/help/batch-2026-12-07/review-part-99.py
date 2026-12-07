from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-99.po';baseline.write_bytes(po.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2452:'Typsnittet som används i terminalen.',
2454:'Om svart text på vit bakgrund ska användas i terminalen.',
2456:'Om markören ska blinka när terminalen har fokus. Det kan vara störande och orsaka onödig nätverkstrafik när du använder Genius via en fjärranslutning.',
2458:'<guilabel>Maximalt antal noder som får allokeras</guilabel>',
2459:'Alla data lagras internt i små noder i minnet. Det sätter en övre gräns för hur många noder som kan allokeras vid beräkningar. Gränsen förhindrar att minnet tar slut om du av misstag startar en minneskrävande beräkning, till exempel en oändlig rekursion. Annars kan datorn bli långsam och programmet svårt att avbryta.',
2460:'När gränsen nås frågar <application>Genius matematikverktyg</application> om du vill avbryta beräkningen eller fortsätta. Om du fortsätter tillämpas ingen gräns, så datorns minne kan ta slut. Gränsen tillämpas igen nästa gång du kör ett program eller uttryck i konsolen, oavsett vilket svar du gav.',
2461:'Om gränsen sätts till noll kan Genius använda obegränsat med minne.',
2462:'Om <application>Genius matematikverktyg</application>',
2463:'<application>Genius matematikverktyg</application> skrevs av Jiří (George) Lebl (<email>jiri.lebl@gmail.com</email>). Historien om <application>Genius matematikverktyg</application> går tillbaka till slutet av 1997. Det var GNOMEs första miniräknarprogram, men utvecklades sedan till mer än en skrivbordsminiräknare. Mer information om <application>Genius matematikverktyg</application> finns på <ulink url="http://www.jirka.org/genius.html" type="http">Genius webbplats</ulink>.',
2464:'Om du vill rapportera ett fel eller lämna ett förslag om programmet eller handboken kan du skicka ett e-postmeddelande till mig (författaren) eller skriva till sändlistan (se webbplatsen).',
2465:'Detta program distribueras enligt villkoren i GNU General Public License, som publicerats av Free Software Foundation, antingen version 3 av licensen eller (om du föredrar det) en senare version. En kopia av licensen finns på <ulink url="http://www.gnu.org/copyleft/gpl.html" type="http">den här länken</ulink> eller i filen COPYING som följer med programmets källkod.',
2466:'Under olika perioder av utvecklingen fick Jiří Lebl delvis stöd för arbetet genom NSF-anslagen DMS 0900885 och DMS 1362337 samt från University of Illinois at Urbana-Champaign, University of California at San Diego, University of Wisconsin-Madison och Oklahoma State University. Programvaran har använts både i undervisning och forskning.'
}
notes={2452:'Gjorde UI-beskrivningen till en fullständig mening.',2454:'Rättade frågeformen och lade till bakgrund för tydlig betydelse.',2456:'Rättade ordföljd, fjärranvändning och överdriven formulering om trafik.',2458:'Bytte allokera till idiomatisk svensk passivform.',2459:'Rättade direktöversatta uttryck och tydliggjorde minnesgränsens syfte och följd.',2460:'Rättade felaktig tempus/ordföljd och uttrycket köra tills datorn får slut på minne.',2461:'Rättade obestämt applikationsnamn och förenklade meningen.',2462:'Rättade applikationsnamnet enligt konsekvent Genius-terminologi.',2463:'Rättade tidsuttryck, miniräknarprogrammets utveckling och länktexten webbplats.',2464:'Bytte onaturliga uttryck och upphovsman mot det könsneutrala författaren.',2465:'Rättade licensformuleringen och gjorde länkmeningen idiomatisk.',2466:'Översatte grants som anslag och rättade svensk meningsbyggnad; institutionsnamnen behölls.'}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));pos=0;seen=set()
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try: one=polib.pofile(block)
 except Exception:continue
 if not one:continue
 e=one[0]
 if e.obsolete:continue
 pos+=1
 if pos not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),(seen,set(proposals));po.write_text(''.join(blocks),encoding='utf-8')
new=[e for e in polib.pofile(str(po)) if not e.obsolete];rows=[]
for i in range(2451,2467):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':False,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; produktnamn, filnamn, licens och URL kontrollerade.')})
for name,data in [('row-review-part-99.json',rows),('reviewed-changes-part-99.json',rows),('review-changes-part-99.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':len(rows),'technical':0,'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
