"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'xmount':('Verktyg för korsmontering av diskavbildningsformat',
 wrap('xmount kan konvertera mellan flera in- och utformat för hårddiskavbildningar medan de används. xmount skapar ett virtuellt filsystem med FUSE (Filesystem in Userspace) som innehåller en virtuell representation av indataavbildningen.')+P+
 wrap('Den virtuella representationen kan vara i råformatet DD, Apples Disk Image-format (DMG), VirtualBox virtuella diskfilformat (VDI), Microsofts Virtual Hard Disk Image-format (VHD) eller VMwares VMDK-format.')+P+
 wrap('Indataavbildningar kan vara filer i råformatet DD, EWF (Expert Witness Compression Format), AFF (Advanced Forensic Format), VDI (VirtualBox Virtual Disk Image) eller QCOW (QEMU Copy On Write).')+P+
 wrap('Dessutom stöder xmount virtuell skrivåtkomst till utdatafilerna som omdirigeras till en cachefil. Det gör det exempelvis möjligt att starta från insamlade hårddiskavbildningar med QEMU, KVM, VirtualBox, VMware eller liknande.')),
'aidl':('Bindningsgenerator för AIDL-gränssnitt',
 wrap('aidl är ett verktyg som genererar Java- och/eller C++-kod från Androids Android Interface Definition Language (AIDL). AIDL liknar andra IDL-språk du kan ha arbetat med. Det låter dig definiera programmeringsgränssnittet som både klienten och tjänsten kommer överens om för att kommunicera med varandra genom interprocesskommunikation (IPC). På Android kan en process normalt inte komma åt en annan process minne. För att kommunicera behöver de därför dela upp sina objekt i primitiva värden som operativsystemet förstår och marshalla objekten över gränsen åt dig. Koden för detta är mödosam att skriva, så Android hanterar den åt dig med AIDL. Det här paketet tillhandahåller två verktyg:')+P+
 bullets(['”aidl” som genererar Java-bindningar.','”aidl-cpp” som genererar C++-bindningar.'],'*')+P+
 wrap('Mer information finns på https://developer.android.com/guide/components/aidl.html')),
'aspell-fa':('Persisk ordlista för GNU Aspell',
 wrap('Det här paketet innehåller alla filer som behövs för att lägga till stöd för persiska (farsi) i GNU Aspells stavningskontroll.')),
'aspell-ku':('Kurdisk ordlista för aspell',
 wrap('Det här paketet innehåller den kurdiska ordlistan för stavningskontrollen aspell.')),
'ayatana-greeter-badges':('Sessionsikoner för inloggningsskärmar baserade på LightDM',
 wrap('Arctica Greeter, Lomiri Greeter och Slick Greeter använder mycket likartade sessionsikoner för att visa vilka skrivbordssessioner som är tillgängliga för användarinloggning.')+P+
 wrap('Det här paketet tillhandahåller en mängd sådana ikoner som kompletterar dem som medföljer de nämnda inloggningsprogrammen.')),
'cntlm':('Snabb NTLM-autentiseringsproxy med tunnling',
 wrap('Cntlm är en snabb och effektiv NTLM-proxy med stöd för TCP/IP-tunnling, cachelagring av autentiserade anslutningar, ACL:er, korrekt loggning och beteende för demonen och mycket mer. Det kan ge upp till tio gånger snabbare svar än liknande NTLM-proxyservrar och samtidigt använda mångfalt mindre RAM och CPU-resurser. Manualsidan innehåller detaljerad information.')),
'enjarify':('Översätt Dalvik-bytekod till likvärdig Java-bytekod',
 wrap('Android-program är Java-program som körs på en anpassad virtuell maskin som ingår i Androids operativsystem, Dalvik VM. Deras bytekod skiljer sig från vanliga Java-programs bytekod.')+P+
 wrap('Enjarify kan översätta Dalvik-bytekoden tillbaka till likvärdig Java-bytekod, vilket förenklar analys av Android-program.')),
'fonts-cmu':('Uppsättningar av typsnitten Computer Modern Unicode',
 wrap('Tillhandahåller en uppsättning typsnitt av typen Computer Modern Unicode. OpenType-filer ingår.')+P+
 wrap('De bygger på METAFONT-versionen av Computer-typsnitten och innehåller många ytterligare tecken.')+P+
 wrap('Typsnitten innehåller glyfer från teckenuppsättningarna Latin1, kyrilliska och grekiska.')),
'fonts-smc-karumbi':('Karumbi, typsnitt för malayalam',
 wrap('Det här paketet tillhandahåller typsnittet Karumbi för malayalamskrift, som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.')),
'gftp-text':('Färglagd FTP-klient i textläge med GLib',
 wrap('Textversionen av gFTP är en flertrådad FTP-klient som körs i konsolen och är skriven med GLib.')+P+
 wrap('Funktioner i gFTP:')+'\n'+bullets([
 'Samtidiga hämtningar','Återupptagning av avbrutna filöverföringar','Köer för filöverföringar',
 'Hämtning av hela kataloger','Stöd för FTP- och HTTP-proxyservrar','Cachelagring av fjärrkataloger',
 'Passiva och aktiva filöverföringar','Stöd för dra och släpp','Bokmärkesmeny',
 'Stöd för filöverföringar med SSH och SSH2','Stöd för FXP-överföringar',
 'Stoppknapp och många fler funktioner'],'*')),
'hspell':('Hebreisk stavningskontroll och morfologisk analysator',
 wrap('Hspell är en stavningskontroll för hebreiska. Den kontrollerar skrift utan nikkud (Ktiv Male) och följer reglerna som fastställts av Akademin för hebreiska språket.')+P+
 wrap('Det här paketet tillhandahåller både ett kommandoradsverktyg och ett statiskt bibliotek.')),
'junit5':('Ramverk för regressionstester i Java, JUnit',
 wrap('JUnit är ett ramverk för att skriva upprepningsbara tester.')+P+
 wrap('Till skillnad från tidigare versioner av JUnit består JUnit 5 av flera olika moduler från tre delprojekt, JUnit Platform, JUnit Jupiter och JUnit Vintage.')+P+
 wrap('JUnit Platform fungerar som grund för att starta testramverk på JVM. Det definierar också TestEngine-API:et för att utveckla ett testramverk som körs på plattformen. Plattformen tillhandahåller dessutom en Console Launcher för att starta plattformen från kommandoraden och en JUnit 4-baserad Runner för att köra valfri TestEngine på plattformen i en JUnit 4-baserad miljö. Fullvärdigt stöd för JUnit Platform finns också i populära IDE:er och byggverktyg.')+P+
 wrap('JUnit Jupiter är kombinationen av den nya programmeringsmodellen och utökningsmodellen för att skriva tester och tillägg i JUnit 5. Delprojektet Jupiter tillhandahåller en TestEngine för att köra Jupiter-baserade tester på plattformen.')+P+
 wrap('JUnit Vintage tillhandahåller en TestEngine för att köra JUnit 3- och JUnit 4-baserade tester på plattformen.')),
}
