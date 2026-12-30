from pathlib import Path
import polib,json
root=Path(__file__).resolve().parent
translations={
'alarmmanager':[
'Värd-MIB','Ta bort regel','Ta bort den här regeln',
'När regeln tas bort vidarebefordrar den inga nya larm. Larm som redan ligger i kön levereras fortfarande, och dirigeringshistoriken bevaras.',
'på huvudservern','Kassera alla %d väntande aviseringar på huvudservern och dess datainsamlare?',
'Datainsamlarna kasserar det som redan ligger i kön vid nästa konfigurationssynkronisering, vanligtvis inom en minut eller när de återansluter.',
'Pausa och Töm gäller också varje datainsamlare vid nästa konfigurationssynkronisering. Under pausen tas larm fortfarande emot och läggs i kö. Återuppta skickar dem.',
'Ta bort autentiseringsuppgift','Larmtyp','Källregelns namn','Kvittera','Rensa kvittering','Kör om det misslyckade jobbet'],
'restapi':[
'Den här datainsamlaren når inte Cactis huvudserver. Gör ändringen där eller försök igen när anslutningen har återupprättats.',
'REST API är avstängt, så inga nycklar kan skapas.',
'Inget ändrades. Definitionen är ogiltig eller har ändrats sedan sidan lästes in. Kontrollera den igen.',
'Nyckeln kunde inte förnyas. Den har löpt ut eller redan förnyats, eller så har du fler aktiva nycklar än vad som tillåts.',
'Välj vilka resurser nyckeln får använda.',
'Insticksmodulen för REST API kräver Cacti %s eller senare. Den här installationen kör Cacti %s, så modulen installerades inte.',
'Antal aktiva nycklar en användare får ha samtidigt. Värdet 0 hindrar användare från att skapa eller förnya nycklar på webbsidorna och via API:et.'],
'apcupsd':[
'Drifttid via SNMP är inte tillgänglig','SNMP returnerade inga UPS-mätvärden','Inga UPS-mätvärden returnerades','Det gick inte att lagra UPS-mätvärdena','Inte tillgänglig',
'Välj en Cacti-enhet på samma datainsamlare som UPS:en.','En Cacti-enhet kan bara kopplas till en UPS.',
'Ange en SNMP-port från 1 till 65535.',
'UPS:ens anslutningsinställningar har ändrats. Ange dess NUT-lösenord eller SNMP-lösenfraser igen för att spara.',
'Lämna fältet tomt för att behålla det sparade värdet. Ange det igen om du ändrar UPS-typ, värdnamn, port, SNMP-version eller TLS-alternativ.'],
'syslog':['börjar med','slutar med','AND','OR','NOT'],
'evidence':['Data'],
}
rows=[]
for component,targets in translations.items():
 po=polib.pofile(str(root.parent/'cacti-current-catalog-audit/catalogs'/f'{component}.po'))
 entries=[e for e in po if not e.obsolete and (e.fuzzy or (not e.msgstr and not any(e.msgstr_plural.values())))]
 assert len(entries)==len(targets),(component,len(entries),len(targets))
 for e,t in zip(entries,targets):
  assert not e.msgid_plural
  rows.append(dict(component=component,source=e.msgid,before=e.msgstr,after=t,fuzzy=e.fuzzy,context=e.msgctxt,occurrences=e.occurrences))
(root/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
out=polib.POFile();out.metadata=polib.pofile(str(root.parent/'cacti-weathermap-history/review.po')).metadata
for r in rows:out.append(polib.POEntry(msgctxt=r['component'],msgid=r['source'],msgstr=r['after']))
out.save(str(root/'review.po'));out.save(str(root/'catalog.po'))
(root/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print('Prepared',len(rows))
