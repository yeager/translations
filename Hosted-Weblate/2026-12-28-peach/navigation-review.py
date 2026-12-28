import json,pathlib
root=pathlib.Path(__file__).parent
pairs="""AI connections|AI-anslutningar
Diagnostics|Diagnostik
Downloads|Hämtningar
Feeds|Flöden
Library|Bibliotek
Maintenance|Underhåll
Network|Nätverk
Enter a valid non-negative duration. The maximum must be greater than 0.|Ange en giltig, icke-negativ varaktighet. Maxvärdet måste vara större än 0.
Maximum duration (minutes)|Maximal varaktighet (minuter)
Max (min)|Max (min)
Minimum duration (minutes)|Minimal varaktighet (minuter)
Min (min)|Min (min)
{{count, number}} min|{{count, number}} min
No limit|Ingen gräns
Duration range (minutes)|Intervall för varaktighet (minuter)
Agencies|Agenturer
Creators|Skapare
Saved filters|Sparade filter
Series|Serier
Studios|Studior
Follows|Följningar
Manage tags|Hantera taggar
New follow|Ny följning
Collection|Samling
Discover|Upptäck
New releases|Nya utgåvor
Online catalog|Onlinekatalog
Wanted|Önskade
Tasks|Uppgifter
Library tools|Biblioteksverktyg
Settings|Inställningar
HD upgrades|HD-uppgraderingar
Review|Granska
Stats|Statistik
Subscriptions|Prenumerationer
Taste|Smakprofil
Trash|Papperskorg
Favorites|Favoriter
JAV|JAV
Preferences|Gränssnittsinställningar
Review categories|Granskningskategorier
Sidebar|Sidofält
Tag vocabulary|Taggordlista
Vertical|Vertikal
Search {{term}}|Sök efter {{term}}
Appearance|Utseende
Content|Innehåll
Playback|Uppspelning
Search|Sök
Actress avatars|Skådespelarnas profilbilder
Uncertain code directories|Osäkra kodkataloger
Creator tags|Skapartaggar
End card evidence|Underlag från slutbilder
FC2 comment flags|Flaggade FC2-kommentarer
FC2 similar codes|Liknande FC2-koder
Label logos|Etikettlogotyper
Metadata fields|Metadatafält
Western identities|Västerländska identiteter
All|Alla
Flagged|Flaggade
Following|Följer
Home|Hem
Immersive|Omslutande vy
Manage|Hantera
Performers|Medverkande
Playlists|Spellistor
Tags|Taggar
Show fewer in {{title}}|Visa färre i {{title}}
Content tags|Innehållstaggar
Duration|Varaktighet
Show all in {{title}}|Visa alla i {{title}}
Tags in Following|Taggar under Följer
Orientation|Orientering
Region|Region
Release year|Utgivningsår
Storage|Lagring
Video properties|Videoegenskaper
Resize sidebar, double-click or press Enter to reset|Ändra sidofältets bredd. Dubbelklicka eller tryck på Enter för att återställa.
{{count}} px|{{count}} px
Double-click to reset|Dubbelklicka för att återställa
Reordering canceled|Omordningen avbröts
{{label}}, moved to position {{position}}|{{label}} flyttades till position {{position}}
Order unchanged|Ordningen är oförändrad
Online|Online
Local|Lokal"""
mapping=dict(line.split('|',1) for line in pairs.splitlines())
obj=json.loads((root/'original/navigation/en.json').read_text())
missing=set()
def tr(x):
 if isinstance(x,dict):return {k:tr(v) for k,v in x.items()}
 if x not in mapping:missing.add(x);return x
 return mapping[x]
out=tr(obj)
print('missing',missing)
if missing:raise SystemExit(1)
(root/'reviewed').mkdir(exist_ok=True)
(root/'reviewed/navigation.sv.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
