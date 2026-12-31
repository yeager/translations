#!/usr/bin/env python3
"""Build source-bound Evolution package drafts with literal plugin identifiers."""
import json
from pathlib import Path
from ddtp_build_structured_drafts import build
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'evolution':dict(
  source='1ffd6ad25cbc797dd4e5bbaf49f3e96a0ea4e194d96ed44dbb182d701a6446dc',
  short='Grupprogramsvit med e-postklient och organisatör',
  sections=[
   'Evolution är en grupprogramsvit som integrerar e-post, kalender, adressbok, uppgiftslista och anteckningsverktyg.',
   'Ytterligare funktioner omfattar integration med Exchange-servrar, en diskussionsgruppsklient, LDAP-stöd och webbkalendrar.',
   {'intro':'Följande insticksprogram i grunduppsättningen ingår.',
    'bullets':['calendar-file','calendar-http','itip-formatter','default-source',
     'addressbook-file','mark-all-read','publish-calendar','caldav','imap-features',
     'google-account-setup','webdav-account-setup','calendar-weather',
     'sa-junk-plugin','bogo-junk-pluginm']}]),
 'evolution-plugins':dict(
  source='c0553ca143827d95029e9ab8779ff53fb7a6cb7ef5ae89b6e051bb67cf60510d',
  short='Standardinsticksprogram för Evolution',
  sections=[
   'Evolution är en grupprogramsvit som integrerar e-post, kalender, adressbok, uppgiftslista och anteckningsverktyg.',
   'Paketet innehåller insticksprogram för Evolution. De tillhör standarduppsättningen och är användbara men inte nödvändiga för att programmet ska fungera.',
   {'intro':'Följande standardinsticksprogram ingår.',
    'bullets':['attachment-reminder','bbdb','dbx-import','email-custom-header',
     'face','mailing-list-actions','mail-notification','mail-to-task','prefer-plain',
     'save-calendar','sender-validator','templates']}])
}
def main():
 rows={r['package']:r for r in signed_rows(Path.cwd())}
 drafts=[build(rows[n],config) for n,config in DRAFTS.items()]
 with Path('DDTP-review-workbench-fallback-list-reviewed-486.json').open('x') as f:
  json.dump(drafts,f,ensure_ascii=False,indent=2);f.write('\n')
 for row in drafts:row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
 with Path('DDTP-structured-reviewed-486.json').open('x') as f:
  json.dump(drafts,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
