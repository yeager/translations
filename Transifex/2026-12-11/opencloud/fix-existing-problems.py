import gzip,json
from pathlib import Path
D=Path(__file__).parent
rows=json.load(gzip.open(D/'live-rows.json.gz','rt',encoding='utf-8'))
# Target corrections for already translated rows. Placeholder identifiers are code variables and stay exactly as supplied.
fix={
('desktop','%1 %2%7%8Libraries Qt %3, %4%7Using virtual files plugin: %5%7%6'):{'other':'%1 %2%7%8Bibliotek Qt %3, %4%7Använder insticksmodulen för virtuella filer: %5%7%6'},
('web-admin-settings','%{ amount } items selected. Actions are available above the table.'):{'one':'%{ amount } objekt valt. Åtgärder finns tillgängliga ovanför tabellen.','other':'%{ amount } objekt valda. Åtgärder finns tillgängliga ovanför tabellen.'},
('web-pkg','%{ amount } items selected. Actions are available above the table.'):{'one':'%{ amount } objekt valt. Åtgärder finns tillgängliga ovanför tabellen.','other':'%{ amount } objekt valda. Åtgärder finns tillgängliga ovanför tabellen.'},
('web-admin-settings','Select %{ group }'):{'other':'Välj %{ group }'},
('web-admin-settings','Select %{ user }'):{'other':'Välj %{ user }'},
('web-design-system','Sort by %{ name }'):{'other':'Sortera efter %{ name }'},
('android','Users Light (users without personal space) are now supported in the app'):{'other':'Användare med rollen Light (utan egen personlig yta) stöds nu i appen'},
('desktop','<p>Do you really want to stop syncing the Space »%1«?</p><p><b>Note:</b> This will <b>not</b> delete any files.</p>'):{'other':'<p>Vill du verkligen sluta synkronisera arbetsytan »%1«?</p><p><b>Observera:</b> Detta raderar <b>inga</b> filer.</p>'},
('desktop','The Virtual filesystem feature requires a NTFS file system, %1 is using %2'):{'other':'Funktionen för virtuellt filsystem kräver ett NTFS-filsystem; %1 använder %2'},
('desktop','The Virtual filesystem feature is not supported on network drives'):{'other':'Funktionen för virtuellt filsystem stöds inte på nätverksenheter'},
('desktop','Move remotely deleted files to the local trash bin instead of deleting them'):{'other':'Flytta filer som tagits bort på distans till den lokala papperskorgen i stället för att radera dem'},
('desktop','The id_token could not be parsed'):{'other':'Det gick inte att tolka id_token'},
('desktop','WebFinger response subject did not match the requested resource'):{'other':'Ämnet i WebFinger-svaret stämde inte med den begärda resursen'},
('desktop','WebFinger response did not contain an OpenID Connect issuer'):{'other':'WebFinger-svaret innehöll ingen OpenID Connect-utfärdare'},
('desktop','WebFinger issuer link had no href'):{'other':'Utfärdarlänken i WebFinger saknade href'},
('desktop','Unable to claim the sync root for files on demand, the folder is already claimed by %1'):{'other':'Kunde inte reservera synkroniseringsroten för filer på begäran; mappen används redan av %1'},
('desktop','Cannot dehydrate a placeholder because the file changed'):{'other':'Kan inte frigöra innehållet i en platshållare eftersom filen har ändrats'},
('desktop','The sync path is already claimed by %1'):{'other':'Synkroniseringssökvägen används redan av %1'},
('desktop','OpenVFS executable not found, please install it'):{'other':'Den körbara filen för OpenVFS hittades inte – installera OpenVFS'},
('desktop','The Virtual filesystem %1 is not supported on this platform'):{'other':'Det virtuella filsystemet %1 stöds inte på den här plattformen'},
('ios','\nThis is a BETA release that may - and likely will - still contain bugs.\n\nYOU SHOULD NOT USE THIS BETA VERSION WITH PRODUCTION SYSTEMS, PRODUCTION DATA OR DATA OF VALUE. YOU\'RE USING THIS BETA AT YOUR OWN RISK.'):{'other':'\nDetta är en betaversion som sannolikt fortfarande innehåller fel.\n\nANVÄND INTE DENNA BETAVERSION MED PRODUKTIONSSYSTEM, PRODUKTIONSDATA ELLER VÄRDEFULLA DATA. DU ANVÄNDER DEN PÅ EGEN RISK.'},
('ios','%1$@%2$@ %3$@ version %4$@ build %5$@\n(app: %6$@, sdk: %7$@)'):{'other':'%1$@%2$@ %3$@ version %4$@ byggenummer %5$@\n(app: %6$@, sdk: %7$@)'},
('ios','Get in touch with our community in the forums - or file a GitHub issue to report a bug or request a feature.'):{'other':'Delta i vår gemenskap i forumet eller skapa ett ärende i GitHub för att rapportera ett fel eller önska en funktion.'},
('ios','Opening documents is not supported by the app provider on this instance.'):{'other':'Appens leverantör på den här instansen stöder inte öppning av dokument.'},
('ios','Please choose how many digits you want to use for the passcode lock?'):{'other':'Hur många siffror vill du använda för kodlåset?'},
('ios-sdk','The server did not provide a refresh token, which this app requires to stay signed in'):{'other':'Servern skickade ingen uppdateringstoken, vilket appen behöver för att hålla dig inloggad'},
('web-search','Click to display and focus the search bar'):{'other':'Klicka för att visa sökfältet och placera markören där'},
('web-pkg','This space has one member and %{linkShareCount} links.'):{'one':'Det här utrymmet har en medlem och %{linkShareCount} länk.','other':'Det här utrymmet har en medlem och %{linkShareCount} länkar.'},
('web-pkg','%{ filesCount } files including %{ filesHiddenCount } hidden'):{'one':'%{ filesCount } fil, varav %{ filesHiddenCount } dold','other':'%{ filesCount } filer, varav %{ filesHiddenCount } dolda'},
('web-pkg','%{ foldersCount } folders including %{ foldersHiddenCount } hidden'):{'one':'%{ foldersCount } mapp, varav %{ foldersHiddenCount } dold','other':'%{ foldersCount } mappar, varav %{ foldersHiddenCount } dolda'},
('web-runtime','%{ fileCount } files'):{'one':'%{ fileCount } fil','other':'%{ fileCount } filer'},
('web-runtime','%{ folderCount } folders'):{'one':'%{ folderCount } mapp','other':'%{ folderCount } mappar'},
('web-runtime','%{ roundedRemainingMinutes } minutes left'):{'one':'%{ roundedRemainingMinutes } minut kvar','other':'%{ roundedRemainingMinutes } minuter kvar'},
('web-runtime','%{ roundedRemainingHours } hours left'):{'one':'%{ roundedRemainingHours } timme kvar','other':'%{ roundedRemainingHours } timmar kvar'},
('web-runtime','No app tokens found'):{'other':'Inga apptoken hittades'},
('web-runtime','Create a new app token and it will show up here'):{'other':'Skapa en ny apptoken så visas den här'},
('web-runtime','Failed to load group memberships'):{'other':'Det gick inte att läsa in gruppmedlemskap'},
('web-runtime','Opening files from remote is disabled'):{'other':'Det går inte att öppna filer från en fjärrplats'},
('web-runtime','An error occurred while loading the public link'):{'other':'Det gick inte att läsa in den offentliga länken'},
('web-files','An error occurred while loading the public link'):{'other':'Det gick inte att läsa in den offentliga länken'},
('web-runtime','This link is password-protected'):{'other':'Den här länken är lösenordsskyddad'},
('web-files','This link is password-protected'):{'other':'Den här länken är lösenordsskyddad'},
}
selected=[]
for x in rows:
 k=(x['resource'],x['source'])
 if k in fix:
  old={k:x['target_forms'].get(k,'') for k in x['source_forms']}
  # Only emit a write when the reviewed proposal differs from its stored target.
  wanted=fix[k]
  if any(wanted.get(form)!=old.get(form) for form in x['source_forms']):
   x=dict(x);x['before_forms']=old;x['target_forms']=wanted;x['target']=wanted.get('other','');selected.append(x)
missing=[k for k in fix if not any((x['resource'],x['source'])==k for x in rows)]
if missing:raise SystemExit(f'Correction key(s) not found: {missing}')
(D/'existing-corrections-proposal.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
print('Corrections:',len(selected),'translation records across',len({x['resource'] for x in selected}),'resources')
for x in selected:print(x['resource'],x['translation_id'],repr(x['source']),repr(x['before_forms']),'=>',repr(x['target_forms']))
