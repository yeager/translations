import gzip,json
from pathlib import Path
D=Path(__file__).parent
with gzip.open(D/'live-rows.json.gz','rt',encoding='utf-8') as f:live=json.load(f)
missing=[x for x in live if not x['target']]
T={
'Unable to open license file. Please check your install directory or the Scribus website for licensing information.':'Det gick inte att öppna licensfilen. Kontrollera installationskatalogen eller läs mer om licensen på Scribus webbplats.',
'Create P&DF...':'Skapa P&DF…',
'Clear Direct Character Formatting':'Rensa direkt teckenformatering',
'Clear Direct Paragraph Formatting':'Rensa direkt styckeformatering',
'Create a PDF from the document':'Skapa en PDF-fil från dokumentet',
'This layer is visible but set to not print, or vice versa. Verify if the layer visibility is supposed to be different to the printability.':'Lagret är synligt men inställt på att inte skrivas ut, eller tvärtom. Kontrollera om lagret verkligen ska ha olika inställningar för synlighet och utskrift.',
'Layer name used more than once':'Lagernamnet används flera gånger',
'One or more layers have the same name. Layers are identified by name in the Layers palette, in scripts and in exported PDF layers, so give each layer its own name. PDFs in particular require individually named layers.':'Ett eller flera lager har samma namn. Lager identifieras med namn i lagerpaletten, i skript och i exporterade PDF-lager. Ge därför varje lager ett unikt namn. PDF-filer kräver särskilt att varje lager har ett eget namn.',
'&Columns':'&Kolumner',
'Delete all horizontal guides from the current page':'Ta bort alla vågräta stödlinjer från den aktuella sidan',
'Delete all vertical guides from the current page':'Ta bort alla lodräta stödlinjer från den aktuella sidan',
'Lock guides':'Lås stödlinjer',
'Clear Guides':'Rensa stödlinjer',
'Rows && Columns':'Rader && kolumner',
'&Rows':'&Rader',
'Gap':'Avstånd',
'Finish editing':'Slutför redigeringen',
'Change layer indicator color':'Ändra färg på lagerindikatorn',
"Each layer's indicator color appears on the canvas when layer indicators are enabled. Click a layer's swatch to change its indicator color.":'Varje lagers indikatorfärg visas på arbetsytan när lagerindikatorer är aktiverade. Klicka på lagrets färgruta för att ändra indikatorfärgen.',
'Move Control Points Asymetrically':'Flytta kontrollpunkter asymmetriskt',
'Move Control Points Symmetrically':'Flytta kontrollpunkter symmetriskt',
'Create PDF':'Skapa PDF',
'Create one PDF file for eac&h page':'Skapa en PDF-fil för &varje sida',
'Open PDF after creation':'Öppna PDF-filen efter att den har skapats',
'&Create':'&Skapa',
'Create a separate PDF file for each page. Page numbers are added automatically. This is useful for PDF imposition in commercial printing.':'Skapa en separat PDF-fil för varje sida. Sidnummer läggs till automatiskt. Det är användbart vid PDF-utskjutning för kommersiell tryckning.',
'Open the created PDF in the PDF viewer configured in External Tools preferences when creating a single PDF file.':'När du skapar en enskild PDF-fil kan du öppna den i PDF-läsaren som är inställd under Externa verktyg.',
'Create is disabled for PDF/X until the required Info String is entered on the Pre-Press tab.':'Knappen Skapa är inaktiverad för PDF/X tills den nödvändiga Info-strängen har angetts under fliken Förtryck.',
'The page range is invalid.\nPlease check it and try again.':'Sidintervallet är ogiltigt.\nKontrollera det och försök igen.',
'The folder %1 does not exist and will be created, continue?':'Mappen %1 finns inte och kommer att skapas. Vill du fortsätta?',
'Manage Master Pages':'Hantera mallsidor',
'A unique identifier for the document, for example a URI a string conforming to an identification system. Examples: urn:isbn:9781234567897, urn:issn:1234-5678, doi:10.1000/182 or urn:uuid:...':'En unik identifierare för dokumentet, till exempel en URI (en sträng som följer ett identifieringssystem). Exempel: urn:isbn:9781234567897, urn:issn:1234-5678, doi:10.1000/182 eller urn:uuid:...',
'Image Output Quality:':'Bildkvalitet för utdata:',
'Output quality for lossy compression methods: the Maximum setting will produce the best quality but bigger file size, the Minimum setting will produce smaller file sizes at the cost of a reduction of the visual output quality. Note that a quality level does not directly determine the size of the resulting image - both size and quality loss vary from image to image at any given quality level. Even with Maximum selected, there is always some quality loss with jpeg.':'Kvaliteten vid förlustgivande komprimering: inställningen Maximum ger högst kvalitet men större filer. Inställningen Minimum ger mindre filer på bekostnad av bildkvaliteten. Observera att kvalitetsnivån inte direkt avgör den resulterande bildens filstorlek. Filstorleken och kvalitetsförlusten varierar mellan bilder även vid samma kvalitetsnivå. Även med Maximum valt uppstår alltid en viss kvalitetsförlust vid JPEG-komprimering.',
'Check for visible/printable mismatch in layers':'Kontrollera om lagers synlighet och utskrift skiljer sig åt',
'Check for duplicate layer names':'Kontrollera om lagernamn är dubbletter',
'The point on the selected page item where the X, Y, and rotation values refer to.':'Den punkt på det markerade objektet på sidan som X-, Y- och rotationsvärdena avser.',
'Cannot clear formatting on a non-text frame.':'Det går inte att rensa formateringen i en ram som inte innehåller text.',
'HEIF':'HEIF',
'Layer %1':'Lager %1',
'Scribus Stylesheet':'Formatmall för Scribus',
'Failed to load the stylesheet: %1':'Det gick inte att läsa in formatmallen: %1',
'Document Loader':'Dokumentinläsare',
'Removed local numbering overrides added by an earlier version of Scribus. Paragraphs repaired: %1':'Lokala numreringsåsidosättningar som lagts till i en tidigare version av Scribus har tagits bort. Reparerade stycken: %1',
'Generate Table of Contents and Indexes':'Generera innehållsförteckningar och register',
'Output &Quality:':'Utmatnings&kvalitet:',
'Remove horizontal guides':'Ta bort vågräta stödlinjer',
'Remove vertical guides':'Ta bort lodräta stödlinjer',
}
assert len(missing)==49 and all(x['source'] in T for x in missing),(len(missing),[x['source'] for x in missing if x['source'] not in T])
for x in missing:x.update(before=x['target'],target=T[x['source']])
(D/'review-proposal.json').write_text(json.dumps(missing,ensure_ascii=False,indent=2)+'\n')
for x in missing:print(f"{x['resource']} | {x['source']} → {x['target']}")
