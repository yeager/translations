from pathlib import Path
import yaml
p=(Path(__file__).resolve().parents[1]/'proposed/config/locales')
f=p/'achievement_collections.sv.yml'
d=yaml.safe_load(f.read_text())
fix={
'intro':'Utforska städer, återbesök favoritplatser och samla årstider, nationalparker och geografiska milstolpar utifrån din registrerade historik.',
'search_places':'Sök bland dina platser',
'add':'Lägg till i samlingen',
'remove':'Ta bort från samlingen',
'no_places':'Inga platser matchar. Skapa eller spara en plats för att starta en personlig samling.',
'filter_series':'Filtrera samlingar',
'open_map':'Öppna utforskningskartan',
'fog_rules':'All registrerad historik öppnar fasta H3-celler som delas med stadskorten. En giltig observation på marken öppnar en cell. Flygningar räknas inte. När du ändrar datumintervallet markeras de första upptäckterna och äldre celler förblir öppna.',
'city_catalog_note':'Gränskatalogen omfattar Berlin, Hamburg, Dresden och 27 städer i Bulgarien. För städer används de administrativa landgränserna, inklusive skogar och ytterområden. Fler städer kan läggas till genom en versionshanterad kataloguppdatering. Städer som saknas ersätts aldrig med en cirkel.',
'catalog_preparing':'Katalogen över stads- och parkgränser förbereds i bakgrunden.',
'city_progress':'%{percent}% · %{area} km² öppnade',
'city_public_level':'Stadsutforskning · nivån %{percent}%',
'source_boundary':'Visa den ursprungliga gränsen',
'share_mosaic':'Ta med min utforskningsmosaik på det offentliga kortet',
'mosaic_privacy_note':'Offentliga kort visar normalt en generell stadssiluett och uppnådd nivå. En delad mosaik döljer alla celler som berör en integritetszon och räknar om de offentliga framstegen, som kan vara mindre än dina privata.',
'calculating':'Beräknar din registrerade historik. Korten visas när bakgrundsberäkningen är klar.',
'updating':'Uppdaterar din samling. Det senast konsekventa resultatet visas tills beräkningen är klar.',
'calculation_failed':'Beräkningen kunde inte slutföras. Din tidigare samling behålls och beräkningen görs om.',
'timezone_required':'Det gick inte att fastställa en enda tidszon för den här platsen. Välj dess lokala IANA-tidszon nedan.',
'timezone':'Platsens tidszon: %{zone}',
'choose_timezone':'Välj platsens tidszon',
'private_place':'Den här platsen täcks av en integritetszon. Dess personliga kort kan inte publiceras.',
'notification_title':'%{name} har låsts upp!',
'notification_content':'Din registrerade historik har låst upp ett nytt kort i din personliga samling.',
'regions_progress':'%{count}/%{target} regioner',
'observed_time':'%{minutes} observerade minuter',
'nature_catalog_note':'Den här pilotkatalogen omfattar nationalparkerna Harz, Sachsiska Schweiz och Eifel i Tyskland samt Rila, Pirin och Centrala Balkan i Bulgarien. Det är ett utvalt regionalt urval, inte en fullständig lista. Ytterligare parker kräver en versionshanterad kataloguppdatering.',
'public_privacy_note':'Offentliga framsteg utesluter observationer inom integritetszoner och kan vara mindre än dina privata framsteg. Offentliga sidor och bilder pausas medan ändringar av gränser, tidszoner eller integritetszoner tillämpas.',
'regions.north':'Norra halvklotet','regions.south':'Södra halvklotet','regions.ne':'Nordöstra fjärdedelen','regions.nw':'Nordvästra fjärdedelen','regions.se':'Sydöstra fjärdedelen','regions.sw':'Sydvästra fjärdedelen','regions.antarctic':'Antarktiska regionen',
'return_waiting':'Ett nytt besök räknas som ett återbesök',
'return_years.one':'Återbesök efter minst 1 år','return_years.other':'Återbesök efter minst %{count} år',
'seasons_progress':'%{count}/4 årstider','series.year_round':'Året runt','series.city':'Stadsutforskare','series.parks':'Natur','series.milestone':'Geografisk milstolpe',
'description.milestone':'Registrera tid i olika delar av världen.',
'rules.return':'Ett besök på minst 20 minuter efter ett uppehåll på 1, 3 eller 5 kalenderår sedan det förra kvalificerande besöket låser upp en nivå. Uppehållen avser din sparade historik. Saknade registreringar kan inte bevisa att du var borta.',
'rules.seasons':'Samla fyra separata besök på minst 20 minuter, ett per kalenderårstid. Besöken kan vara från olika år och måste börja med minst sju dagars mellanrum. I tropikerna betecknas de fyra delarna med månader. Årstiderna följer platsens tidszon.',
'rules.city':'Nivåer låses upp vid 1 %, 5 %, 10 % och 25 % av stadens administrativa landyta. En registrerad punkt som inte är en avvikelse öppnar en H3-cell med upplösning 9, utom under en identifierad flygning. Vatten räknas inte. Procentandelen mäter öppnad cellyta, inte promenerade gator. Inget mål på 100 % krävs. Kartan och kortet använder samma publicerade ögonblicksbild av utforskningen.',
'rules.park':'Registrera 30 observerade minuter inom parkens gräns under en lokal dag. Det får vara högst 10 minuter mellan på varandra följande punkter och tiden däremellan räknas. Överlappande enheter räknas en gång. Förflyttning är tillåten, men flygningar och avvikelser räknas inte.',
'rules.parks':'Nivåer låses upp efter 1, 5 och 15 olika kvalificerande nationalparker i katalogen. Varje park kräver 30 observerade minuter under en lokal dag. Den regionala katalogen är ofullständig och versionshanterad. Varje park har en beständig identitet.',
'rules.milestone':'Registrera minst 10 observerade minuter per region som krävs under en lokal dag. Det får vara högst 10 minuter mellan punkterna i ett par och tiden däremellan räknas. Överlappande enheter räknas en gång. Flygningar och avvikelser räknas inte. En marginal på 10 km utesluter ekvatorn, meridianerna 0° och 180° samt polparallellen vid spelets fasta latitud 66,56°. Detta registrerar närvaro på vardera sidan, inte en bevisad övergång.',
'periods.0':'December–februari','periods.1':'Mars–maj','periods.2':'Juni–augusti','periods.3':'September–november',
}
for k,v in fix.items():
 cur=d['sv']['achievements']['collections'];parts=k.split('.')
 for x in parts[:-1]: cur=cur[int(x) if isinstance(cur,list) else x]
 cur[int(parts[-1]) if isinstance(cur,list) else parts[-1]]=v
f.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=100))
print('corrected',len(fix))
