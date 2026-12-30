"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'viking':('Redigerare, analysverktyg och visare för GPS-data',
 wrap('Viking strävar efter att vara lättanvänt men ändå kraftfullt för en mängd olika GPS-relaterade uppgifter. Det använder ett hierarkiskt lagersystem för att ordna GPS-data, kartor och andra lagertyper med rumsliga data, exempelvis koordinatlinjer.')+P+
 wrap('Några av de saker du kan använda Viking till är:')+P+bullets([
 'Ladda upp och ner brytpunkter och spår till och från GPS-enheter.',
 'Följa GPS-positioner och spela in spår i realtid.',
 'Importera och exportera gpx-filer.',
 'Förbereda spår och brytpunkter för resor med kartor från tjänster som OpenStreetmap och Terraserver. Du behöver bara ladda upp data till din GPS innan du åker. Kartorna tillsammans med dina spår och brytpunkter kan också skrivas ut och användas under resan.',
 'Efter resan kan spår och brytpunkter från GPS-enheten laddas ner, lagras, hanteras och återanvändas vid senare resor.',
 'Analysera terrängfordons- (OHV) och vandringsturer för att förstå var du färdades och hur långt du var från något.',
 'Skapa brytpunkter och spår att följa för att enkelt ta dig till en plats där du aldrig varit eller saknar GPS-data för men där det finns Terraserver-kartor.',
 'Skapa kartor med koordinatlinjer.',
 'Analysera hastigheten på olika platser och lägga till brytpunkter där du glömde att markera en men saktade ner eller stannade.'],'*')),
 'aerc':('En bra e-postklient',
 wrap('aerc är en e-postklient som körs i terminalen. Den är mycket effektiv och utbyggbar, perfekt för den kräsne hackern. Några av dess mer intressanta funktioner är:')+P+bullets([
 'Redigera e-post i en inbäddad terminal på tmux-vis så att du kan kontrollera inkommande e-post och hänvisa till andra trådar medan du skriver svar',
 'Visa HTML-e-post med en interaktiv webbvisare i terminalen, markera ändringar i patchar och bläddra med en inbäddad less-session',
 'Tangentbindningar i Vim-stil och ett system för ex-kommandon som möjliggör kraftfull automatisering med en enda tangenttryckning',
 'Förstklassigt stöd för att arbeta med git och e-post',
 'Öppna en ny flik med en terminalemulator och ett körande skal för enkel åtkomst till närliggande git-arkiv för parallellt arbete',
 'Stöd för flera konton med bakändarna IMAP, Maildir, Notmuch, Mbox och JMAP samt överföringsprotokollen IMAP, JMAP, SMTP och sendmail.',
 'Asynkront stöd för IMAP och JMAP gör att gränssnittet aldrig låser sig på grund av en instabil nätverksanslutning.',
 'Effektiv nätverksanvändning – aerc hämtar bara den information som behövs för att visa gränssnittet, vilket ger snabb respons och låg bandbreddsanvändning.',
 'Trådning av e-post med och/eller utan stöd från IMAP-servern.',
 'PGP-signering, kryptering och verifiering med GNUpg.',
 '100 % fri programvara med öppen källkod!'],'*')),
 'cgit':('Mycket snabbt webbgränssnitt för Git-arkiv, skrivet i C',
 wrap('Det här är ett försök att skapa ett snabbt webbgränssnitt för versionshanteringssystemet (SCM) Git, med en inbyggd cache för att minska belastningen på serverns in- och utmatning.')+P+wrap('Funktioner:')+'\n'+bullets([
 'Grundläggande bläddring i arkiv (loggar, diffar, träd med mera)',
 'Cachelagring av genererad HTML',
 'URL:er för kloning (implementerar dumb HTTP-transport)',
 'Flöden för incheckningar (atom-format)',
 'Upptäckt av Git-arkiv',
 'Arkiv som skapas vid behov för taggar och incheckningar',
 'Stöd för insticksmoduler för exempelvis syntaxmarkering',
 'Diffar sida vid sida',
 'Enkel tids- och författarstatistik',
 'Enkelt stöd för virtuella värdar (makroexpansion)',
 'Förstår GitWebs projektlistor',
 'Förstår gitweb.owner i Git-konfigurationsfiler',
 'Har ett omfattande filtreringsramverk med skript eller en inbyggd Lua-tolk'] ,'*')),
 'mdbtools':('Verktyg för JET-/MS Access-databaser (MDB)',
 wrap('Det här är olika verktyg för att hantera JET-/MS Access-databasfiler (MDB):')+'\n'+bullets([
 'utils – tillhandahåller kommandoradsverktyg för att lista tabeller, exportera schema och data, visa filversioner och annat användbart',
 'mdb-sql – ett SQL-verktyg för kommandoraden som låter dig skriva SQL-frågor och få resultat'],'*')),
}
