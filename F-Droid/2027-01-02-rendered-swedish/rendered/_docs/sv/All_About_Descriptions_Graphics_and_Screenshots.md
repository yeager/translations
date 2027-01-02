---
layout: page
title: 'Allt om beskrivningar, grafik och skärmbilder'
---

Appar på F-Droid kan tillhandahålla innehåll till appbutiken för att göra
sin informationssida mer intressant och informativ.

Detta stöds från version 0.103 av F-Droid och version 0.8 av *fdroidserver*.

* Ta inte bort den här raden (den visas inte)
{:toc}

## Kriterier för fliken Senaste

Sedan utgåva 1.6 av F-Droid-klienten visas bara appar som har allt följande
på fliken Senaste:

* Namn
* Ikon
* Sammanfattning
* Beskrivning
* Licens
* en post under Vad är nytt för minst en utgåva
* minst en grafikbild (skärmbild eller presentationsbild)
* minst en av ovanstående uppgifter finns översatt

Läs mer i [meddelandet]({{ site.baseurl
}}/2019/03/26/the-latest-tab-now-highlights-good-descriptions.html).

## Dataformat

### Bildformat

Bilder kan tillhandahållas i PNG- eller JPEG-format. Filändelsen måste vara
`png`, `jpg` eller `jpeg`.

Observera att farliga och onödiga metadata tas bort från bildfiler innan de
tas med i förrådet. EXIF-data i JPEG har till exempel
[säkerhetsproblem](https://threatpost.com/google-shuts-down-potentially-massive-android-bug/120393/)
och behövs inte för att visa bilder. Det innebär också att bilder kan
komprimeras om.

### HTML-beskrivningar

Den detaljerade appbeskrivningen kan använda HTML-taggar. Observera att
återgivningsmotorn inte stöder alla taggar.

* Dessa enkla layouttaggar
  [stöds](https://gitlab.com/fdroid/jekyll-fdroid/-/blob/master/lib/fdroid/Package.rb#L21):
  `b`, `big`, `blockquote`, `br`, `cite`, `em`, `i`, `li`, `ol`, `small`,
  `strike`, `strong`, `sub`, `sup`, `tt`, `u`, `ul`.
* `a` med `href` är tillåtet för närvarande, men kan tas bort utan
  förvarning.
* Vissa taggar är uttryckligen förbjudna, nämligen `applet`, `base`, `body`, `button`, `embed`, `form`, `head`, `html`,
   `iframe`, `img`, `input`, `link`, `object`, `picture`, `script`, `source`, `style`, `svg` och `video`.
* En radbrytning omvandlas automatiskt till en `br`-tagg.
* Du får inte använda JavaScript.

## Sätt att tillhandahålla metadata

Metadata kan läggas till på följande tre sätt.

### I appens källkodsförråd

För det officiella F-Droid-förrådet rekommenderas det **starkt** att
metadata läggs till i appens källkodsförråd av följande skäl:

* Appens metadata står under förrådsägarnas direkta kontroll
* Metadata från förrådet kopieras automatiskt till F-Droid-förrådet (inga
  sammanslagningsbegäranden behövs alltså)
* Det är det enda sättet att tillhandahålla bilder, till exempel appikonen
  eller skärmbilder

F-Droid stöder två olika filstrukturer. De är avsedda att vara kompatibla
med befintliga verktyg för fri programvara som låter dig publicera appar på
Google Play. Du behöver inte installera något av verktygen, eftersom
filstrukturen enkelt kan skapas manuellt.

Observera att texterna i appens metadatafil åsidosätter alla andra
beskrivande texter som tillhandahålls via strukturerna nedan. Det gäller
[_Namn_](../Build_Metadata_Reference/#Name),
[_Sammanfattning_](../Build_Metadata_Reference/#Summary) och
[_Beskrivning_](../Build_Metadata_Reference/#Description). När metadatafält
som tidigare fanns i metadatafilen har flyttats till appens källkodsförråd
bör du skapa en
[sammanslagningsbegäran](https://gitlab.com/fdroid/fdroiddata/merge_requests)
eller ett [ärende](https://gitlab.com/fdroid/fdroiddata/issues) för att ta
bort _Sammanfattning_ och _Beskrivning_ från appens metadatafil.
 
Mer information finns i [företrädesreglerna](#precedence) i slutet av filen.

F-Droid använder endast metadatafiler från den senaste utgåvan. Det innebär
att *fdroidserver* checkar ut den senaste version som programmet känner till
och söker efter metadatafiler i förrådet så som det såg ut i den versionen.

Alla metadatafiler är helt valfria, förutom den korta sammanfattningen och
den längre fullständiga beskrivningen. Appar som inte uppfyller vissa
[kriterier](#latest-tab-criteria) visas dock inte på fliken Senaste.

#### Fastlane-struktur

Den första av de två strukturerna är avsedd att vara kompatibel med
verktyget [fastlane
supply](https://github.com/fastlane/fastlane/blob/2.28.7/supply/README.md#images-and-screenshots).

Den grundläggande filstrukturen ser ut så här. Lägg märke till kommentarerna
till höger. När du har skapat strukturen måste den placeras på rätt ställe
enligt anvisningarna nedan.


```
├── en-US                       (en-US är F-Droids reservspråk)
│   ├── short_description.txt   (kort beskrivning, högst 80 tecken, obligatorisk)
│   ├── full_description.txt    (fullständig appbeskrivning, högst 4 000 tecken, obligatorisk)
│   ├── title.txt               (appnamn, högst 50 tecken)
│   ├── video.txt               (URL till en video som presenterar appen)
│   ├── images
│   │   ├── icon.png            (appikon)
│   │   ├── featureGraphic.png  (reklambanner som visas överst i appbeskrivningen i F-Droid-klienten, liggande format)
│   │   ├── tvBanner.png        ("ikon" för TV-enheter, används för närvarande inte)
│   │   ├── phoneScreenshots
│   │   │   ├── 1.png
│   │   │   ├── 2.png
│   │   │   ...
│   │   ├── sevenInchScreenshots/
│   │   ├── tenInchScreenshots/ (du kan lägga till olika skärmbilder för olika skärmstorlekar)
│   │   ├── tvScreenshots/
│   │   └── wearScreenshots/
│   └── changelogs
│       ├── 100000.txt          (måste motsvara versionCode exakt, utan utfyllnad)
│       ├── 100100.txt          (om versionskoden angavs till 100100)
│       └── 100101.txt          (högst 500 tecken)
└── ru                          (andra språkkoder)
    ...                         (klienten föredrar alltid lokaliserade metadata)
    └── changelogs
        └── 100100.txt
```

Strukturen bör placeras på någon av följande platser räknat från **förrådets
rot**:

* `metadata/<locale>/`
* `fastlane/metadata/android/<locale>/`

Om en Gradle-byggvariant anges i byggmetadata stöds även följande plats:

* `src/<buildFlavor>/fastlane/metadata/android/<locale>/`

Om underkatalogen anges i byggmetadata stöds även följande plats:

* `<subdir>/fastlane/metadata/android/<locale>/`

(Vissa användningsfall för **byggvarianter** och flera appar i samma förråd
stöds för närvarande inte fullt ut. Följ [detta
ärende](https://gitlab.com/fdroid/fdroidserver/issues/829) för att se hur
arbetet med stödet fortskrider.)

Observera att strukturen **inte fungerar** på andra platser, till exempel i
Gradle-modulens rot.

#### Triple-T-struktur

Den andra strukturen är kompatibel med verktyget [Triple-T Gradle Play
Publisher](https://github.com/Triple-T/gradle-play-publisher/blob/2.8.0/README.md#publishing-listings).

Placera följande struktur i `<module>/src/main/play/` eller, för stöd för **byggvarianter**, i `<module>/src/<buildFlavor>/play/`, där `<module>` är appens Gradle-modul (ofta bara mappen `app`):


```
├── contact-email.txt                   (Utvecklarens e-post / AuthorEmail)
├── contact-website.txt                 (Utvecklarens webbplats / AuthorWebSite)
├── release-notes
│   └── en-US
│       └── default.txt                 (senaste ändringsloggen)
└── listings
    ├── en-US                           (en-US är standardspråket i F-Droid)
    │   ├── title.txt                   (appnamn, högst 50 tecken)
    │   ├── short-description.txt       (kort beskrivning, högst 80 tecken, obligatorisk)
    │   ├── full-description.txt        (fullständig appbeskrivning, högst 4 000 tecken, obligatorisk)
    │   ├── video-url.txt               (URL till en video som presenterar appen)
    │   ├── whatsnew                    (alternativ plats för ändringsloggen, en enda fil utan .txt)
    │   └── graphics
    │       ├── icon                    (appikon)
    │       │   └── *.(png|jpg)         1 bild, vanligen 512x512
    │       ├── feature-graphic         (reklambanner som visas överst i appbeskrivningen i F-Droids klient)
    │       │   └── *.(png|jpg)         1 bild, vanligen 1024x500
    │       ├── phone-screenshots
    │       │   └── *.(png|jpg)
    │       ├── tablet-screenshots
    │       │   └── *.(png|jpg)
    │       ├── large-tablet-screenshots
    │       │   └── *.(png|jpg)
    │       ├── tv-banner               ("ikon" för TV-enheter, används för närvarande inte)
    │       │   └── *.(png|jpg)
    │       ├── tv-screenshots
    │       │   └── *.(png|jpg)
    │       └── wear-screenshots
    │           └── *.(png|jpg)
    ├── de                              (andra språk)
        ├── ...
```

### I appens byggmetadata i en *fdroiddata*-samling

**Obs**: Detta alternativ är endast avsett för dem som driver
 egna förråd. Om du är utvecklare och vill få in en app i F-Droids huvudförråd ska du **inte välja detta alternativ**. Skärmbilder
får i synnerhet inte läggas till i *fdroiddata*-förrådet.

Metadatafiler kan också läggas till i valfritt *fdroiddata*-förråd med
byggmetadata. Filstrukturen är också utformad efter fastlane och ser ut som
ovan, med följande tillägg.

* Placera strukturen på följande plats: `<fdroiddata>/metadata/<packageId>/`
   * För `en-US` skulle `title.txt` till exempel finnas på följande plats:
   `<fdroiddata>/metadata/<packageId>/en-US/title.txt`
* I stället för `short_description.txt` ska sammanfattningsfilen heta `summary.txt`.
* I stället för `full_description.txt` ska beskrivningsfilen heta `description.txt`.
* Om du inte följer de två föregående punkterna misslyckas lintkontrollen.

### I F-Droid-förrådet

**Obs**: Detta alternativ är endast tillgängligt för dem som driver egna förråd.

Filer från appens källkodsförråd och *fdroiddata*-underkataloger hamnar till
slut i F-Droid-förrådet. All text tas med i indexfilen (även kallad
*index-v1.json*). Alla grafikfiler kan inkluderas direkt i förrådet.

Om grafikfiler också finns i appens källkod eller i *fdroiddata* skrivs
filerna som ligger direkt i förrådet över.

Du får inte placera textfiler direkt i förrådet.

Som referens kan bildfiler placeras på följande platser i förrådet:

```
- fdroid
  └── repo
      └── <package-id>
          └── <locale>
              ├── featureGraphic.png
              ├── icon.png
              ├── tvBanner.png
              ├── phoneScreenshots
              │   └── *.png
              ├── sevenInchScreenshots
              │   └── *.png
              ├── tenInchScreenshots
              │   └── *.png
              ├── tvScreenshots
              │   └── *.png
              └── wearScreenshots
                  └── *.png
```

## Företrädesordning

Följande allmänna regler för företrädesordning gäller när flera av
alternativen ovan tillhandahåller metadata:

* Metadatafilen (dvs. `<fdroiddata>/metadata/<packageId>.yml`) skriver över
  *fdroiddata*-filer, även lokaliserade sådana.
* Filerna i *fdroiddata* skriver över metadata från appens källkod.
* För uppgifter som också finns i APK-filen, till exempel appens namn, skriver
   båda de föregående alternativen över uppgifterna från APK-filen.

Följande mer specifika regel gäller dock också:

* Grafikfiler från appens källkodsförråd eller *fdroiddata* skriver över
  filer i förrådet.
