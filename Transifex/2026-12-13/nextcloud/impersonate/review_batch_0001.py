import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'impersonate-live.json').read_text())['rows']
fix={
1:'En administratör ({actor}) loggade in som dig',
3:'Otillräcklig behörighet för att logga in som användaren',
4:'Det går inte att logga in som den här användaren',
5:'Det går inte att logga in som användaren eftersom hen aldrig har loggat in',
6:'Du kan inte logga in som dig själv',
7:'Det går inte att logga in som en annan användare om någon app som anges i aviseringsinställningen för sådana inloggningar (t.ex. ”impersonate.notifications”) inte är aktiv.',
8:'Logga in som',
9:'En administratör (”%1$s”) loggade in som dig den %2$s kl. %3$s.',
10:'En administratör loggade in som dig',
12:'Logga in som andra användare',
13:'När du installerar Nextcloud-appen för att logga in som andra användare kan administratörer logga in som andra användare på servern. Det är särskilt användbart när problem som användare har rapporterat behöver felsökas.\n\nFör att logga in som en användare följer administratören dessa fyra steg:\n\n1. Logga in i Nextcloud som administratör.\n2. Öppna användaradministrationen.\n3. Välj knappen ”Logga in som” vid den berörda användaren.\n4. Bekräfta inloggningen som den användaren.\n\nAdministratören är nu inloggad som användaren. För att återgå till sitt vanliga konto väljer administratören knappen för att logga ut.\n\n**Obs:**\n\n- Appen är inte kompatibel med instanser där kryptering är aktiverad.\n- Inloggning som en annan användare loggas, men åtgärder som utförs i den rollen loggas som den användare man är inloggad som.\n- Det går att logga in som en användare först efter att hen har loggat in en gång.\n- Under Administrationsinställningar > Ytterligare inställningar kan du begränsa vilka användare och grupper som får logga in som andra och skydda grupper från sådan inloggning.',
15:'Dessa grupper får logga in som användare som de har behörighet att administrera. Om du tar bort alla grupper får alla gruppadministratörer logga in som användare.',
17:'Medlemmar i dessa grupper kan inte vara mål för inloggning som annan användare, inte ens för medlemmar i behöriga grupper. Om du tar bort alla grupper kan alla användare bli mål för sådan inloggning.',
19:'Logga in som användare',
20:'Är du säker på att du vill logga in som ”{userId}”?',
21:'Det gick inte att logga ut. Försök igen'}
why={1:'Återgav åtkomsthändelsen tydligt i appens sammanhang: administratören loggade in som mottagaren.',3:'Använde en entydig svensk beskrivning av åtgärden.',4:'Ersatte det felaktiga ”personifieras” med den faktiska funktionen.',5:'Använde en tydlig formulering och könsneutralt pronomen.',6:'Återgav funktionen som inloggning som en annan användare.',7:'Översatte funktionen konsekvent och behöll appens interna inställningsnyckel.',8:'Använde kort knapptext som beskriver åtgärden.',9:'Gjorde tidsstämpelnotisen idiomatisk och konsekvent med funktionsnamnet.',10:'Gjorde aviseringen tydlig i funktionens sammanhang.',12:'Använde samma term som i knapptexten.',13:'Radgranskade och skrev om instruktionen till idiomatisk svenska; alla steg, begränsningar och tekniska uppgifter finns kvar, med källans 16 radbrytningar bevarade.',15:'Förtydligade vilka konton behöriga grupper kan logga in som.',17:'Förtydligade innebörden av att gruppmedlemmar är skyddade från inloggning som annan användare.',19:'Använde konsekvent knapptext för funktionen.',20:'Använde svenska typografiska citattecken runt användar-ID:t.',21:'Delade källans kommateringsfel i två tydliga meningar.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert src['other'].count('\n')==after['other'].count('\n'),(i,src['other'].count('\n'),after['other'].count('\n'))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'impersonate-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'impersonate','date':'2026-12-13','batch':'1-22','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Impersonate\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'impersonate-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
