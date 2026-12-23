import json
from pathlib import Path
b=Path(__file__).parent
U=json.load(open(b/'units-live.json'))['results']
T={
'ceno-browser-about-ceno-home-title':'Cenos startsida',
'ceno-browser-about-ceno-home-description-1':'Ceno har två användningslägen – <strong>Offentligt</strong> och <strong>Personligt</strong>.',
'ceno-browser-about-ceno-home-description-2':'Du kan enkelt växla mellan dem med Ceno-knappen i verktygsfältet.',
'ceno-browser-about-ceno-home-description-3':'Offentligt läge ger bäst uppkoppling men minst integritetsskydd – webbplatserna som du besöker eller delar registreras i ett offentligt register (BitTorrent).',
'ceno-browser-about-ceno-home-description-4':'Personligt läge lämnar inget sådant spår, men kan vara långsammare och mindre effektivt när innehåll hämtas.',
'ceno-browser-about-ceno-home-description-5':'Mer information om hur Ceno används finns i <a data-l10n-name="faq">vanliga frågor</a>.',
'ceno-browser-about-ceno-home-description-6':'Vi lanserar ett system för integritetsvänliga mätvärden, så att vi bättre kan förstå Ceno-användarnas behov. I vår <a data-l10n-name="privacypolicy">integritetspolicy</a> kan du läsa vad vi samlar in och hur vi hanterar dina uppgifter. Du kan när som helst stänga av insamlingen under <a data-l10n-name="connectionpreferences">Inställningar > Anslutning > Bakgrundsmätvärden</a>.',
'ceno-browser-about-ceno-home-description-7':'Tack för att du hjälper till att bygga ut nätverket! Som standard fungerar din installation av Ceno för Windows som en bro. När du fungerar som bro stärker du Ceno-nätverket och hjälper andra Ceno-användare att ansluta. Tänk på att din offentliga IP-adress då blir synlig för andra Ceno-användare. Du kan stänga av broläget under <a data-l10n-name="connectionpreferences">Inställningar > Anslutning > Broläge</a> eller läsa mer om <a data-l10n-name="bridgerisks">riskerna med att driva en bro</a> i våra vanliga frågor.',
'ceno-browser-about-ceno-home-quickstart-toggle':'Anslut alltid automatiskt',
'ceno-browser-about-ceno-home-connect-button':'Anslut',
'ceno-browser-about-ceno-home-disconnect-button':'Koppla från',
'ceno-browser-about-ceno-home-link-status-offline':'Fel: Ceno kan inte nå internet. Kontrollera internetanslutningen.',
'ceno-browser-about-ceno-home-error-firewall-blocked':'Fel: Brandväggen blockerar Ceno-nätverksklienten.',
'ceno-browser-about-ceno-home-allow-firewall':'Lägg till brandväggsregel',
'ceno-browser-about-ceno-home-error-ouinet-failed-to-start-show-log':'Fel: Det gick inte att starta Ceno-nätverksklienten. <a data-l10n-name="showlogfile">Visa loggfil</a>.',
'ceno-browser-about-ceno-home-error-ouinet-failed-to-start':'Fel: Det gick inte att starta Ceno-nätverksklienten.',
'ceno-browser-about-ceno-home-enableloggingandreconnect-button':'Aktivera lokal loggning och försök igen',
'ceno-browser-about-ceno-home-error-udp-port-mismatch':'Varning: Det gick inte att använda den begärda porten <span data-l10n-name="requested">{ $requested }</span>. Port <span data-l10n-name="actual">{ $actual }</span> används i stället.',
'ceno-browser-ouinet-titlebar-status-name':'Anslutning till Ceno-nätverket',
'ceno-browser-ouinet-titlebar-status-not-connected':'Inte ansluten till Ceno-nätverket',
'ceno-browser-ouinet-urlbar-connect-button':'Anslut till Ceno-nätverket',
'ceno-browser-ouinet-preferences-heading':'Anslutning',
'ceno-browser-ouinet-preferences-category':'.tooltiptext = { ceno-browser-ouinet-preferences-heading }',
'ceno-browser-ouinet-preferences-internet-connection-status-label':'Internet:',
'ceno-browser-ouinet-preferences-internet-connection-status-online':'Uppkopplad',
'ceno-browser-ouinet-preferences-internet-connection-status-offline':'Nedkopplad',
'ceno-browser-ouinet-preferences-internet-connection-status-unknown':'Okänd',
'ceno-browser-ouinet-preferences-ouinet-connection-status-label':'Ceno-nätverk:',
'ceno-browser-ouinet-preferences-ouinet-connection-status-not-connected':'Inte ansluten',
'ceno-browser-ouinet-preferences-ouinet-connection-status-connecting':'Ansluter',
'ceno-browser-ouinet-preferences-ouinet-connection-status-degraded':'Ansluten (nätverksanslutningen är försämrad)',
'ceno-browser-ouinet-preferences-ouinet-connection-status-local-cache':'Endast lokal cache',
'ceno-browser-ouinet-preferences-ouinet-connection-status-connected':'Ansluten',
'ceno-browser-ouinet-preferences-ouinet-connection-status-error':'Fel',
'ceno-browser-ouinet-preferences-ouinet-connection-status-exiting':'Avslutar',
'ceno-browser-ouinet-preferences-ouinet-connection-status-restarting':'Startar om',
'ceno-browser-ouinet-preferences-automatic-heading':'Anslut automatiskt',
'ceno-browser-ouinet-preferences-automatic-description':'Anslut automatiskt till Ceno-nätverket när programmet startar, med de aktuella anslutningsinställningarna.',
'ceno-browser-ouinet-preferences-quickstart-checkbox':'.label = Anslut alltid automatiskt',
'ceno-browser-ouinet-preferences-headless-heading':'Ceno-nätverkstjänst',
'ceno-browser-ouinet-preferences-headless-description':'Ceno-programmet kan fungera som en bro åt andra Ceno-användare och hålla den distribuerade cachen tillgänglig.',
'ceno-browser-ouinet-preferences-headless-checkbox':'.label = Håll Ceno-nätverkstjänsten igång',
'ceno-browser-ouinet-preferences-bridge-heading':'Broläge',
'ceno-browser-ouinet-preferences-bridge-description':'Tänk på att din offentliga IP-adress då blir synlig för andra Ceno-användare. Du måste ansluta till Ceno-nätverket på nytt när du ändrar den här inställningen.',
'ceno-browser-ouinet-preferences-bridge-checkbox':'.label = Aktivera broläge',
'ceno-browser-ouinet-preferences-udp-mux-port-heading':'Port för inkommande anslutningar',
'ceno-browser-ouinet-preferences-udp-mux-port-description':'Ceno-nätverksklienten lyssnar efter anslutningar från andra noder på den här UDP-porten.',
'ceno-browser-ouinet-preferences-udp-mux-port-random-checkbox':'.label = Tilldela en slumpmässig port',
'ceno-browser-ouinet-preferences-udp-mux-port':'Anpassad UDP-port',
'ceno-browser-ouinet-preferences-sources-heading':'Källor för innehållshämtning',
'ceno-browser-ouinet-preferences-sources-origin-access':'.label = (Åtkomst till ursprungsserver) Direkt från webbplatsen',
'ceno-browser-ouinet-preferences-sources-proxy-access':'.label = (Proxyåtkomst) Via Ceno-nätverket (personligt)',
'ceno-browser-ouinet-preferences-sources-injector-access':'.label = (Injektoråtkomst) Via Ceno-nätverket (offentligt)',
'ceno-browser-ouinet-preferences-sources-distributed-cache':'.label = (Distribuerad cache) Från andra Ceno-användare',
'ceno-browser-ouinet-preferences-sources-personal-unreachable':'⚠ Personligt läge fungerar inte med de aktuella inställningarna. Aktivera åtkomst till ursprungsservern eller proxyåtkomst.',
'ceno-browser-ouinet-preferences-sources-public-unreachable':'⚠ Offentligt läge fungerar inte med de aktuella inställningarna. Aktivera åtkomst till ursprungsservern, injektoråtkomst eller distribuerad cache.',
'ceno-browser-ouinet-preferences-logging-heading':'Loggning',
'ceno-browser-ouinet-preferences-logging-description':'Lokal loggning används vid felsökning av Ceno-nätverksklienten',
'ceno-browser-ouinet-preferences-logging-show-logfile':'Visa loggfil',
'ceno-browser-ouinet-preferences-logging-level':'Loggningsnivå',
'logging-level-silly':'Extra detaljerad\n.label = Extra detaljerad',
'logging-level-debug':'Felsökning\n.label = Felsökning',
'logging-level-verbose':'Utförlig\n.label = Utförlig',
'logging-level-info':'Information\n.label = Information',
'logging-level-warn':'Varning\n.label = Varning',
'logging-level-error':'Fel\n.label = Fel',
'logging-level-abort':'Avbrott\n.label = Avbrott',
'logging-level-disabled':'Loggning avstängd\n.label = Loggning avstängd',
'ceno-browser-ouinet-preferences-network-heading':'Nätverk',
'ceno-browser-ouinet-preferences-local-cache':'Lokal cache',
'ceno-browser-ouinet-preferences-local-cache-size':'Storlek: { $size }',
'ceno-browser-ouinet-preferences-local-cache-size-unknown':'Storleken är okänd när du är frånkopplad',
'ceno-browser-ouinet-preferences-local-udp':'Lokala UDP-slutpunkter:',
'ceno-browser-ouinet-preferences-external-udp':'Externa UDP-slutpunkter:',
'ceno-browser-ouinet-preferences-public-udp':'Offentliga UDP-slutpunkter:',
'ceno-browser-ouinet-preferences-metrics-checkbox':'.label = Aktivera Ceno-mätvärden',
'ceno-browser-ouinet-preferences-metrics-description':'Skicka anonyma mätvärden till utvecklarna med respekt för din integritet',
'ceno-preferences-doh-setting-enabled':'.label = Standardskydd\n.accesskey = S',
'ceno-preferences-doh-enabled-desc':'{ -brand-short-name } avgör när säker DNS ska användas för att skydda din integritet.',
'ceno-preferences-doh-enabled-detailed-desc-2':'Använd bara din standard-DNS-server om det uppstår problem med säker DNS',
'ceno-preferences-doh-strict-desc':'{ -brand-short-name } använder alltid säker DNS.',
'ceno-preferences-doh-strict-detailed-desc-3':'Om säker DNS inte är tillgängligt kan webbplatser inte läsas in eller fungera som de ska',
}
assert len(U)==85
existing={x['context']:x['target'][0] for x in U if x['state']==20}
assert set(existing)=={'ceno-browser-about-ceno-home-cancel-button','ceno-browser-ouinet-preferences-local-cache-clear-button','ceno-browser-ouinet-preferences-metrics-heading','ceno-browser-ouinet-preferences-metrics-description'}
untranslated={x['context'] for x in U if x['state']!=20}
assert untranslated <= set(T) and set(T)-untranslated == {'ceno-browser-ouinet-preferences-metrics-description'}
alltargets={**existing,**T}
(b/'reviewed-targets.json').write_text(json.dumps(alltargets,ensure_ascii=False,indent=2)+'\n')
# Build reviewed complete file while preserving keys and block order.
lines=(b/'en-full.ftl').read_text(encoding='utf-8').splitlines()
out=[]; i=0
while i<len(lines):
 line=lines[i]
 if not line.strip(): out.append(line); i+=1; continue
 if ' = ' in line or line.rstrip().endswith(' ='):
  key,rest=line.split(' =',1); target=alltargets.get(key)
  if target is not None:
   if target.startswith('.'):
    out.append(key+' =')
    out.extend('  '+x.strip() for x in target.splitlines())
   elif '\n' in target:
    out.append(key+' = '+target.splitlines()[0])
    out.extend('    '+x.strip() for x in target.splitlines()[1:])
   else: out.append(key+' = '+target)
   i+=1
   while i<len(lines) and (lines[i].startswith(' ') or lines[i].startswith('\t')): i+=1
   continue
 out.append(line); i+=1
reviewed='\n'.join(out)+'\n'
(b/'sv-reviewed.ftl').write_text(reviewed,encoding='utf-8')
# Make target full file matching Weblate's exported composition (85 records).
(b/'sv-full-reviewed.ftl').write_text(reviewed,encoding='utf-8')
changes=[]
for u in U:
 new=alltargets[u['context']]
 old=u['target'][0]
 if old!=new: changes.append({'id':u['id'],'context':u['context'],'source':u['source'][0],'old':old,'new':new,'state_before':u['state']})
(b/'reviewed-changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print('entries',len(alltargets),'new',sum(x['state_before']==0 for x in changes),'corrected',sum(x['state_before']==20 for x in changes),'changed',len(changes),'reviewed chars',len(reviewed))
