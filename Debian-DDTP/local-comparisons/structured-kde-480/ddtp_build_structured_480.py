#!/usr/bin/env python3
"""Source-pinned Swedish drafts for two high-popularity KDE descriptions."""
import json
from pathlib import Path
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'libkf5config-data':dict(
  source='814c344965b925bf177367004cb7c081cb5b8a536d4f594a52aeb2de911c1238',
  short='Ramverk för konfigurationsinställningar för Qt',
  sections=[
   'KConfig tillhandahåller ett avancerat konfigurationssystem. Det består av två delar, KConfigCore och KConfigGui.',
   'KConfigCore ger åtkomst till själva konfigurationsfilerna. Det har följande funktioner:',
   {'intro':'',
    'bullets':[
     'Centraliserad definition. Definiera konfigurationen i en XML-fil och använd `kconfig_compiler` för att generera klasser som läser och skriver konfigurationsposter.',
     'Stöd för låsning (kioskläge).']},
   'KConfigGui gör det möjligt att koppla grafiska komponenter till konfigurationen så att de automatiskt initieras från den och för vidare sina ändringar till respektive konfigurationsfil.',
   'Paketet ingår i KDE Frameworks 5.',
   'Paketet innehåller översättningarna.']),
 'gwenview':dict(
  source='b82d42332bdc6aaf7909171bd466ae00f9b5d868343d0ab6bc34aab2888b5e2c',
  short='Bildvisare från KDE',
  sections=[
   'Gwenview är en snabb och lättanvänd bildvisare från KDE, som passar bra för att bläddra i och visa en samling bilder.',
   {'intro':'Funktioner:', 'bullets':[
    'Enkel bildredigering. Rotera, beskära, ändra storlek, spegelvända och vända bilder, minska röda ögon och justera ljusstyrka, kontrast eller gamma.',
    'Kommentera och markera bilder med pilar, former, textrutor, bildstämplar med mera.',
    'Grundläggande filhantering som att kopiera, flytta och ta bort filer.',
    'Fungerar både som fristående program och som inbäddad bildvisare i webbläsaren Konqueror.']},
   'Paketet ingår i KDE:s grafikmodul.'])
}
def main():
 rows={r['package']:r for r in signed_rows(Path.cwd())}
 result=[build(rows[n],c) for n,c in DRAFTS.items()]
 with Path('DDTP-review-workbench-fallback-list-reviewed-480.json').open('x') as f:
  json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
 for row in result:
  row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
 with Path('DDTP-structured-reviewed-480.json').open('x') as f:
  json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(result),'source-pinned drafts')
if __name__=='__main__':main()
