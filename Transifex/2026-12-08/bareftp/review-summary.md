# bareFTP — full radgranskning (2026-12-08)

- Alla 160 strängar jämfördes rad för rad mot källtext och projektkontext.
- Sex tidigare dokumenterade radgranskningar återanvändes utan dubbelarbete; 154 ytterligare rader granskades nu manuellt.
- En rättelse gjordes: rad 140 fick samma tempus som den identiska feltexten på rad 26. API-värde och granskningsflagga verifierades separat.
- 160/160 strängar har nu dokumenterad manuell granskning; serverstatus är ett separat fält.
- Transifex visar 160/160 granskningsflaggor efter verifiering av rad 140; dess översättning lästes tillbaka exakt (senast översatt 2026-12-08T21:25:15Z, granskad 2026-12-08T21:25:40Z).
- `l10n-lint`: 160 poster, 0 fel, 4 varningar. Varningarna gäller källtextens två avslutande punkter i ‘Retrieving directory contents..’ och ‘Deleting..’; svensk typografisk ellips behölls. Menyacceleratorernas fem informationsnotiser är avsiktliga eftersom understreck flyttas till svenska bokstäver.
- `svlang natural`: 160/160 fick 10/10 och inga problem; `svlang skrivregler`: inga fynd. Hunspell-flaggor är produktnamn, fackförkortningar, literalvärdet `anonymous` och menyacceleratorer.
- `swedish-foss-terminology` och `swedish-tm` bekräftade ‘Synkroniserad bläddring’. Den äldre TMX-meningen för rad 140 uppdaterades och säkerhetskopierades på `swedish-tm`-grenen `main`.
- De övriga 153 nya raderna behölls eftersom innebörden och svenska formen stämmer i sammanhanget.

## Radbeslut

| Rad | Källtext | Slutlig svensk text | Beslut |
|---:|---|---|---|
| 1 | File Transfer Client | Filöverföringsklient | Behållen |
| 2 | Transfer files using the FTP, FTPS or SFTP protocol | Överför filer via protokollen FTP, FTPS eller SFTP | Behållen |
| 3 | Connect | Anslut | Behållen |
| 4 | Disconnect | Koppla från | Behållen |
| 5 | _File | _Arkiv | Behållen |
| 6 | _Quit | A_vsluta | Behållen |
| 7 | _Help | _Hjälp | Behållen |
| 8 | _About | _Om | Behållen |
| 9 | _Edit | R_edigera | Behållen |
| 10 | Prefere_nces | _Inställningar | Behållen |
| 11 | _Bookmarks | _Bokmärken | Behållen |
| 12 | Edit bookmarks | Redigera bokmärken | Behållen |
| 13 | Add bookmark | Lägg till bokmärke | Behållen |
| 14 | Bookmarks | Bokmärken | Behållen |
| 15 | _Tools | Ver_ktyg | Behållen |
| 16 | Synchronized browsing | Synkroniserad bläddring | Behållen |
| 17 | Host: | Värd: | Behållen |
| 18 | Port: | Port: | Behållen |
| 19 | User: | Användare: | Behållen |
| 20 | Password: | Lösenord: | Behållen |
| 21 | _Disconnect | Koppla _från | Behållen |
| 22 | C_onnect | A_nslut | Behållen |
| 23 | Abort | Avbryt | Behållen |
| 24 | Transfers | Överföringar | Behållen |
| 25 | Messages | Meddelanden | Behållen |
| 26 | Communication with GnomeKeyring failed and has been disabled. | Kommunikationen med GNOME Keyring misslyckades och har inaktiverats. | Behållen |
| 27 | If the problem persists, you may want to disable it permanently | Om problemen fortsätter kan du inaktivera det permanent | Behållen |
| 28 | Overwrite | Skriv över | Behållen |
| 29 | Resume | Återuppta | Behållen |
| 30 | Append | Lägg till | Behållen |
| 31 | Skip | Hoppa över | Behållen |
| 32 | File | Fil | Behållen |
| 33 | Local size | Lokal storlek | Behållen |
| 34 | Remote size | Fjärrstorlek | Behållen |
| 35 | Action | Åtgärd | Behållen |
| 36 | File operations | Filåtgärder | Behållen |
| 37 | The following files exists on both the local and remote file system.<br>Right-click to choose what action you want to take, or set an action for all items under the list. | Följande filer finns både i det lokala och det fjärranslutna filsystemet.<br>Högerklicka för att välja en åtgärd eller ange en åtgärd som ska gälla alla objekt i listan. | Behållen |
| 38 | _Apply for all | _Tillämpa på alla | Behållen |
| 39 | <b>File operations</b> | <b>Filåtgärder</b> | Behållen |
| 40 | Password | Lösenord | Behållen |
| 41 | Permissions | Rättigheter | Behållen |
| 42 | Read | Läs | Behållen |
| 43 | Write | Skriv | Behållen |
| 44 | Execute | Kör | Behållen |
| 45 | <b>User:</b> | <b>Användare:</b> | Behållen |
| 46 | <b>Group:</b> | <b>Grupp:</b> | Behållen |
| 47 | <b>Others:</b> | <b>Övriga:</b> | Behållen |
| 48 | <b>Permissions</b> | <b>Rättigheter</b> | Behållen |
| 49 | This is an unhandled exception. Please consider filing a bug report on <br><b>http://www.bareftp.org/devel</b><br>Please include the exception details below. | Det här är ett ohanterat undantag. Överväg att skicka in en felrapport på<br><b>http://www.bareftp.org/devel</b><br>Inkludera informationen om undantaget nedan. | Behållen |
| 50 | Details | Detaljer | Behållen |
| 51 | Send command | Skicka kommando | Behållen |
| 52 | Command: | Kommando: | Behållen |
| 53 | Open Directory | Öppna katalog | Behållen |
| 54 | New Directory | Ny katalog | Behållen |
| 55 | Refresh | Uppdatera | Behållen |
| 56 | Download | Hämta | Behållen |
| 57 | Upload | Ladda upp | Behållen |
| 58 | Rename | Byt namn | Behållen |
| 59 | Delete | Ta bort | Behållen |
| 60 | Filename | Filnamn | Behållen |
| 61 | Size | Storlek | Behållen |
| 62 | Date | Datum | Behållen |
| 63 | User | Användare | Behållen |
| 64 | Group | Grupp | Behållen |
| 65 | Parent Directory | Överordnad katalog | Behållen |
| 66 | A directory named {0} already exists | En katalog med namnet {0} finns redan | Behållen |
| 67 | A file named {0} already exists | En fil med namnet {0} finns redan | Behållen |
| 68 | Directory {0} not found | Katalogen {0} hittades inte | Behållen |
| 69 | Are you sure you want to delete the selected files? | Är du säker på att du vill ta bort de markerade filerna? | Behållen |
| 70 | Delete failed. Access denied | Borttagningen misslyckades. Åtkomst nekad | Behållen |
| 71 | Access to the path {0} is denied | Åtkomst till sökvägen {0} nekas | Behållen |
| 72 | Can't change directory when not connected | Du kan inte byta katalog när du inte är ansluten | Behållen |
| 73 | Retrieving directory contents.. | Hämtar kataloginnehållet… | Behållen |
| 74 | Deleting.. | Tar bort… | Behållen |
| 75 | {0} already exists. Overwrite? | {0} finns redan. Skriv över? | Behållen |
| 76 | New folder | Ny mapp | Behållen |
| 77 | New bookmark | Nytt bokmärke | Behållen |
| 78 | Backup Bookmarks | Säkerhetskopiera bokmärken | Behållen |
| 79 | Cancel | Avbryt | Behållen |
| 80 | Save | Spara | Behållen |
| 81 | Restore Bookmarks | Återställ bokmärken | Behållen |
| 82 | Open | Öppna | Behållen |
| 83 | Are you sure you want to delete {0}? | Är du säker på att du vill ta bort {0}? | Behållen |
| 84 | <i><b>Note:</b> Password are currently stored in clear text</i> | <i><b>Obs!</b> Lösenord lagras för närvarande i klartext</i> | Behållen |
| 85 | If you don't save the password you will be prompted for it when connecting. | Om du inte sparar lösenordet får du ange det när du ansluter. | Behållen |
| 86 | This bareFTP is built without GnomeKeyring support. | Den här versionen av bareFTP har byggts utan stöd för GNOME Keyring. | Behållen |
| 87 | You can enable Gnome Keyring password storage in Preferences to encrypt your passwords. | Du kan aktivera lagring av lösenord i GNOME Keyring under Inställningar för att kryptera lösenorden. | Behållen |
| 88 | New Bookmark | Nytt bokmärke | Behållen |
| 89 | New Folder | Ny mapp | Behållen |
| 90 | Import Bookmarks | Importera bokmärken | Behållen |
| 91 | Name: | Namn: | Behållen |
| 92 | <b>Bookmark</b> | <b>Bokmärke</b> | Behållen |
| 93 | Protocol: | Protokoll: | Behållen |
| 94 | <b>Connection</b> | <b>Anslutning</b> | Behållen |
| 95 | <b>Authentication</b> | <b>Autentisering</b> | Behållen |
| 96 | General | Allmänt | Behållen |
| 97 | Remote Charset | Fjärrserverns teckenuppsättning | Behållen |
| 98 | <b>Character encoding</b> | <b>Teckenkodning</b> | Behållen |
| 99 | Show hidden files | Visa dolda filer | Behållen |
| 100 | <b>File view</b> | <b>Filvisning</b> | Behållen |
| 101 | Passive file transfers | Passiv filöverföring | Behållen |
| 102 | <b>FTP</b> | <b>FTP</b> | Behållen |
| 103 | Encrypt Data Channel | Kryptera datakanal | Behållen |
| 104 | <b>FTPS</b> | <b>FTPS</b> | Behållen |
| 105 | Local path | Lokal sökväg | Behållen |
| 106 | Remote path | Fjärrsökväg | Behållen |
| 107 | Syncronized browsing | Synkroniserad bläddring | Ändrad |
| 108 | <b>Paths</b> | <b>Sökvägar</b> | Behållen |
| 109 | Advanced | Avancerat | Behållen |
| 110 | <b>Folder</b> | <b>Mapp</b> | Behållen |
| 111 | Preferences | Inställningar | Behållen |
| 112 | Enable directory cache | Aktivera cachelagring av kataloger | Behållen |
| 113 | Message font: | Typsnitt för meddelanden: | Behållen |
| 114 | Enable logging | Aktivera loggning | Behållen |
| 115 | <b>Message view</b> | <b>Meddelandevisning</b> | Behållen |
| 116 | Preserve file permissions | Bevara filrättigheter | Behållen |
| 117 | <b>File transfer</b> | <b>Filöverföring</b> | Behållen |
| 118 | Use Gnome Keyring for passwords | Använd GNOME Keyring för lösenord | Behållen |
| 119 | <b>Bookmarks</b> | <b>Bokmärken</b> | Behållen |
| 120 | Default protocol: | Standardprotokoll: | Behållen |
| 121 | <b>Protocol</b> | <b>Protokoll</b> | Behållen |
| 122 | Network timeout (s): | Nätverkstidsgräns (s): | Behållen |
| 123 | <b>Network</b> | <b>Nätverk</b> | Behållen |
| 124 | Do one transfer at a time | Utför en överföring åt gången | Behållen |
| 125 | Maximum number of connections: | Maximalt antal anslutningar: | Behållen |
| 126 | Connection | Anslutning | Behållen |
| 127 | Default port: | Standardport: | Behållen |
| 128 | <b>FTP Connection</b> | <b>FTP-anslutning</b> | Behållen |
| 129 | <b>File transfers</b> | <b>Filöverföringar</b> | Behållen |
| 130 | Translate empty user to 'anonymous' | Ersätt tomt användarnamn med ”anonymous” | Ändrad |
| 131 | Use email as anonymous password | Använd e-postadressen som lösenord för anonym inloggning | Ändrad |
| 132 | Email address: | E-postadress: | Behållen |
| 133 | <b>Anonymous login</b> | <b>Anonym inloggning</b> | Behållen |
| 134 | <b>Protection level</b> | <b>Skyddsnivå</b> | Behållen |
| 135 | Verify server certificate | Verifiera servercertifikatet | Behållen |
| 136 | <b>Certificates</b> | <b>Certifikat</b> | Behållen |
| 137 | <b>SFTP Connection</b> | <b>SFTP-anslutning</b> | Behållen |
| 138 | Program path: | Programmets sökväg: | Behållen |
| 139 | <b>SSH</b> | <b>SSH</b> | Behållen |
| 140 | Communication with GnomeKeyring failed and has been disabled | Kommunikationen med GNOME Keyring misslyckades och har inaktiverats | Ändrad |
| 141 | Unknown encoding {0}. Check spelling. | Okänd kodning {0}. Kontrollera stavningen. | Behållen |
| 142 | Move up | Flytta uppåt | Behållen |
| 143 | Move down | Flytta nedåt | Behållen |
| 144 | Status | Status | Behållen |
| 145 | Progress | Förlopp | Behållen |
| 146 | Transfered bytes | Överförda byte | Behållen |
| 147 | Transfer rate | Överföringshastighet | Behållen |
| 148 | Time | Tid | Behållen |
| 149 | Transfer time | Överföringstid | Behållen |
| 150 | Time Elapsed | Förfluten tid | Behållen |
| 151 | SSH not found. Check your ssh program path! | SSH hittades inte. Kontrollera programmets sökväg! | Behållen |
| 152 | Clear finished transfers | Rensa slutförda överföringar | Behållen |
| 153 | Syncronized browsing disabled | Synkroniserad bläddring inaktiverad | Ändrad |
| 154 | Connecting | Ansluter | Behållen |
| 155 | Invalid port number | Ogiltigt portnummer | Behållen |
| 156 | Operation aborted | Åtgärden avbruten | Behållen |
| 157 | Connected | Ansluten | Behållen |
| 158 | You need to connect to a remote site first | Du måste ansluta till en fjärrserver först | Behållen |
| 159 | This will close the current connection. Do you want to continue connecting? | Den aktuella anslutningen stängs. Vill du ändå ansluta? | Behållen |
| 160 | Syncronized browsing enabled | Synkroniserad bläddring aktiverad | Ändrad |
