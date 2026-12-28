import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/nextcloud-budget/budget/source.po'))
nouns=dict(x.split('|',1) for x in """account|konto
accounts|konton
account summary|kontosammanfattning
budget alerts|budgetaviseringar
budget status|budgetstatus
budget summary|budgetsammanfattning
upcoming bills|kommande räkningar
effective budgets|gällande budgetar
categories|kategorier
the runway|den ekonomiska uthålligheten
tags|etiketter
transactions|transaktioner
transaction|transaktion
assets|tillgångar
asset|tillgång
snapshots|ögonblicksbilder
snapshot|ögonblicksbild
asset summary|tillgångssammanfattning
asset projection|tillgångsprognos
combined asset projection|samlad tillgångsprognos
asset value history|historik över tillgångsvärden
bills|räkningar
bill|räkning
bills due this month|räkningar som förfaller den här månaden
overdue bills|förfallna räkningar
bill summary|räkningssammanfattning
bill status|räkningsstatus
category tree|kategoriträdet
category|kategori
budget snapshot|budgetögonblicksbild
the combined budget|den samlade budgeten
debt scenario|skuldscenario
debt scenarios|skuldscenarier
debt scenario plan|skuldscenarioplan
goal|mål
goals|mål
import rule|importregel
import rules|importregler
import template|importmall
import templates|importmallar
net worth snapshot|ögonblicksbild av nettoförmögenheten
net worth snapshots|ögonblicksbilder av nettoförmögenheten
pension|pension
contribution|inbetalning
recurring contribution|återkommande inbetalning
recurring contributions|återkommande inbetalningar
recurring income|återkommande inkomst
recurring income from detected patterns|återkommande inkomster från upptäckta mönster
share|delning
contact|kontakt
tag set|etikettuppsättning
tag|etikett
global tag|global etikett
transfer|överföring
connection|anslutning
mapping|mappning
report preference|rapportinställning
the import folder|importmappen
reconciliation|avstämning
saved report|sparad rapport
settings|inställningar
setting|inställning
share configuration|delningskonfiguration
auto-share configuration|konfiguration för automatisk delning
tag sets|etikettuppsättningar
accounts: {error}|konton: {error}
account: {error}|konto: {error}
adjustment|justering
adjustment: {message}|justering: {message}
admin settings|administratörsinställningar
annual overview|årsöversikt
attachment|bilaga
attachments|bilagor
auto-share configuration|konfiguration för automatisk delning
balance|saldo
balance history|saldohistorik
bank|bank
bill suggestions|räkningsförslag
bill: {message}|räkning: {message}
bills calendar|räkningskalender
bills from detected patterns|räkningar från upptäckta mönster
budget adjustment|budgetjustering
budget report|budgetrapport
cash flow forecast|kassaflödesprognos
cash flow report|kassaflödesrapport
category monthly report|månatlig kategorirapport
category spending|utgifter per kategori
column preferences|kolumninställningar
column visibility|kolumnsynlighet
combined budgets|samlade budgetar
combined pension projection|samlad pensionsprognos
comparison|jämförelse
comparison report|jämförelserapport
configuration|konfiguration
connection settings|anslutningsinställningar
contact details|kontaktuppgifter
contributions|inbetalningar
cross-tabulation|korstabell
dashboard layout|panelens layout
dashboard lock state|panelens låsstatus
data|data
data: {error}|data: {error}
debt summary|skuldsammanfattning
debts|skulder
default categories|standardkategorier
duplicate categories|dubblettkategorier
duplicates|dubbletter
enhanced forecast|utökad prognos
envelope setting|kuvertinställning
envelope transfers|kuvertöverföringar
exchange rates|växelkurser
expected income|förväntad inkomst
expenses|utgifter
forecast|prognos
forecast data|prognosdata
goal forecast|må lprognos
goal progress|måluppfyllelse
global tags|globala etiketter
import|import
import history|importhistorik
income|inkomst
income and expenses report|rapport över inkomster och utgifter
income report|inkomstrapport
income summary|inkomstsammanfattning
institutions|institutioner
interest rate|räntesats
investments|investeringar
live forecast|aktuell prognos
manual rate|manuell kurs
mappings|mappningar
money to goal|pengar till mål
net worth|nettoförmögenhet
overdue bills|förfallna räkningar
payoff plan|återbetalningsplan
pending shares|väntande delningar
pension activity|pensionsaktivitet
pension projection|pensionsprognos
pension summary|pensionssammanfattning
pensions|pensioner
projects|projekt
rate change|kursändring
reconciliation history|avstämningshistorik
reconciliation session|avstämningssession
recurring budgets|återkommande budgetar
report|rapport
report preferences|rapportinställningar
rule|regel
rule groups|regelgrupper
rules|regler
saved reports|sparade rapporter
savings goals|sparmål
scenario|scenario
selected bills|valda räkningar
selected income sources|valda inkomstkällor
selected transfers|valda överföringar
settlement|reglering
shares|delningar
sharing data|delningsdata
snapshot months|månader för ögonblicksbilder
spending report|utgiftsrapport
spending trends|utgiftstrender
splits|uppdelningar
summary report|sammanfattande rapport
system info|systeminformation
tag dimensions|etikettdimensioner
tag options|etikettalternativ
tag combination report|rapport över etikettkombinationer
tag set breakdown|fördelning per etikettuppsättning
tag trend report|rapport över etiketttrender
transaction counts|antal transaktioner
transaction tags|transaktionsetiketter
transfer|överföring
transfers|överföringar
uncategorized transactions|okategoriserade transaktioner
upcoming income|kommande inkomster
the balance|saldot
the budget alert filter|filtret för budgetaviseringar
the category file|kategorifilen
the envelope transfer|kuvertöverföringen
the expense|utgiften
the files waiting for review|filerna som väntar på granskning
the getting started checklist|startchecklistan
the import folder|importmappen
the import folders|importmapparna
the one-off|engångsposten
the portfolio|portföljen
the price|priset
the project|projektet
the runway forecast|prognosen för ekonomisk uthållighet
the runway settings|inställningarna för ekonomisk uthållighet
the sample data|exempeldata
the security|värdepapperet
the split|uppdelningen
the transaction|transaktionen
the transactions|transaktionerna
the year plan|årsplanen
bills calendar|räkningskalender
forecast data|prognosdata
YoY data|årsjämförelsedata""".replace('må lprognos','målprognos').splitlines())
verbs={'retrieve':'hämta','create':'skapa','update':'uppdatera','delete':'ta bort','add':'lägga till','save':'spara','load':'läsa in','fetch':'hämta','remove':'ta bort','complete':'slutföra','process':'bearbeta','import':'importera','export':'exportera','link':'länka','set':'ange','calculate':'beräkna','connect':'ansluta till','read':'läsa','generate':'generera','apply':'tillämpa','reconcile':'stämma av'}
def translate(s):
 if s=='Failed to load settings':return 'Det gick inte att läsa in inställningarna'
 m=re.fullmatch(r'Failed to (\w+) (.+)',s)
 if m and m[1] in verbs and m[2] in nouns:
  return 'Det gick inte att '+verbs[m[1]]+' '+nouns[m[2]]
 return None
out=polib.POFile();out.metadata={'Project-Id-Version':'Nextcloud Budget','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for e in src:
 t=translate(e.msgid)
 if t is not None and not e.msgid_plural:
  assert sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',e.msgid))==sorted(re.findall(r'%\d+\$[a-z]|%[nsd]|\{\w+\}',t)),e.msgid
  out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'budget-structured.po'));print('entries',len(out))
