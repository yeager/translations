import polib, csv, hashlib
from pathlib import Path
root=Path(__file__).parent
original=root/'gnome-software-help.gnome-51.sv.original.po'
reviewed=root/'gnome-software-help.gnome-51.sv.reviewed.po'
po=polib.pofile(str(original),encoding='utf-8')
entries=[e for e in po if not e.obsolete and e.msgid]
changes={
 4:'<app>Programvara</app> stöder hantering av två typer av webbappar:',
 5:'Webbappar där AppStream-metadata levereras tillsammans med <app>Programvara</app>. Se <link href="https://gitlab.gnome.org/mwleeds/gnome-pwa-list/-/blob/main/README.md">README.md</link>.',
 6:'Webbappar som har installerats med <link href="https://apps.gnome.org/Epiphany/">GNOME Web</link>.',
 7:'Den första typen visas som tillgänglig att installera i <app>Programvara</app> (om distributionen har aktiverat funktionen), medan den andra typen bara visas i <app>Programvara</app> efter att den har installerats via GNOME Web. Om du avinstallerar en sådan app och vill installera den igen måste du göra det via GNOME Web.',
 8:'Här är stegen för att installera en webbapp med GNOME Web:',
 9:'Klicka på appens <gui style="button">Meny</gui>-knapp längst upp till höger, som bilden nedan visar.',
 10:'Klicka på menyobjektet <gui style="menuitem">Installera som webbapp…</gui>. Då öppnas dialogrutan där du skapar webbappen.',
 15:'Verket omfattas av licensen <_:link-1/>.',
 17:'Introduktion till programvarulicenser',
 19:'Inledning',
 20:'Program kan vara fri programvara med öppen källkod eller proprietär programvara. Det påverkar vilka friheter du har som användare. Om ett program är <link href="https://en.wikipedia.org/wiki/Free_and_open-source_software">fri programvara med öppen källkod (free/open source software, FOSS)</link> får du använda det, kopiera det, studera och ändra källkoden. Proprietär programvara ger dig inte dessa friheter. FOSS-programvara är ofta gratis, men inte alltid.',
 21:'Eftersom källkoden till FOSS-programvara är tillgänglig kan användarna bidra till utvecklingen genom att lägga till funktioner, översätta programmet och rätta fel som påverkar dem. De kan granska koden och kontrollera att ändringarna inte är skadliga. De kan lära sig av källkoden och använda den som grund för egna FOSS-program.',
 22:'FOSS-programvara är <link href="https://www.unesco.org/en/open-solutions">en samhällsnytta</link>.',
 23:'Användare kan inte granska proprietära program. Därför måste du lita på att utvecklarna har ditt bästa för ögonen och inte har några intressekonflikter.',
 24:'Läs mer om <link href="https://en.wikipedia.org/wiki/Free_and_open-source_software#Benefits_over_proprietary_software">fördelarna med FOSS jämfört med proprietär programvara</link>.',
 30:'<app>Programvara</app> visar skärmbilder på programmets detaljsida. De bör vanligtvis visa olika fönster och dialogrutor i programmet, så att användaren snabbt får en bild av programmets funktioner och utseende.',
 31:'När programmets metainfofil innehåller flera skärmbilder visar <app>Programvara</app> dem i en karusell.',
 32:'Om programmets metainfofil inte innehåller några skärmbilder visas en platshållarikon med texten <code>No Screenshots</code>:',
 33:'Platshållarikonen kan se annorlunda ut om du använder ett anpassat ikontema.',
 34:'Programmets användargränssnitt ändras ibland, vilket kan göra skärmbilderna inaktuella. Kontrollera därför att skärmbilderna fortfarande stämmer, även om <app>Programvara</app> visar dem.',
 35:'Du kan förbättra informationen om programmets skärmbilder:',
 36:'<link xref="#how-to-add-missing-app-screenshots">Så lägger du till saknade skärmbilder för program</link>',
 37:'Programmets informationsfält',
 38:'Programmets informationsfält i <app>Programvara</app> är en samling rutor på detaljsidan. De visar följande information.',
 43:'Här visas programmets informationsfält för appen <app>Programvara</app>:',
 45:'Rutorna visas i ordningen ovan, med <code>Storage</code>-rutan till vänster.',
 48:'<app>Programvara</app> visar en lagringsruta på programmets detaljsida. Om programmet inte är installerat visas den uppskattade nedladdningsstorleken. Om det är installerat visas hur mycket lagringsutrymme det använder.',
 49:'Storlekarna beräknas utifrån uppgifter från bakänden för <app>Programvara</app> (till exempel Flatpak eller ett RPM-paket). De anges inte i programmets metadata. Du kan alltså inte påverka den här rutan genom att redigera programmets metainfofil. Avsnittet finns med för fullständighetens skull.',
 51:'<app>Programvara</app> visar en säkerhetsruta på programmets detaljsida. Den sammanfattar om programmet verkar säkert att installera och köra eller om du bör vara försiktig innan du litar på det.',
 52:'Rutan kombinerar information om vilka behörigheter programmet begär när det körs (till exempel att läsa dina filer) med information om hur det har utvecklats. Fri programvara med offentligt tillgänglig källkod kan vara säkrare än proprietär programvara, eftersom koden går att granska.',
 53:'När du klickar på rutan visas vilka behörigheter programmet begär samt viss information om dess licens och körmiljö.',
 55:'<link xref="#how-to-fix-incorrect-safety-and-permissions-information">Så åtgärdar du felaktig information om säkerhet och behörigheter</link>',
 57:'<app>Programvara</app> visar en ruta för hårdvarustöd på programmets detaljsida. Den jämför programmets hårdvarukrav med datorns kapacitet för att visa eventuella inkompatibiliteter eller krav som inte uppfylls, eller bekräfta att programmet bör fungera utan problem.',
 58:'Koden kontrollerar följande hårdvara. Stöd för fler typer kan läggas till senare.',
 59:'Om det finns eller behövs en styrplatta, mus eller ett tangentbord',
 61:'Minsta och rekommenderade skärmstorlek som programmet kan skalas till',
 62:'Det går inte att säkert avgöra om en spelkontroll är <em>ansluten</em>, eftersom den ofta är frånkopplad när den inte behövs vid vanlig datoranvändning.',
 63:'När du klickar på rutan visas programmets olika hårdvarukrav och om något av dem inte uppfylls.',
 65:'<link xref="#how-to-add-missing-hardware-information">Så lägger du till information om saknad hårdvara</link>',
 67:'<app>Programvara</app> visar en åldersgräns på programmets detaljsida. Den anger vilken åldersgrupp programmet passar för, utifrån de typer av innehåll som programmet uppger att det innehåller. Informationen sammanfattas på ett sätt som liknar åldersmärkningen av spel och filmer i ditt land.',
 68:'Det kan till exempel visa om ett spel innehåller våld eller om ett program har reklam i appen.',
 69:'När du klickar på rutan visas vilka typer av innehåll programmet har och hur allvarligt eller omfattande innehållet är.',
 70:'Du kan förbättra informationen om åldersgränsen:',
 71:'<link xref="#how-to-add-missing-content-rating-information">Så lägger du till information om saknad innehållsklassificering</link>',
 73:'<app>Programvara</app> visar om ett program är <link href="https://en.wikipedia.org/wiki/Free_and_open-source_software">fri programvara</link> eller om licensen är proprietär, särskild eller okänd. Rutan innehåller mer information om projektets licens och listar några av fördelarna med fri programvara. <link xref="software-licensing#introduction">Läs mer</link>',
 74:'Ibland är licensinformationen felaktig, så ett program som egentligen är fri programvara visas som ”proprietärt”. Licensinformationen kan också saknas.',
 75:'<app>Programvara</app> markerar fria licenser och licenser för öppen källkod med grönt, proprietära och särskilda licenser med gult och okända licenser med grått.',
 77:'<link xref="#how-to-fix-incorrect-licensing-information">Så åtgärdar du felaktig licensinformation</link>',
 79:'<app>Programvara</app> visar länkar till programmets resurser i rutan med länkar. Här är de:',
 81:'Länk för donationer',
 83:'Länk för felrapportering',
 86:'Vilka länkar som visas beror på vilka som finns i programmets metainfofil.',
 87:'Om programmets metainfofil saknar länkar visas följande ruta med ett frågetecken.',
 91:'Program som lyfts fram i <app>Programvara</app> visas i en karusell högst upp i huvudfönstret, som på bilden här. Varje ruta i karusellen får automatiskt en bakgrundsfärg från programmets ikon. Ibland passar färgen inte, och då kan programutvecklaren ange en annan.',
 95:'Varifrån metadata hämtas',
 96:'All metadata om programmets hårdvarukrav, lämpliga åldersgrupper och säkerhet vid installation hämtas från programmets metainfofil.',
 97:'Metainfofilen är en XML-fil. Filformatet beskrivs i <link href="https://www.freedesktop.org/software/appstream/docs/">AppStream-specifikationen</link>.',
 101:'Om metadata saknas för ett program kan <app>Programvara</app> bara göra en uppskattning och därför inte visa så mycket information i gränssnittet. De uppskattningar som <app>Programvara</app> gör utgår från att de flesta program är avsedda för datorer.',
 103:'Så bidrar du med information som saknas',
 109:'Så lägger du till saknade skärmbilder för program',
 104:'Om du märker att programmets sida saknar information eller visar felaktig information kan du bidra på ett av två sätt:',
 105:'Du kan rapportera saknade eller felaktiga metadata i programmets felrapporteringssystem, så att utvecklaren kan rätta dem.',
 106:'Du kan själv rätta metadata som saknas eller är felaktiga. Se vägledningen <em style="strong">Så gör du</em> nedan.',
 107:'Börja med att hitta projektets sida. Länken finns vanligtvis på programmets sida under <link xref="#links">Länkar, som här</link>. Annars kan du söka efter den på Google.',
 108:'Programprojekt finns vanligtvis på <link href="https://gitlab.com/explore?sort=stars_desc">GitLab</link> eller <link href="https://github.com/explore">GitHub</link>. GNOME-programmen finns till exempel på <link href="https://gitlab.gnome.org/GNOME?sort=stars_desc">gitlab.gnome.org</link>.',
 110:'Skärmbilder för ett program lagras i elementet <link href="https://www.freedesktop.org/software/appstream/docs/sect-Metadata-Application.html#tag-dapp-screenshots"><code>&lt;screenshots&gt;</code></link> i programmets <code>&lt;component&gt;</code> i metainfofilen.',
 111:'Ett program bör ha mellan 5 och 10 skärmbilder. De bör helst vara PNG-filer med bildförhållandet 16:9 och vara minst 620 pixlar breda.',
 112:'Här är till exempel skärmbildsposterna för appen <app>Programvara</app>:',
 114:'Säkerhets- och behörighetsinformationen för ett program hämtas från olika källor beroende på hur programmet paketeras. För traditionellt paketerade program, till exempel i RPM- eller DEB-format, finns sådan information inte tillgänglig och det går inte att lägga till den.',
 115:'För Flatpak-program hämtas informationen från programmets <link href="https://docs.flatpak.org/en/latest/manifests.html">Flatpak-manifest</link>, som anger vilka öppningar i sandlådan programmet behöver. Varje sådan öppning brukar sänka programmets säkerhetsnivå i <app>Programvara</app> från ”säkert” till ”potentiellt osäkert” eller ”osäkert”.',
 116:'För att höja programmets säkerhetsnivå bör sandlådan begränsas så mycket som möjligt. Ta bort <link href="https://docs.flatpak.org/en/latest/sandbox-permissions.html">behörigheter i sandlådan</link> som inte behövs och använd <link href="https://docs.flatpak.org/en/latest/desktop-integration.html#portals">portaler</link> i stället när det går. Portaler sänker inte programmets visade säkerhetsnivå i <app>Programvara</app>.',
 117:'Om programmet till exempel begär läs- och skrivåtkomst till hela filsystemet (<code>--filesystem=host</code>), behöver det verkligen det? Kanske behöver det bara komma åt filer på några få platser. Då kan du använda <link href="https://docs.flatpak.org/en/latest/desktop-integration.html#portals">filportalen</link> eller ange mer begränsade <link href="https://docs.flatpak.org/en/latest/sandbox-permissions.html#filesystem-access">behörigheter för filsystemet</link>.',
 118:'Om programmet fungerar i Wayland och bara behöver stöd för X11 som reservlösning, utan särskilda X11-funktioner, kan det då använda <code>--socket=fallback-x11</code> i stället för <code>--socket=x11</code>?',
 119:'Vägledning om specifika behörigheter eller andra paketeringsformat kan läggas till senare.',
 120:'Läs mer:',
 121:'Så lägger du till information om saknad hårdvara',
 122:'Hårdvaruinformation för ett program lagras i elementen <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-relations"><code>&lt;requires&gt;</code>, <code>&lt;recommends&gt;</code> och <code>&lt;supports&gt;</code></link> i programmets <code>&lt;component&gt;</code> i metainfofilen.',
 124:'Läs <link href="https://tecnocode.co.uk/2021/07/12/add-metadata-to-your-app-to-say-what-inputs-and-display-sizes-it-supports/">det här blogginlägget</link> eller <link href="https://blogs.gnome.org/tbernard/2021/09/07/ready-for-software-41/#device-support">det här blogginlägget</link> för exempel på metadata.',
 125:'Så lägger du till information om saknad innehållsklassificering',
 126:'Information om ett programs innehållsklassificering lagras i elementet <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-content_rating"><code>&lt;content_rating&gt;</code></link> i programmets <code>&lt;component&gt;</code> i metainfofilen.',
 127:'Program bör använda standarden OARS 1.1 för att fylla i elementet. Om elementet <code>&lt;content_rating&gt;</code> saknas är programmets innehållsklassificering okänd. Om elementet finns men är tomt innehåller programmet inget som kan vara olämpligt för någon målgrupp.',
 128:'Använd <link href="https://hughsie.github.io/oars/">OARS-generatorn</link> för att skapa lämplig information om programmets innehållsklassificering.',
 129:'Så åtgärdar du felaktig licensinformation',
 130:'Licensinformationen för ett program lagras i elementet <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-project_license"><code>&lt;project_license&gt;</code></link> i programmets <code>&lt;component&gt;</code> i metainfofilen.',
 131:'Innehållet i elementet ska vara ett <link href="https://spdx.org/specifications">SPDX-uttryck</link> som anger projektets huvudsakliga licens. Vanligtvis är det licensen för koden, inte för dokumentationen eller annat kompletterande innehåll.',
 132:'Om SPDX-uttrycket anger en enda licens eller flera licenser med operatorn ”or”, och alla är <link href="https://spdx.org/licenses/">godkända av FSF eller OSI</link>, klassas programmet som ”fri programvara” och licensrutan visar det. Annars klassas det som ”proprietärt”.',
 133:'Om ett program visas som ”proprietärt” trots att du anser att det borde vara fri programvara, innehåller elementet <code>&lt;project_license&gt;</code> troligen projektets dokumentationslicens. Ta bort den.',
 134:'<link href="https://gitlab.gnome.org/GNOME/meld/-/issues/579">Till exempel</link>, ändra licensmetadata från:',
 135:'till',
 136:'<link href="https://tecnocode.co.uk/2021/07/05/dont-generally-put-cc-by-sa-in-appdata/">Lägg i allmänhet inte dokumentationslicensen i appdata</link>',
 138:'Länkar till ett program lagras som <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-url"><code>&lt;url&gt;</code></link>-element i programmets <code>&lt;component&gt;</code> i metainfofilen.',
 139:'Lägg till de länktyper som finns tillgängliga för programmet och beskrivs i <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-url">AppStream-specifikationen</link>. Om det saknas en lämplig sida för en viss länktyp behöver den inte tas med.',
 140:'Här är till exempel resurslänkarna för appen <app>Programvara</app>:',
 142:'Karusellrutans bakgrundsfärg hämtas vanligtvis från programmets ikon. Om färgen inte passar kan programutvecklaren åsidosätta den genom att ange färger i <link href="https://www.freedesktop.org/software/appstream/docs/chap-Metadata.html#tag-branding">AppStreams <code>&lt;branding/&gt;</code>-element</link> (sedan version 47.x). Då kan fler klienter använda färgerna.',
 143:'Här är några exempel på poster för varumärkesprofilen:',
 144:'Attributet <code>scheme_preference</code> ignoreras. <app>Programvara</app> väljer själv den färg som passar temat bäst.',
 145:'Av bakåtkompatibilitetsskäl går det fortfarande att lägga till följande XML i programmets <code>&lt;component&gt;</code>-element i metainfofilen:',
 146:'men elementet <code>&lt;branding/&gt;</code> har företräde.',
 147:'Värdet för <code>GnomeSoftware::key-colors</code> är en GVariant i textformat med typen <code>a(yyy)</code>. Det är en osorterad uppsättning huvudfärger för programmet. Varje färg anges i RGB-format, från <code>(0, 0, 0)</code> till <code>(255, 255, 255)</code>.',
 149:'Färgerna ska känneteckna programmet och om möjligt följa dess visuella profil.',
 150:'Ha kontrast mot kanten på programmets ikon, så att ikonen syns tydligt när färgerna används som bakgrund.',
 151:'Ha kontrast mot textfärgen i Adwaita-temat (<code>#2e3436</code>) och dess mörka variant (<code>#eeeeec</code>). Välj i allmänhet en färg med medelhög ljusstyrka.',
 152:'Du kan kontrollera kontrasten med <link href="https://flathub.org/apps/org.gnome.design.Contrast/">appen Kontrast</link>.',
 153:'Ange minst en färg. Du kan ange fler om en enda färg inte uppfyller alla kraven ovan. <app>Programvara</app> väljer den lämpligaste färgen för karusellrutan. Om du anger en färg kan dess ljusstyrka och mättnad justeras för att öka kontrasten mot förgrundsfärgen. Om du anger flera färger väljs den som har bäst kontrast mot förgrundsfärgen; dess ljusstyrka och mättnad ändras inte.',
 155:'Ändra programmets metainfofil och kör sedan <app>Programvara</app> med följande argument:',
 156:'<cmd>gnome-software --show-metainfo=<var>/sökväg/till/app.metainfo.xml</var>,icon=<var>/sökväg/till/programmets/ikon.png</var></cmd>',
 154:'Så testar du ändringar i karusellrutans bakgrundsfärg',
 157:'Programmets detaljsida visas. Om du går tillbaka till översiktssidan i <app>Programvara</app> är programmet det enda i karusellen med utvalda appar.',
}
for i,target in changes.items():
 e=entries[i-1]
 if not e.msgid: raise SystemExit(f'missing index {i}')
 e.msgstr=target
po.metadata['PO-Revision-Date']='2026-12-04 20:21+0100'
po.metadata['Last-Translator']='Daniel Nylander <gnome@danielnylander.se>'
po.save(str(reviewed))
# Full per-row audit, including unchanged rows.
with original.open('rb') as f: original_sha=hashlib.sha256(f.read()).hexdigest()
original_catalog=polib.pofile(str(original),encoding='utf-8')
original_entries=[e for e in original_catalog if not e.obsolete and e.msgid]
review=polib.pofile(str(reviewed),encoding='utf-8'); reviewed_entries=[e for e in review if not e.obsolete and e.msgid]
with (root/'review-audit-2026-12-04.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t',quoting=csv.QUOTE_MINIMAL)
 w.writerow(['row','msgctxt','msgid','original_sv','reviewed_sv','result'])
 for i,(before,after) in enumerate(zip(original_entries,reviewed_entries),1):
  w.writerow([i,before.msgctxt,before.msgid,before.msgstr,after.msgstr,'ändrad' if before.msgstr!=after.msgstr else 'granskad, oförändrad'])
print('reviewed rows',len(reviewed_entries),'changed rows',sum(a.msgstr!=b.msgstr for a,b in zip(original_entries,reviewed_entries)),'sha-original',original_sha)
print('Changed row numbers:',','.join(str(i) for i,(a,b) in enumerate(zip(original_entries,reviewed_entries),1) if a.msgstr!=b.msgstr))
