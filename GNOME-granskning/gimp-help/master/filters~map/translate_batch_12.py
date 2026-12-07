from pathlib import Path
import polib
root=Path(__file__).parent
catalog_path=root/'merged-against-current-pot.po';catalog=polib.pofile(str(catalog_path),encoding='utf-8')
translations={
'This filter is found in the main menu under <menuchoice><guimenu>Filters</guimenu><guisubmenu>Map</guisubmenu><guimenuitem>Bump Map…</guimenuitem></menuchoice>.':'Filtret finns i huvudmenyn under <menuchoice><guimenu>Filter</guimenu><guisubmenu>Karta</guisubmenu><guimenuitem>Bumpmappning…</guimenuitem></menuchoice>.',
'<quote>Bump Map</quote> filter options':'Filteralternativ för <quote>Bumpmappning</quote>',
'Height Map':'Höjdkarta',
'Clicking on this button opens a small file browser with two panels. On the left panel, images present on your screen are listed: the active image is selected. On the right panel, you see the layers list of the active image: double click on the layer you want to use as a map for bump-mapping; the file browser is closed and a layer thumbnail appears in the Aux Input button.':'När du klickar på knappen öppnas en liten filväljare med två paneler. Den vänstra panelen listar bilder som är öppna på skärmen och markerar den aktiva bilden: I den högra panelen visas den aktiva bildens lager. Dubbelklicka på lagret du vill använda som bumpkarta. Filväljaren stängs och en miniatyr av lagret visas på knappen Extra indata.',
'The right panel has a <guilabel>Channels</guilabel> tab: TODO':'Den högra panelen har en flik för <guilabel>Kanaler</guilabel>: beskrivning saknas',
'Type':'Typ',
'Linear':'Linjär',
'Bump height is a direct function of luminosity.':'Reliefhöjden är direkt proportionell mot ljusheten.',
'Spherical':'Sfärisk',
'Bump height is a spherical function of luminosity.':'Reliefhöjden följer en sfärisk funktion av ljusheten.',
'Sinusoidal':'Sinusformad',
'Bump height is a sinusoidal function of luminosity.':'Reliefhöjden följer en sinusformad funktion av ljusheten.',
'Compensate':'Kompensera',
'Invert':'Invertera',
'Tiled':'Sida-vid-sida',
'Azimuth':'Azimut',
'Offset X':'X-förskjutning',
'Offset Y':'Y-förskjutning',
'Waterlevel':'Vattennivå',
'If your image has transparent areas, they will be treated like dark areas and will appear as hollows after bump-mapping. With this slider, you can reduce hollows as if sea level was raising. This hollows will disappear when sea level value reaches 255. If the Invert bump-map option is checked, transparent areas will be treated as bright areas, and then Waterlevel slider will plane bumps down.':'Om bilden innehåller genomskinliga områden behandlas de som mörka och blir fördjupningar efter bumpmappning. Med reglaget kan du minska fördjupningarna, som om vattennivån steg. Fördjupningarna försvinner när vattennivån når 255. Om alternativet Invertera bumpkarta är markerat behandlas genomskinliga områden som ljusa, och reglaget Vattennivå plattar då ut upphöjningarna.',
'Ambient lighting factor':'Faktor för omgivningsljus',
'Using Bumpmap filter':'Använda filtret Bumpmappning',
'We shall emboss an image with a text.':'Vi ska ge en bild relief med hjälp av text.',
'Open your main image.':'Öppna huvudbilden.',
'The image and the map':'Bilden och kartan',
'Create the map: here a white text on black background. <placeholder-1/>':'Skapa kartan: här visas vit text mot svart bakgrund. <placeholder-1/>',
'<menuchoice><guimenu>Edit</guimenu><guimenuitem>Copy</guimenuitem></menuchoice> the map. Activate the image and <menuchoice><guimenu>Edit</guimenu><guisubmenu>Paste as</guisubmenu><guimenuitem>Paste as Single Layer</guimenuitem></menuchoice>. Right click on the new layer and select <guimenuitem>Layers to Image Size</guimenuitem> to make the layer the same size as the image.':'<menuchoice><guimenu>Redigera</guimenu><guimenuitem>Kopiera</guimenuitem></menuchoice> kartan. Aktivera bilden och välj <menuchoice><guimenu>Redigera</guimenu><guisubmenu>Klistra in som</guisubmenu><guimenuitem>Klistra in som ett lager</guimenuitem></menuchoice>. Högerklicka på det nya lagret och välj <guimenuitem>Lager till bildstorlek</guimenuitem> så att lagret får samma storlek som bilden.',
'The map layer being active, apply a Gaussian Blur. Here, the default 1.5 pixels is used.':'Markera kartlagret och tillämpa Gaussisk oskärpa. Här används standardvärdet 1,5 bildpunkter.',
'Make the map layer invisible and activate the image layer.':'Gör kartlagret osynligt och aktivera bildlagret.',
'Bump Map filter applied. Depth = 3. Ambient lighting factor&nbsp;=&nbsp;0.326.':'Filtret Bumpmappning tillämpat. Djup = 3. Faktor för omgivningsljus&nbsp;=&nbsp;0.326.',
'Open the <quote>Bump Map</quote> filter. Click on the <guibutton>Height Map</guibutton> button and double-click on the text layer in the right panel. <placeholder-1/>':'Öppna filtret <quote>Bumpmappning</quote>. Klicka på knappen <guibutton>Höjdkarta</guibutton> och dubbelklicka på textlagret i den högra panelen. <placeholder-1/>',
}
entries={e.msgid:e for e in catalog if e.msgid and not e.obsolete};missing=sorted(set(translations)-set(entries))
if missing:raise SystemExit(f'Missing current POT entries: {missing!r}')
for src,target in translations.items():
 e=entries[src];e.msgstr=target;e.flags=[f for f in e.flags if f!='fuzzy'];e.fuzzy=False
catalog.save(str(catalog_path));source=polib.pofile(str(root/'latest-current-2026-11-28.pot'),encoding='utf-8');source_entries={e.msgid:e for e in source if e.msgid}
batch=polib.POFile();batch.metadata=catalog.metadata.copy();batch.header=catalog.header
ref=polib.POFile();ref.metadata=catalog.metadata.copy();ref.header=catalog.header
for src in translations:batch.append(entries[src]);ref.append(source_entries[src])
batch.save(str(root/'gimp-help-master-filters-map-2026-11-28-batch-12.po'));ref.save(str(root/'batch-12-reference.pot'))
print(f'Updated {len(translations)}')
