---
layout: page
title: 'Referens för byggmetadata'
---

Informationen som `fdroid update` använder för att sammanställa det
offentliga indexet kommer från flera källor:

* APK-filer, mediefiler med mera i underkatalogen _repo_
* ”Metadatafiler” för varje paket i underkatalogen _metadata_
* [Lokaliserbara texter och
  bilder](../All_About_Descriptions_Graphics_and_Screenshots#in-the-apps-build-metadata-in-an-fdroiddata-collection)
  i underkatalogen _metadata_
* Lokaliserbara texter och bilder som [ingår i appens
  källkod](../All_About_Descriptions_Graphics_and_Screenshots#in-the-apps-source-repository)

Dessa metadatafiler är enkla textfiler som är lätta att redigera. De namnges
alltid efter ”paketnamnet” med filändelsen tillagd. Det finns många
tillgängliga fält för att beskriva paket och appar. Fält som _AuthorName_
och andra som gäller alla utgåvor av ett paket eller en app skrivs i
CamelCase med stor begynnelsebokstav. Alla andra fält använder camelCase med
liten begynnelsebokstav, däribland fält för enskilda byggen och lokaliserade
fält.

Observera att metadatafilerna är utformade för att människor enkelt ska
kunna läsa och skriva dem, men att olika skript också bearbetar och skriver
dem. De kan vid behov rensas upp automatiskt, exempelvis genom att
kommentarer tas bort. Strukturen bevaras korrekt, men fältens ordning
standardiseras. Du kan faktiskt standardisera alla paket i ett förråd med
ett enda kommando utan att ändra det funktionella innehållet genom att köra:

```bash
fdroid rewritemeta
```

Eller kör det bara för en viss app:

```bash
fdroid rewritemeta org.adaway
```

## Märkning och dataformat

F-Droids metadatafiler skrivs i YAML och har filändelsen `.yml`. Den översta
datastrukturen är en ”map” eller ”dictionary” som består av
nyckel/värde-par. Alla nycklar är strängar. För värden används några interna
datatyper:

* `TYPE_BOOL` – Antingen `true` eller `false`.
* `TYPE_BUILD` – En lista med byggposter som består av nyckel/värde-par.
* `TYPE_INT` – Ett heltal i decimalformat.
* `TYPE_LIST` – En lista med strängar.
* `TYPE_MULTILINE` – Ett textblock med flera rader.
* `TYPE_SCRIPT` – En sträng eller lista med strängar som ska köras som ett
  _bash_-skript.
* `TYPE_STRING` – En sträng.
* `TYPE_STRINGMAP` – En mappning av mappningar där de inre nycklarna är
  språktaggar enligt BCP 47 och värdena är läsbara texter.

Det vedertagna formatet är [YAML 1.2](https://yaml.org/spec/1.2.2/). När
metadatafiler läses är processen mer tillåtande och gör vissa automatiska
typkonverteringar när en tillförlitlig omvandling är möjlig. `fdroid
rewritemeta` skriver YAML 1.2, så om värden har konverterats bevaras de inte
i sin ursprungliga form.

## Fält

Följande avsnitt beskriver fälten som känns igen i filen.

* [_Categories_](#Categories)
* [_AuthorName_](#AuthorName)
* [_AuthorEmail_](#AuthorEmail)
* [_AuthorWebSite_](#AuthorWebSite)
* [_License_](#License)
* [_AutoName_](#AutoName)
* [_Name_](#Name)
* [_WebSite_](#WebSite)
* [_SourceCode_](#SourceCode)
* [_IssueTracker_](#IssueTracker)
* [_Translation_](#Translation)
* [_Changelog_](#Changelog)
* [_Donate_](#Donate)
* [_Liberapay_](#Liberapay)
* [_OpenCollective_](#OpenCollective)
* [_Bitcoin_](#Bitcoin)
* [_Litecoin_](#Litecoin)
* [_Summary_](#Summary)
* [_Description_](#Description)
* [_MaintainerNotes_](#MaintainerNotes)
* [_RepoType_](#RepoType)
* [_Repo_](#Repo)
* [_Binaries_](#Binaries)
* [_Builds_](#Builds)
* [_Builds.versionName_](#build_versionName)
* [_Builds.versionCode_](#build_versionCode)
* [_Builds.commit_](#build_commit)
* [_Builds.disable_](#build_disable)
* [_Builds.subdir_](#build_subdir)
* [_Builds.submodules_](#build_submodules)
* [_Builds.sudo_](#build_sudo)
* [_Builds.timeout_](#build_timeout)
* [_Builds.init_](#build_init)
* [_Builds.oldsdkloc_](#build_oldsdkloc)
* [_Builds.target_](#build_target)
* [_Builds.androidupdate_](#build_androidupdate)
* [_Builds.encoding_](#build_encoding)
* [_Builds.forceversion_](#build_forceversion)
* [_Builds.forcevercode_](#build_forcevercode)
* [_Builds.binary_](#build_binary)
* [_Builds.rm_](#build_rm)
* [_Builds.extlibs_](#build_extlibs)
* [_Builds.srclibs_](#build_srclibs)
* [_Builds.patch_](#build_patch)
* [_Builds.prebuild_](#build_prebuild)
* [_Builds.scanignore_](#build_scanignore)
* [_Builds.scandelete_](#build_scandelete)
* [_Builds.build_](#build_build)
* [_Builds.buildjni_](#build_buildjni)
* [_Builds.ndk_](#build_ndk)
* [_Builds.gradle_](#build_gradle)
* [_Builds.maven_](#build_maven)
* [_Builds.preassemble_](#build_preassemble)
* [_Builds.gradleprops_](#build_gradleprops)
* [_Builds.antcommands_](#build_antcommands)
* [_Builds.output_](#build_output)
* [_Builds.postbuild_](#build_postbuild)
* [_Builds.novcheck_](#build_novcheck)
* [_Builds.antifeatures_](#build_antifeatures)
* [_AllowedAPKSigningKeys_](#AllowedAPKSigningKeys)
* [_AntiFeatures_](#AntiFeatures)
* [_Disabled_](#Disabled)
* [_RequiresRoot_](#RequiresRoot)
* [_ArchivePolicy_](#ArchivePolicy)
* [_AutoUpdateMode_](#AutoUpdateMode)
* [_UpdateCheckMode_](#UpdateCheckMode)
* [_UpdateCheckIgnore_](#UpdateCheckIgnore)
* [_VercodeOperation_](#VercodeOperation)
* [_UpdateCheckName_](#UpdateCheckName)
* [_UpdateCheckData_](#UpdateCheckData)
* [_CurrentVersion_](#CurrentVersion)
* [_CurrentVersionCode_](#CurrentVersionCode)
* [_NoSourceSince_](#NoSourceSince)

### _Categories_<a name="Categories"></a>

Ange valfritt antal kategorier som appen ska placeras i. Det finns ingen
fast lista över kategorier. Både klienten och webbplatsen visar automatiskt
de kategorier som förekommer i apparna. Om dina metadata är avsedda för
F-Droids huvudförråd bör du dock använda en av de befintliga kategorierna
som [definieras i
_fdroiddata_](https://gitlab.com/fdroid/fdroiddata/-/blob/master/config/categories.yml)
eller diskutera förslaget att lägga till en ny. _Categories_ måste vara en
lista med poster, även om den bara innehåller en.

### _AuthorName_<a name="AuthorName"></a>

Författarens namn, antingen i fullständig eller förkortad form eller som
pseudonym. Om det anges bör det motsvara namnet eller namnen som
ursprungsprojektet publicerar, till exempel i sin upphovsrättsfil eller
författarfil. Detta kan utelämnas eller lämnas tomt. Samma AuthorName bör
användas för appar från samma författare så att andra appar från författaren
går att hitta.

### _AuthorEmail_<a name="AuthorEmail"></a>

Författarens eller författarnas e-postadress. Den kan utelämnas eller lämnas
tom.

__Varning__: Detta åsidosätter alla _AuthorEmail_-poster som [anges i appens
källkod](../All_About_Descriptions_Graphics_and_Screenshots).

### _AuthorWebSite_<a name="AuthorWebSite"></a>

Webbadressen till författarens eller författarnas webbplats. Den kan
utelämnas eller lämnas tom.

__Varning__: Detta åsidosätter alla _AuthorWebSite_-poster som [anges i
appens källkod](../All_About_Descriptions_Graphics_and_Screenshots).

### _License_<a name="License"></a>

Appens övergripande licens för den binärfil som användaren kan
installera. Värdena bör motsvara korta identifierare i
[SPDX](https://spdx.org/licenses/)-licenslistan. Här får bara en licens
anges. Om flera licenser gäller för källkoden bör fältet innehålla den minst
begränsande licens som hela appen kan användas under. När flera licenser
kombineras är det vanligtvis den mest begränsande som avgör.

Det här fältet kan inte återge komplexiteten hos licenser som gäller för
delar av appen eller hos appar som i sin helhet har släppts under flera
licenser.

### _AutoName_<a name="AutoName"></a>

Appens namn, så som det bäst kan hämtas från källkoden. På så sätt kan
`fdroid checkupdates` använda ett bekant namn i incheckningsmeddelandena som
skapas när en ny uppdatering av appen hittas. Posten _AutoName_ skapas
automatiskt när `fdroid checkupdates` körs och används bara för de
incheckningsmeddelanden som `fdroid checkupdates` genererar.

### _Name_<a name="Name"></a>

Appens titel, med en valfri beskrivande fras. Fältet åsidosätter alla andra
källor till appens namn, även namn som hämtats från APK-filen och från
[lokaliserade metadata](../All_About_Descriptions_Graphics_and_Screenshots).

__Obs__: Använd inte detta. Använd i stället de lokaliserade metadata som
finns i appens källkod.

__Gräns på 50 tecken__

__Varning__: Detta åsidosätter alla _Name_/_title_-poster som [anges i
appens källkod](../All_About_Descriptions_Graphics_and_Screenshots).

### _WebSite_<a name="WebSite"></a>

Webbadressen till appens webbplats. Om det inte finns någon relevant
webbplats kan fältet utelämnas eller lämnas tomt. Använd inte källkodens
adress som webbplats.

### _SourceCode_<a name="SourceCode"></a>

Adressen där appens källkod kan läsas eller hämtas. Adressen bör vara lätt
för människor att använda. Adressen till källkoden i maskinläsbart format
anges i fältet _Repo_.

### _IssueTracker_<a name="IssueTracker"></a>

Adressen till appens ärendehanterare. Valfritt, eftersom inte alla appar har
en sådan.

### _Translation_<a name="Translation"></a>

Adressen till appens översättningsportal eller åtminstone en
guide. Valfritt, eftersom inte alla appar har en sådan.

### _Changelog_<a name="Changelog"></a>

Adressen till appens ändringslogg. Valfritt, eftersom inte alla appar har en
sådan.

### _Donate_<a name="Donate"></a>

Valfri lista eller array med adresser för att donera till
projektet. Publicera projektets donationsadresser här.

Tillåtna URL-scheman är `https://`, `taler://`, `bitcoin:` och
`litecoin:`. Dessutom visar vi i den officiella appen och på webbplatsen
donationslänkar till dessa plattformar på ett användarvänligt sätt,
`opencollective.com` och `liberapay.com`. Listans ordning bevaras.

Tänk på att utvecklarna kanske inte känner till donationslänkar som
publiceras här. Om de byter tjänst eller konto, eller om länkformatet
ändras, kan det gå fel. Det är alltid bäst att använda en länk som
utvecklaren uttryckligen har offentliggjort i stället för en automatiskt
genererad ”knappkod”, exempelvis från PayPal, Stripe, Ko-Fi eller Patreon.

### _Liberapay_<a name="Liberapay"></a><a name="LiberapayID"></a>

Projektets användar- eller gruppnamn på Liberapay (<https://liberapay.com>),
om ett sådant finns. Det ska vara ett alfanumeriskt namn, så att exempelvis
<https://liberapay.com/xxxxx> leder till din kontosida. Detta hette tidigare
_LiberapayID_ och var ett numeriskt ID.

### _OpenCollective_<a name="OpenCollective"></a>

Projektets användar- eller gruppnamn på Open Collective
(<https://opencollective.com>), om ett sådant finns. Det ska vara ett
alfanumeriskt namn, så att exempelvis <https://opencollective.com/xxxxx>
leder till din kontosida.

### _Bitcoin_<a name="Bitcoin"></a>

En bitcoin-adress för donationer till projektet.

### _Litecoin_<a name="Litecoin"></a>

En Litecoin-adress för donationer till projektet.

### _Summary_<a name="Summary"></a>

En kort beskrivning av vad appen gör. _Summary_ används i applistan och
rutnätsvyerna i F-Droid-klienten samt som underrubrik i vissa andra vyer.

__Obs__: Använd inte detta. Använd i stället de lokaliserade metadata som
finns i appens källkod.

__Gräns på 80 tecken__

__Varning__: Detta åsidosätter alla _Summary_-poster, även kallade ”kort
beskrivning”, som [anges i appens
källkod](../All_About_Descriptions_Graphics_and_Screenshots).

### _Description_<a name="Description"></a>

En fullständig beskrivning av appen som gäller den senaste versionen. Den
kan omfatta flera rader, som bör hållas till högst 80 tecken vardera, och
avslutas med en rad som bara innehåller tecknet `.`.

Beskrivningens formatering följer etablerade konventioner som fungerar i
många appbutiker:

* Grundläggande HTML-formatering kan användas.
* Radbrytningar bevaras.
* Länkar till andra paket på f-droid.org blir klickbara på
  webbplatsen. Andra länkar visas som vanlig text.

Det kan vara till hjälp att ange information om uppdatering från en tidigare
version, om appen innehåller förbyggda filer från ursprungsutvecklarna eller
om ofria delar har tagits bort. Det kan också vara bra att ange om appen
utvecklas snabbt eller om den senaste versionen ligger efter den aktuella,
om appen stöder flera arkitekturer eller om en högsta SDK-version har
angetts. Sådana uppgifter lagras inte i indexet.

__Obs__: Använd inte detta. Använd i stället de lokaliserade metadata som
finns i appens källkod.

__Gräns på 4 000 tecken__

__Varning__: Detta åsidosätter alla _Description_-poster, även kallade
”fullständig beskrivning”, som [anges i appens
källkod](../All_About_Descriptions_Graphics_and_Screenshots).

### _MaintainerNotes_<a name="MaintainerNotes"></a>

Det här är ett flerradigt fält som använder samma regler och syntax som
beskrivningen. Det används för att spara anteckningar som hjälper F-Droids
underhållare att underhålla och uppdatera appen i förrådet.

### _RepoType_<a name="RepoType"></a>

Typ av förråd för automatisk byggning från källkod. Om typen inte anges är
automatisk byggning avstängd för appen. Möjliga värden är:

* `git`
* `srclib`

### _Repo_<a name="Repo"></a>

Förrådets plats.

Om [_RepoType_](#RepoType) är `git` måste adressen vara offentlig, använda
`https://` och inte kräva någon autentisering.

Om [_RepoType_](#RepoType) är `srclib` måste du ange namnet på motsvarande
`srclib`-fil med ändelsen `.yml`. Om till exempel `srclibs/FooBar.yml` finns
och du vill använda det biblioteket ska du ange `FooBar` som värde för
_Repo_.

### _Binaries_<a name="Binaries"></a>

Platsen för de binärfiler som används vid verifieringen.

Om platsen anges verifierar F-Droid den APK-fil som bygget ger mot den
angivna filen. Du kan använda `%v` och `%c` för att ange versionsnamnet
respektive versionskoden för det aktuella bygget. För att verifiera själva
F-Droid-klienten kan du använda `Binaries:
https://f-droid.org/repo/org.fdroid.fdroid_%c.apk`

F-Droid använder binärfiler från ursprungsprojektet om verifieringen
lyckades.

Den här adressen måste vara specifik för versionen och kunna beräknas från
versionName och versionCode.

### _Builds_<a name="Builds"></a>

Valfritt antal underposter kan anges, där varje post anger en version som
automatiskt ska byggas från källkod. Till exempel:

```yaml
Builds:
  - versionName: '1.2'
    versionCode: 12
    commit: v1.2

  - versionName: '1.3'
    versionCode: 13
    commit: v1.3-fdroid
```

`versionName: xxx`<a name="build_versionName"></a>

`versionCode: yyy`<a name="build_versionCode"></a>

:   Anger att version xxx, som har versionskod yyy, ska byggas.

`commit: xxx`<a name="build_commit"></a>

:   Parametern `commit` anger vilken tagg, incheckning eller vilket
    revisionsnummer i källkodsförrådet som bygget ska utgå från.

    __Obs__: Använd inte ett gren- eller taggnamn. Använd hela incheckningens hashvärde.

    Utöver de tre obligatoriska parametrarna ovan kan du lägga till
    fler parametrar i formatet `name: value` för att konfigurera bygget ytterligare.
    Här följer de ungefär i den ordning de tillämpas:

`disable: <message>`<a name="build_disable"></a>

:   Stänger av det här bygget och anger
en orsak. För bakåtkompatibilitet kan du också göra
detta genom att inleda inchecknings-ID:t med ”!” (för äldre versioner)

    Syftet är att kunna markera utgåvor som inte går att
    bygga, till exempel när källkoden inte har publicerats, så
    att skripten inte upprepade gånger skapar meddelanden om dem. Informationen
    sparas också för senare granskning. Om en APK redan
    har byggts gör avstängningen att den tas bort när `fdroid update`
    körs. Så gör man om en version behöver ersättas.

`subdir: <path>`<a name="build_subdir"></a>

:   Anger att bygget ska ske från en
underkatalog i den utcheckade källkoden. Det är
där byggskripten körs. För Gradle-appar bör det
vara sökvägen där katalogen `build` skapas. För
Flutter-appar bör det vara katalogen med
`pubspec.yaml`. Som standard används källkodsförrådets rot.

`submodules: true`<a name="build_submodules"></a>

:   Använd detta om projektet har undermoduler, vilket
bara gäller Git. Då körs `git submodule update --init --recursive` efter
att källkoden har klonats. Undermodulerna återställs och rensas,
precis som själva appförrådet, före varje bygge.

`sudo: xxxx`<a name="build_sudo"></a>

:   Anger ett skript som ska köras med `sudo bash -x -c "xxxx"` i
byggserverns virtuella gästmaskin. Skriptet körs med fullständiga root-behörigheter, men
tillståndet återställs efter varje bygge. De flesta appar byggs
i standardmiljön för Debian/stable. Detta är användbart för att
konfigurera byggservern för komplicerade byggen som kräver mycket specifika
saker som är olämpliga att installera för alla byggen
eller som skulle komma i konflikt med andra byggen.
Lägg inte till kommandon som inte behöver root-behörighet här.

`timeout: <seconds>`<a name="build_timeout"></a>

:   Tidsgräns för bygget i sekunder. När tiden har
gått avslutas byggserverns virtuella maskin med tvång. Standardvärdet
är 7200 (2 timmar). Värdet 0 betyder ingen gräns.

    Begränsningen gäller bara i serverläge, det vill säga
    när `fdroid build` körs med alternativet `--server`.

`init: xxxx`<a name="build_init"></a>

:   Som [`prebuild`](#build_prebuild), men körs på
källkoden INNAN någon annan bearbetning sker.

    Du kan använda `$$SDK$$` och `$$NDK$$` för att
    ersätta dem med sökvägarna till Android SDK respektive
    NDK. Följande variabler är också tillgängliga för varje
    bygge: `$$VERSION$$`, `$$VERCODE$$` och `$$COMMIT$$`.

    Detta körs i [`subdir:`](#build_subdir) om det har angetts.

`oldsdkloc: true`<a name="build_oldsdkloc"></a>

:   Sökvägen till SDK:t i förrådet har ett gammalt format, eller så
förväntar sig _build.xml_ ett sådant format. Det ”nya” formatet är `sdk.dir`
medan det MYCKET GAMLA formatet är `sdk-location`. Om
du vid byggning får ett meddelande i stil med ”com.android.ant.SetupTask
cannot be found” kan du prova att aktivera detta.

    __Obs__: Används bara av vissa gamla appar.

`target: <target>`<a name="build_target"></a>

:   Anger ett visst SDK-mål för kompileringen och
åsidosätter värdet som ursprungsprojektet har angett i
koden. Effekten beror på byggsystemet. Flaggan påverkar
för närvarande bara Ant-, Maven- och Gradle-projekt.
Observera att den inte ändrar mål-SDK i AndroidManifest.xml,
som avgör vilka funktioner bygget kan innehålla.

    För ett Ant-projekt ändrar det `project.properties` för appen och
    eventuellt underprojekten. Det leder sannolikt till att hela
    `build.xml` skrivs om. Det är bra om det är
    en ”standardfil” för Android eller om den inte
    redan finns, men olämpligt om den är kraftigt anpassad.

    __Obs__: Används bara av vissa gamla appar.

`androidupdate: auto|<path1>[,<path2>,...]`<a name="build_androidupdate"></a>

:   Som standard används ”android update” vid Ant-byggen för att
skapa eller uppdatera projektet och alla projekt som det
hänvisar till. Om du anger `androidupdate: no` hoppas detta över.
Det är bara användbart för byggen som använder Ant.

    Standardvärdet är `auto`, som rekursivt använder sökvägarna i
    _project.properties_ för att hitta alla underprojekt som ska uppdateras.

    Alternativt kan värdet vara en kommaseparerad lista över kataloger,
    relativa till appens katalog, där ”android update” ska köras.

    __Obs__: Används bara av vissa gamla appar.

`encoding: xxxx`<a name="build_encoding"></a>

:   Lägger till egenskapen `java.encoding` i _local.properties_ med det
angivna värdet. Vanligen är värdet ”utf-8”. Det läses
av SDK:ns Ant-regler och tvingar Java-kompilatorn att tolka
källfilerna med denna teckenkodning. Om du får varningar
om teckenkodning vid kompileringen behöver du förmodligen detta.

    __Obs__: Används bara av vissa gamla appar.

`forceversion: true`<a name="build_forceversion"></a>

:   Om detta anges ersätts paketversionen i
_AndroidManifest.xml_ med versionsnamnet för bygget enligt metadata.

    Detta är användbart om ursprungsprojektet inte uppdaterade
    värdet för en viss tagg, om du vill
    bygga en godtycklig revision, visa att versionen
    skiljer sig väsentligt från ursprungsprojektets eller tydliggöra vilken
    arkitektur eller plattform APK-filen är avsedd för.

`forcevercode: true`<a name="build_forcevercode"></a>

:   Om detta anges ersätts paketets versionskod i _AndroidManifest.xml_
med versionskoden för bygget. Se även forceversion.

`binary: URL`<a name="build_binary"></a>

:   Platsen för en binärfil som används vid verifiering av detta bygge.

    Om detta anges verifierar F-Droid APK-filen från bygget mot den angivna filen. Du kan använda
    `%v` och `%c` för att ange versionsnamnet
    och versionskoden för det aktuella bygget. För att
    verifiera själva F-Droid-klienten kan du använda:
    `binary: https://f-droid.org/repo/org.fdroid.fdroid_%c.apk`

    F-Droid använder binärfilen från ursprungsprojektet om verifieringen lyckades.

`rm: <path1>[,<path2>,...]`<a name="build_rm"></a>

:   Anger relativa sökvägar till filer eller kataloger som
ska tas bort innan bygget startar. Sökvägarna är
relativa till byggkatalogens bas, det vill säga roten
av katalogstrukturen som checkats ut från källkodsförrådet. Det
behöver inte vara katalogen som innehåller _AndroidManifest.xml_.

    Flera filer eller kataloger kan anges genom att
    skilja dem åt med ”,”. Kataloger tas bort rekursivt.

`extlibs: <lib1>[,<lib2>,...]`<a name="build_extlibs"></a>

:   Kommaseparerad lista över externa bibliotek
(jar-filer) från biblioteket `build/extlib` som placeras
i projektets katalog `libs`.

    __Obs__: Används bara av vissa gamla appar.

`srclibs: [n:]a@r,[n:]b@r1,...`<a name="build_srclibs"></a>

:   Kommaseparerad lista över källkodsbibliotek eller Android-projekt. Varje post
har formen name@rev där name är det fördefinierade
källkodsbibliotekets namn och rev är den revision eller
tagg som ska användas i respektive versionshantering.

    För Ant-projekt kan du valfritt lägga till ett tal följt av kolon i början
    av en srclib-post för att automatiskt placera
    biblioteket i _project.properties_ under det angivna numret.
    Om du till exempel anger `1:somelib@1.0` gör F-Droid
    automatiskt motsvarande den äldre metoden
    `prebuild: echo "android.library.reference.1=$$somelib$$" >> project.properties`.

    Varje srclib har en metadatafil under `srclibs/` i
    förrådskatalogen, och källkoden lagras i `build/srclib/`. [_RepoType_](#RepoType)
    och [_Repo_](#Repo) anges på samma sätt som för
    appar. _Subdir:_ kan vara en kommaseparerad lista när
    ursprungsprojektet byter namn på kataloger. _Update Project:_ uppdaterar
    projekten i arbetskatalogen och en nivå ned. _Prepare:_ kan
    användas för alla slags förberedelser, särskilt om du
    behöver uppdatera projektet med ett visst mål. Du kan
    sedan använda `$$name$$` i kommandona för [`init`](#build_init)/[`prebuild`](#build_prebuild)/[`build`](#build_build) för
    att ersätta det med den absoluta sökvägen till bibliotekskatalogen.

    För närvarande används srclibs när ursprungsprojektet använder jar-filer eller hämtar
    beroenden från förråd som inte är betrodda. Eftersom srclibs inte
    kan uppdateras automatiskt är en Git-undermodul ett bättre val.

`patch: x`<a name="build_patch"></a>

:   Tillämpar korrigeringsfiler. ”x” anger en eller flera kommaseparerade
filer i en katalog under metadata med samma namn
som metadatafilen men utan filändelsen. Var och en
av korrigeringarna tillämpas i tur och ordning på koden.

`prebuild: xxxx`<a name="build_prebuild"></a>

:   Anger ett skalkommando eller en lista med kommandon som
ska köras före bygget. Omvänt snedstreck kan användas som
escape-tecken för att infoga bokstavliga kommatecken eller som sista
tecken på en rad för att sammanfoga den med
nästa. Det har ingen särskild betydelse i andra sammanhang.
Bokstavliga omvända snedstreck ska alltså inte skyddas med escape-tecken.

    Kommandot körs med bash.

    Observera att inget ska byggas under detta förberedande
    steg. Exempelvis sker kodskanningen och skapandet av källkodsarkivet
    efter detta. Använd i stället ”build” för anpassade
    åtgärder som faktiskt bygger något eller skapar binärfiler.

    Du kan använda `$$name$$` för att ersätta det med sökvägen
    till ett refererat srclib. Se katalogen `srclib` för detaljer.

    Du kan använda `$$SDK$$` och `$$NDK$$` för att
    ersätta dem med sökvägarna till Android SDK respektive
    NDK, till exempel när du uttryckligen behöver köra
    `android update project`. Följande variabler är också tillgängliga för
    varje bygge: `$$VERSION$$`, `$$VERCODE$$` och `$$COMMIT$$`.

    Detta körs i [`subdir:`](#build_subdir) om det har angetts.

`scanignore: <path1>[,<path2>,...]`<a name="build_scanignore"></a>

:   Gör att en eller flera filer eller sökvägar undantas
från skanningen. Detta bör bara användas när det finns
mycket goda skäl och bör förmodligen åtföljas av
en kommentar i sammanslagningsbegäran som förklarar varför det behövs.

    När källkodsträdet skannas efter problem ignoreras matchande filer vars relativa
    sökvägar börjar med någon av de sökvägar som anges här.

`scandelete: <path1>[,<path2>,...]`<a name="build_scandelete"></a>

:   När skanningen körs tas alla filer som
utlöser fel, till exempel binärfiler, bort. Det
fungerar precis som [`scanignore`](#build_scanignore), men tar bort
filerna i stället för att ignorera dem.

    Användbart när ett källkodsförråd innehåller binärfiler eller andra oönskade filer
    som inte behövs för bygget. Det är enklare att använda
    `scandelete` än att ta bort dem manuellt via [`rm`](#build_rm).

`build: xxxx`<a name="build_build"></a>

:   Som för [`prebuild`](#build_prebuild), men körs under själva byggfasen,
före huvudbygget med Ant eller Maven. Använd detta
bara för åtgärder som faktiskt bygger något. Alla
förberedelser av källkoden bör göras med [`init`](#build_init) eller [`prebuild`](#build_prebuild).

    Allt som byggs före `build` ignoreras, eftersom antingen
    Ant eller mvn körs för att städa byggmiljön
    omedelbart innan `build` eller slutbygget körs. Källkoden skannas
    också för att kontrollera att inga binärfiler finns.

    Du kan använda `$$SDK$$` och `$$NDK$$` för att
    ersätta dem med sökvägarna till Android SDK respektive
    NDK. Följande variabler är också tillgängliga för varje
    bygge: `$$VERSION$$`, `$$VERCODE$$` och `$$COMMIT$$`.

    Detta körs i [`subdir:`](#build_subdir) om det har angetts.

`buildjni: [yes|no|<dir list>]`<a name="build_buildjni"></a>

:   Aktiverar byggning av inbyggd kod med skriptet `ndk-build` före
huvudbygget med Ant. Värdet kan vara en lista över
kataloger relativa till appens huvudkatalog där ndk-build ska köras,
eller ”yes” som motsvarar ”.”. En uttrycklig lista kan
vara användbar för att bygga projekt med flera komponenter.

    Bygg- och skanningsprocesserna vägrar att bygga om den här parametern
    inte är angiven men katalogen `jni` finns. Om den inbyggda
    koden byggs på annat sätt, till exempel med en Gradle-uppgift,
    kan du ange `no` här för att undvika det. Om
    koden faktiskt inte behövs eller används ska du i stället
    ta bort katalogen, till exempel med [`rm: jni`](#build_rm). Att använda
    `buildjni: no` när jni-koden varken används eller byggs leder till ett
    fel om att inbyggda bibliotek förväntades i det resulterande paketet.

    __Obs__: Används bara av vissa gamla appar.

`ndk: <version>`<a name="build_ndk"></a>

:   Version av NDK som ska användas i bygget. Värdet
är NDK-versionen som en sträng i något av de
två officiella formaten, till exempel _r21e_ eller _21.4.7075529_. NDK r10e
eller senare stöds. Det kan också vara en lista
med versionssträngar, och alla angivna versioner installeras. Miljövariablerna `ANDROID_NDK` och
`ANDROID_NDK_HOME` får den första versionen i listan som värde.

`gradle: <flavour1>[,<flavour2>,...]`<a name="build_gradle"></a>

:   Bygg med Gradle i stället för Ant och ange vilka varianter
som ska användas. Skillnad mellan stora och små bokstäver spelar roll
för varianterna, eftersom det gäller även sökvägen till den resulterande APK-filen.

    Om bara en variant anges och den är ”yes”
    används ingen variant. För projekt med varianter måste du
    ange minst en giltig variant, eftersom ”yes” bygger
    dem alla var för sig. Gradle-uppgiften blir `assembel<flavors>Release`.

    Fastlane-metadata för den här varianten kan placeras i `./src/<buildFlavor>/fastlane/metadata/<locale>/` i stället för `./fastlane/metadata/<locale>/`.

`maven: yes[@<dir>]`<a name="build_maven"></a>

:   Bygg med Maven i stället för Ant. Ett extra `@<dir>`
anger för F-Droid att Maven ska köras i den relativa
underkatalogen. Ibland behövs `@..` för att byggena ska fungera korrekt.

`preassemble: <task1>[,<task2>,...]`<a name="build_preassemble"></a>

:   Lista över Gradle-uppgifter som ska köras
före assemble-uppgiften när ett Gradle-projekt byggs.

`gradleprops: <prop1>[,<prop2>,...]`<a name="build_gradleprops"></a>

:   Lista över Gradle-egenskaper som ska skickas till Gradle via kommandoraden.
En egenskap kan ha formen `foo` eller `key=value`.

    Exempel: `gradleprops=enableFoo,someSetting=bar`
    ger `gradle -PenableFoo -PsomeSetting=bar`.

`antcommands: <target1>[,<target2>,...]`<a name="build_antcommands"></a>

:   Ange en alternativ uppsättning Ant-kommandon (mål) i
stället för standardvärdet ”release”. Inga flaggor kan
anges, till exempel sökvägen till en _build.xml_-fil.

    __Obs__: Används bara av vissa gamla appar.

`output: <glob/to/output.apk>`<a name="build_output"></a>

:   Ange ett sökmönster för sökvägen till den osignerade APK-fil
från bygget som blir resultatet. Detta kan användas
tillsammans med byggmetoder som [`gradle: yes`](#build_gradle) eller [`maven: yes`](#build_maven).
Om ingen byggmetod anges är bygget manuellt. Kör
då dina byggkommandon, till exempel `make`, i [`build`](#build_build).

    Detta körs i [`subdir:`](#build_subdir) om det har angetts.

`postbuild: xxxx`<a name="build_postbuild"></a>

:   Som för [`prebuild`](#build_prebuild), men körs efter själva byggfasen,
det vill säga huvudbygget med Ant eller Maven.
Använd detta bara för åtgärder som efterbehandlar byggresultaten.

    Du kan använda `$$name$$` för att ersätta det med sökvägen
    till ett refererat srclib. Se katalogen `srclib` för detaljer.

    Du kan använda `$$SDK$$` och `$$NDK$$` för att
    ersätta dem med sökvägarna till Android SDK respektive
    NDK. Följande variabler är också tillgängliga för varje
    bygge: `$$VERSION$$`, `$$VERCODE$$` och `$$COMMIT$$`.

    Sökvägen till den resulterande APK-filen finns i `$$OUT$$`.

    Detta körs i [`subdir:`](#build_subdir) om det har angetts.

`novcheck: true`<a name="build_novcheck"></a>

:   Kontrollera inte att versionsnamnet och versionskoden i den resulterande APK-filen
stämmer genom att läsa byggresultatet. Utgå i stället från att
metadata är korrekta. Det tar bort en användbar rimlighetskontroll och
bör bara användas om värdena inte kan hämtas ut.

`antifeatures: <antifeature1>[,<antifeature2>,...]`<a name="build_antifeatures"></a>

:   Lista över antifunktioner för just detta
bygge. De beskrivs under [_AntiFeatures_](#AntiFeatures).

### _AllowedAPKSigningKeys_<a name="AllowedAPKSigningKeys"></a>

När automatiserade binärförråd skapas med `fdroid update` är det i allmänhet
enkelt att ta reda på vilka signeringsnycklar som förväntas för de insamlade
APK-filerna. Med `AllowedAPKSigningKeys` kan förrådsoperatören ange de
förväntade signeringsnycklarna. Därefter kontrollerar `fdroid update` att
APK-filerna är signerade med någon av dessa nycklar. Filer som inte matchar
tas inte med i förrådet. Om `fdroid update --delete-unknown` anges raderas
de filer som inte matchar. En automatiserad process kan sedan hämta nyare
APK-filer till förrådet, och de tas bara med om de har en känd och godkänd
signatur. Värdet är SHA-256-fingeravtrycket för signeringscertifikatet i
hexadecimal form med små bokstäver. Det kan hämtas med `apksigner` från
Android SDK:

```bash
apksigner verify --print-certs example.apk | grep SHA-256
```

Eller alternativt med `keytool` från Java Development Kit (JDK):

```bash
keytool -printcert -jarfile example.apk | sed -n 's/[[:space:]]*SHA256: //p' | tr -d ':' | tr '[:upper:]' '[:lower:]'
```

Vanligtvis signeras APK-filer av en enda signerare. APK-filer som kräver
verifiering av [flera
signerare](https://developer.android.com/tools/apksigner#usage-sign) stöds
för närvarande inte av _AllowedAPKSigningKeys_. Det är ganska ovanligt.

### _AntiFeatures_<a name="AntiFeatures"></a>

Detta är valfritt. Om fältet finns innehåller det en kommaseparerad lista
med något av följande värden som beskriver
[antifunktioner](../Anti-Features) i appen. Det är bra att ange orsakerna
till antifunktionerna i beskrivningen:

* `Ads` – appen innehåller annonser.
* `DisabledAlgorithm` – appen signerades med en signaturalgoritm som anses
  föråldrad eller osäker.
* `KnownVuln` – appen har kända säkerhetssårbarheter.
* `NonFreeAdd` – appen främjar ofria tillägg och fungerar i praktiken som
  reklam för annan ofri programvara.
* `NonFreeAssets` – appen innehåller och använder ofria resurser. Vanligast
  är konstnärligt material, exempelvis bilder, ljud och musik, med en licens
  som begränsar kommersiell användning eller bearbetning. Det gäller till
  exempel Creative Commons-licenser med begränsningen ”Non-Commercial” (NC)
  eller ”No Derivatives” (ND).
* `NonFreeDep` – appen är beroende av en ofri app, till exempel Spotify
  eller WhatsApp. Den kräver att appen är installerad på enheten men
  inkluderar den inte.
* `NonFreeNet` – appen främjar eller är helt beroende av en proprietär
  nätverkstjänst.
* `NoSourceSince` – ursprungsprojektets källkod för appen är inte längre
  tillgänglig. Antingen har appen blivit kommersiell, förrådet lagts ned
  eller flyttats till en plats som vi för närvarande inte känner till. Det
  innebär vanligtvis att inga fler uppdateringar kommer om inte källkoden
  dyker upp igen.
* `TetheredNet` – appen är helt beroende av en tjänst som är omöjlig eller
  svår att ersätta. Ett byte kräver ändringar i appen eller
  tjänsten. Antifunktionen används inte om det finns en enkel inställning
  som låter dig rikta appen till en körande instans av en alternativ,
  offentligt tillgänglig serverlösning som kan drivas i egen regi.
* `Tracking` – användar- eller aktivitetsdata spåras eller läcker som
  standard. Detta gäller om appen eller en funktion inte kan användas utan
  att sådana data samlas in och delas, eller utan att förfrågningar görs
  till en datainsamlande nätverkstjänst, oavsett om tjänsten bygger på fri
  programvara. Exempel är aktivitetsbaserad hämtning av väderdata, kartor
  och avatarer från tjänster för lagring och leverans av data, eller
  uppladdning av kraschloggar.

### _Disabled_<a name="Disabled"></a>

Om fältet finns tas appen inte med i det offentliga indexet. Det gör att
metadata kan behållas medan publiceringen av appen tillfälligt är
avstängd. Värdet bör beskriva varför appen är avstängd. Inga APK-filer eller
källkodsarkiv tas bort: för att ta bort en APK-fil, se
[`disable`](#build_disable) i avsnittet _Builds_ eller ta bort den manuellt
för utvecklarbyggen. Fältet används därför när en app inte längre fyller
någon funktion, eftersom källkodsarkivet behålls.

### _RequiresRoot_<a name="RequiresRoot"></a>

Ange det här valfria fältet till `true` om appen behöver root-behörighet för
att kunna användas. Då kan klienten filtrera bort den om användaren vill
det. Oavsett om root-behörighet krävs är det bra att lägga till ett stycke i
beskrivningen om när och varför rotbehörighet kan begäras.

### _ArchivePolicy_<a name="ArchivePolicy"></a>

Detta styr hur äldre versioner av en app flyttas till arkivförrådet, om ett
sådant har konfigurerats. I konfigurationen anges ett standardvärde för det
högsta antalet versioner som behålls i huvudförrådet innan äldre versioner
flyttas till arkivet. Den appspecifika inställningen kan åsidosätta detta.

Versionen som anges via [_CurrentVersionCode_](#CurrentVersionCode)
betraktas alltid som den senaste när det avgörs vilka versioner som ska
arkiveras. Om _ArchivePolicy_ är `1` behålls därför bara APK-filen som
motsvarar CVC, vilket inte nödvändigtvis är den med högst versionskod.

Det enda format som för närvarande stöds är `n`, där `n` är antalet
versioner som ska behållas. Standardvärdet är `3`. För appar med en lista
över [_VercodeOperation_](#VercodeOperation) beräknas standardvärdet som 3 ×
antalet operationer. För en app med två operationer, för två ABI:er, behålls
till exempel 6 versioner.

### _AutoUpdateMode_<a name="AutoUpdateMode"></a>

Detta avgör hur nya byggposter skapas automatiskt när nya utgåvor blir
tillgängliga, det vill säga hur en ny Build Version-rad läggs till i
metadata. Det sker tillsammans med funktionen
[_UpdateCheckMode_](#UpdateCheckMode). När den funktionen upptäcker en
uppdatering bearbetas den också enligt den här inställningen.

Aktivera genom att ange ett av de lägen som stöds:

* `Version` – automatisk uppdatering är aktiverad.

  Om [_UpdateCheckMode_](#UpdateCheckMode) är `Tags` ska detta anges som
  `Version` utan något mönster. Den kontrollerade taggen används direkt.

  Om _UpdateCheckMode_ är `HTTP` ska ett mönster läggas till
  efter `Version`. Mönstret används för att skapa ett
  värde, ett taggnamn, för egenskapen [`commit:`](#build_commit) i nya byggblock.
  Det är helt enkelt text där `%v` och `%c`
  ersätts med önskat versionsnamn respektive versionskod. Den resulterande strängen
  måste motsvara en befintlig tagg i appens förråd,
  som F-Droid sedan använder för att bygga motsvarande version.

  Om en app till exempel alltid har en tagg
  `2.7.2` som motsvarar version 2.7.2 anger du `Version %v`.
  Om en app alltid har en tagg `ver_1234` för
  en version med versionskod 1234 anger du `Version ver_%c`.

  Dessutom kan ett suffix läggas till versionsnamnet i
  det här steget för att skilja F-Droids bygge
  från originalet. I det första exemplet ovan skulle
  du ange `Version +-fdroid %v`, där `-fdroid` är
  suffixet som läggs till i [`versionName`](#build_versionName) som anges
  i till exempel `build.gradle` när APK-filen byggs.

För appar med en lista över [_VercodeOperation_](#VercodeOperation) är
antalet byggen lika med antalet poster i listan.

### _UpdateCheckMode_<a name="UpdateCheckMode"></a>

Detta avgör metoden för att upptäcka nya utgåvor, det vill säga hur
processen `fdroid checkupdates` uppdaterar fälten
[_CurrentVersion_](#CurrentVersion) och
[_CurrentVersionCode_](#CurrentVersionCode) i metadata.

Som standard görs ingen kontroll eftersom det inte finns någon lämplig
automatiserad metod. Uppdateringar behöver kontrolleras manuellt. Använd
detta till exempel när instabila eller korrigerade versioner distribueras,
när bygget sker i en annan katalog än den med _AndroidManifest.xml_, när
utvecklarna använder Gradle och lagrar versionsinformation i en separat fil,
när de skapar en ny gren för varje utgåva utan taggar eller när du har
ändrat logiken för paketnamnet eller versionskoden.

Aktivera genom att ange ett av de lägen som stöds:

* `Static` – ingen kontroll görs. Antingen har utvecklingen upphört eller så
  vill man inte ha nya versioner. Metoden används också när ingen annan
  kontrollmetod finns och ursprungsutvecklaren håller oss informerade om nya
  versioner.

* `RepoManifest` – vid den senaste incheckningen letas _AndroidManifest.xml_
  och _build.gradle_ upp i katalogen där de fanns i det senaste bygget. Om
  metoden passar beror på apputvecklarnas arbetsprocess. Ange den bara om du
  är säker på att den passar. Vissa utvecklare höjer till exempel versionen
  när utvecklingen inleds i stället för vid publicering. Den ger ett fel om
  _AndroidManifest.xml_ har flyttats till en annan katalog eller om
  paketnamnet har ändrats. Den aktuella version som anges behöver inte vara
  korrekt, eftersom inte alla versioner lämpar sig för publicering. Före
  bygget behöver du därför ofta kontrollera om ursprungsutvecklarna har
  publicerat versionen någonstans, antingen genom att kontrollera deras
  APK-filer eller taggarna i källkodsförrådet.

  För förråd av typen `git` kan du använda
  `RepoManifest/yourbranch` som _UpdateCheckMode_, så att ”yourbranch” används i
  stället för standardgrenen. Standardgrenen är ”_master_”. Detta fungerar
  inte för förråd av typen `srclib`.

* `Tags` – filerna _AndroidManifest.xml_ och _build.gradle_ i alla taggade
  revisioner i källkodsförrådet kontrolleras för att hitta den högsta
  versionskoden. Om metoden passar beror på apputvecklarnas
  arbetsprocess. Ange den bara om du är säker på att den passar. Den bör
  inte användas om utvecklarna taggar instabila versioner eller brukar
  glömma att tagga utgåvor. Precis som `RepoManifest` ger den inte rätt
  värde om _AndroidManifest.xml_ har flyttats till en annan katalog. Trots
  dessa förbehåll är detta ofta det föredragna _UpdateCheckMode_.

  För närvarande fungerar det bara för `git` -förråd.

  Lägg valfritt till ett reguljärt uttryck sist, avskilt med
  ett blanksteg, för att bara kontrollera taggar som matchar
  mönstret. Om appar taggar andra versioner än utgåvor,
  till exempel `X.X-alpha`, kan du filtrera bort dem
  med något i stil med `.*[0-9]$`, som
  kräver att taggnamnet slutar med en siffra. Exempel: `UpdateCheckMode: Tags .*[0-9]$`

  Du kan valfritt ange [_UpdateCheckData_](#UpdateCheckData) för att
  hämta versionskod och namn från angivna förrådsfiler
  i stället för standardfilerna, som i de
  flesta fall är `build.gradle` eller `AndroidManifest.xml`.

* `HTTP` – HTTP-förfrågningar används för att fastställa aktuell versionskod
  och aktuellt versionsnamn. Detta styrs av fältet
  [_UpdateCheckData_](#UpdateCheckData), som har formen
  `urlcode|excode|urlver|exver`.

  Först hämtas dokumentet från `urlcode` om fältet inte
  är tomt och matchas mot det reguljära uttrycket
  `excode`. Den första gruppen blir versionskoden.

  Sedan hämtas dokumentet från `urlver` om fältet inte är tomt
  och matchas mot det reguljära uttrycket `exver`. Den första
  gruppen blir versionsnamnet. Fältet `urlver` kan anges som enbart ”.”,
  vilket betyder att samma dokument som hämtades för versionskoden ska
  användas igen i stället för att ett annat hämtas.

### _VercodeOperation_<a name="VercodeOperation"></a>

Operation som ska tillämpas på versionskoden från angivet
[_UpdateCheckMode_](#UpdateCheckMode). `%c` ersätts med den faktiska
versionskoden och hela strängen skickas till Pythons `eval`-funktion.

Särskilt användbart för appar som ska kompileras för olika ABI:er men vars
versionskoder inte alltid har avslutande nollor. Med flera
_VercodeOperation_ kan vi till exempel följa uppdateringar och bygga upp
till fyra olika versioner av varje utgåva från ursprungsprojektet,
exempelvis för fyra arkitekturer:

```yaml
VercodeOperation:
  - 100 * %c + 1
  - 100 * %c + 2
  - 100 * %c + 3
  - 100 * %c + 4
```

Fyra byggblock kopieras alltså från ovan och läggs till som en uppdatering,
med versionskoder som beräknas med var och en av de matematiska
operationerna.

### _UpdateCheckIgnore_<a name="UpdateCheckIgnore"></a>

Vid kontroll av uppdateringar via [_UpdateCheckMode_](#UpdateCheckMode) kan
du ange ett reguljärt uttryck som gör att en version ignoreras om
versionsnamnet matchar uttrycket. Du kan till exempel ange ”beta” för att
ignorera versionsnamn som innehåller den texten.

Endast tillgängligt med [_UpdateCheckMode_](#UpdateCheckMode) `HTTP`.

### _UpdateCheckName_<a name="UpdateCheckName"></a>

Vid kontroll av uppdateringar via _UpdateCheckMode_ kan du ange paketnamnet
att söka efter. Det är användbart när appar har ett fast paketnamn men
ändrar det programmatiskt i vissa varianter, till exempel genom att lägga
till ”.open” eller ”.free” sist i namnet.

Du kan också använda `Ignore` för att hoppa över sökningen efter
paketnamnet. Detta bör bara användas i vissa särskilda fall, till exempel om
appens fil `build.gradle` inte innehåller paketnamnet.

### _UpdateCheckData_<a name="UpdateCheckData"></a>

Används tillsammans med [_UpdateCheckMode_](#UpdateCheckMode) `Tags` eller
`HTTP`.

```yaml
UpdateCheckData: <vercode-location>|<RegEx-for-versionCode>|<versionName-location>|<RegEx-for-versionName>
```

* `vercode-location` – URL (med `UpdateCheckMode: HTTP`) eller filsökväg
  relativt förrådets rot. Lämna tomt för att kontrollera taggnamnet i
  stället (med `UpdateCheckMode: Tags`).
* `RegEx-for-versionCode` – reguljärt uttryck som matchar `versionCode`.
* `versionName-location` – samma som `vercode-location`, fast för
  `versionName`. Tecknet `.` betyder att `vercode-location` ska
  användas. Lämna tomt för att kontrollera taggnamnet i stället, endast med
  `UpdateCheckMode: Tags`.
* `RegEx-for-versionName` – liknar `RegEx-for-versionCode`, fast för
  `versionName`.
* Pipe-operatorer i reguljära uttryck stöds för närvarande inte.

Exempel för `UpdateCheckMode: Tags`:

* Flutter-app med `pubspec.yaml` i förrådets rot:
  `pubspec.yaml|version:\s.+\+(\d+)|.|version:\s(.+)\+`
* Använd Git-taggen som versionsnamn:
  `app/build.gradle|versionCode\s(\d+)||`
* Ett reguljärt uttryck för att hämta versionsnamnet från taggen kan anges
  valfritt: `app/build.gradle|versionCode\s(\d+)||Android-([\d.]+)`
* Om ingen fil för versionskoden har angetts kan kod och namn hämtas från
  taggen: `'|\+(\d+)||Android-([\d.]+)'`
* Obs! Använd enkla citattecken runt hela värdet om du lämnar
  `vercode-location` tomt: `UpdateCheckData: '|\+(\d+)||Android-([\d.]+)'`

Exempel för `UpdateCheckMode: HTTP`:

* `https://foo/version.json|"version_code":.*"(.*)"|.|"version_name":.*\"(.*)\",`
* `https://foo/version_fdroid.txt|versionCode=(.*)|.|versionName=(.*)`

### _CurrentVersion_<a name="CurrentVersion"></a>

Det
[versionsnamn](https://developer.android.com/guide/topics/manifest/manifest-element.html#vname)
som hör till den rekommenderade utgåvan. Det kan finnas nyare versioner av
appen, till exempel instabila versioner, och det finns nästan säkert
äldre. Detta bör vara den version som rekommenderas för allmän
användning. Om källkoden för den aktuella versionen saknas eller om ofria
bibliotek används bör detta helst vara den senaste version som fortfarande
är fri. Det kan ändå vara praktiskt att behålla den automatiska
uppdateringskontrollen. Se [_NoSourceSince_](#NoSourceSince).

Det här fältet uppdateras normalt automatiskt. Se
[_UpdateCheckMode_](#UpdateCheckMode).

### _CurrentVersionCode_<a name="CurrentVersionCode"></a>

Den
[versionskod](https://developer.android.com/guide/topics/manifest/manifest-element.html#vcode)
som motsvarar fältet [_CurrentVersion_](#CurrentVersion). Båda fälten måste
vara korrekta och stämma överens, även om det är den aktuella versionskoden
som Android använder för att avgöra versionsordningen och F-Droid-klienten
använder för att avgöra vilken version som bör rekommenderas.

Det här fältet uppdateras normalt automatiskt. Se
[_UpdateCheckMode_](#UpdateCheckMode).

Om fältet inte anges rekommenderar klienterna den högsta version de kan
rekommendera, som om _CurrentVersionCode_ vore oändligt.

### _NoSourceSince_<a name="NoSourceSince"></a>

Om källkoden saknas för den [_CurrentVersion_](#CurrentVersion) som
ursprungsprojektet anger, eller om ofria delar har införts, anger detta den
första versionen som saknar källkod. Appar där källkoden bara saknas för en
eller några versioner men finns för nyare versioner ska inte räknas
hit. Fältet är avsett att visa vilka appar som för närvarande inte
distribuerar källkod och från vilken version källkoden saknas.

## Utgångna eller borttagna fält

### _Provides_<a name="Provides"></a>

Kommaseparerad lista över app-ID:n som den här appen tillhandahåller. Fältet
var bara ett utkast och användes aldrig till något. Det stöddes varken i
_index-v1.json_ eller i _.yml_-metadatafiler.
