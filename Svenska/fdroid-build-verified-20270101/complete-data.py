from pathlib import Path
import json,sys
root=Path(sys.argv[1])/'_data'
out=Path(__file__).resolve().parent
def read(p):return json.loads(p.read_text())
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=4)+'\n')
strings=read(root/'strings.json');sv=read(root/'sv/strings.json')
sv['donate']['preferred']='Föredragen'
sv['donate']['open_collective']='Open Collective'
tutorial=read(root/'tutorials.json');tsv=read(root/'sv/tutorials.json')
t={
'intro_1':'Vill du ta emot donationer till ditt projekt utan att ge avkall på användarnas integritet? Överväg att använda <a href="https://www.taler.net/en/news/2024-09.html">donationer med Taler</a> på F-Droid!',
'intro_2':'Den här handledningen bygger på den <a href="https://demo.taler.net/">offentliga Taler-demon</a>, eftersom F-Droids bidragsgivare saknar tillgång till andra instanser. Om du har tillgång till ett schweiziskt bankkonto kan du ta emot Taler-donationer på <a href="https://taler-ops.ch/">den schweiziska instansen</a>.',
'outro':'Taler arbetar aktivt med att lägga till betalningsnätverk för fler valutor. Följ utvecklingen och se om teamet har lagt till din valuta på <a href="https://www.taler.net">Talers officiella webbplats</a>.',
'overview':{'summary':'GNU Taler är ett betalningssystem med fri programvara som förhindrar att handlare blir låsta till en leverantör och ger kunderna möjlighet att granska och ändra sin plånboksprogramvara. Det skyddar användarnas integritet med inbyggda tekniska åtgärder i stället för att förlita sig på policyer.','title':'Kom igång med att ta emot donationer via Taler.'},
'steps':{
'step_1':'Gå till <a href="https://bank.demo.taler.net">Taler Demo Bank</a>, leta upp länken för att skapa ett konto och klicka på den.',
'step_2':'Fyll i registreringsformuläret och skicka det.',
'step_3':'Nu har du tillgång till Taler Demo Bank.',
'step_4':'Gå till <a href="https://backend.demo.taler.net">Talers demo för handlargränssnittet</a>, leta upp länken för att skapa ett nytt konto och klicka på den.',
'step_5':'Fyll i registreringsformuläret.',
'step_6':'Hämta verifieringskoden från din e-post, klistra in den i formulärfältet och klicka på ”Continue”.',
'step_7':'Gå till avsnittet ”Bank accounts &amp; payouts”.',
'step_8':'Klicka på knappen ”Add a bank account”.',
'step_9':'Fyll i formuläret för att lägga till ett bankkonto.',
'step_10':'Gå tillbaka till ”Setup status”. Nu bör du kunna ta emot donationer.',
'step_11':'Gå till mallarna och klicka på ”New template”.',
'step_12':'Fyll i mallformuläret och välj ett beskrivande namn för fältet ”Template Identifier (ID)”. F-Droid kan visa det för användarna. Vi rekommenderar också en beskrivande text i fältet ”Order Summary”, till exempel ”John Does appdonation”. Klicka till sist på knappen ”Create Template”.',
'step_13':'För att hämta länken för din Taler-donation klickar du på knappen med tre punkter i donationsmallen och väljer ”Show QR”.',
'step_14':'Kopiera länken som börjar med ”taler://” för din Taler-transaktionsmall till fältet <a href="../../docs/Build_Metadata_Reference/#Donate">Donate</a> i appens metadata.'},
'title':'Ta emot Taler-donationer'}
tsv['taler']=t
def shape(a,b):
 if isinstance(a,dict):
  assert isinstance(b,dict) and set(a)==set(b),(set(a)-set(b),set(b)-set(a))
  for k in a:shape(a[k],b[k])
 else: assert isinstance(b,str) and b
shape(strings,sv);shape(tutorial,tsv)
write(out/'strings.sv.json',sv);write(out/'tutorials.sv.json',tsv)
