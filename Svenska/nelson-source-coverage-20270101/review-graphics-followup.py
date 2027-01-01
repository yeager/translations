from pathlib import Path
import json
p=Path(__file__).parent
m=json.loads((p/'methods.json').read_text())
o=json.loads((p/'reviewed-overrides.json').read_text())
rows="""A colormap can only be used with an MxN indexed image.|En färgkarta kan bara användas med en indexerad M × N-bild.
A figure is required to apply a theme.|En figur krävs för att tillämpa ett tema.
A scalar graphics object handle is expected.|En referens till ett skalärt grafikobjekt förväntas.
Allow pop-up windows to open the figure print preview.|Tillåt popupfönster för att öppna figurens utskriftsförhandsvisning.
An axes handle is expected.|En referens till ett axelobjekt förväntas.
Annotation parent must be a figure.|Överordnat objekt för en annotation måste vara en figur.
Argument must be a graphics object handle or TiledChartLayout with row/col.|Argumentet måste vara en referens till ett grafikobjekt eller en TiledChartLayout med rad och kolumn.
Argument must be a graphics object handle.|Argumentet måste vara en referens till ett grafikobjekt.
Axes object does not have a valid parent figure.|Axelobjektet saknar en giltig överordnad figur.
Cannot copy root graphics object.|Det går inte att kopiera rotgrafikobjektet.
Cannot export figure scene.|Det går inte att exportera figurens scen.
Cannot export figure.|Det går inte att exportera figuren.
Cannot render figure as PNG.|Det går inte att rendera figuren som PNG.
Cannot update figure view.|Det går inte att uppdatera figurvyn.
Colormap must be an Nx3 numeric array.|Färgkartan måste vara en numerisk N × 3-array.
Colormap must have at least three columns.|Färgkartan måste ha minst tre kolumner.
Context menu graphics object expected.|Ett grafikobjekt för en kontextmeny förväntas.
Dock the figure into the Nelson desktop|Docka figuren i Nelsons skrivbord
Drag the sample count below and re-run — the figure appears inline.|Dra i reglaget för antalet sampel nedan och kör igen – figuren visas direkt i dokumentet.
Expected a scalar animatedline graphics object.|Ett skalärt animatedline-grafikobjekt förväntas.
Expected an animatedline graphics object.|Ett animatedline-grafikobjekt förväntas.
Expected figure graphics object(s).|Ett eller flera figurgrafikobjekt förväntas.
Expected figure graphics object.|Ett figurgrafikobjekt förväntas.
Expected graphics object handle(s).|En eller flera referenser till grafikobjekt förväntas.
Expected graphics object or web graphics handle.|Ett grafikobjekt eller en referens till ett webbgrafikobjekt förväntas.
Expected plot object handle(s).|En eller flera referenser till plottobjekt förväntas.
Expected text in renderer information field.|Text förväntas i renderarens informationsfält.
Export figure|Exportera figur
Figure navigation|Figurnavigering
Figure properties|Figuregenskaper
Figure ready to print|Figuren är klar för utskrift
Figure, context menu, or menu parent expected.|En figur, kontextmeny eller ett överordnat menyobjekt förväntas.
Figure, uipanel, uibuttongroup or uitab expected.|En figur, uipanel, uibuttongroup eller uitab förväntas.
Figure, uipanel, uibuttongroup, uitab or uicontrol graphic object expected.|Ett grafikobjekt av typen figure, uipanel, uibuttongroup, uitab eller uicontrol förväntas.
First argument must be a graphics object handle.|Första argumentet måste vara en referens till ett grafikobjekt.
First argument must be a single figure handle.|Första argumentet måste vara en referens till en enda figur.
Fit (F): fit the selected axes to data and keep the current orientation. Double-click a subplot to fit it.|Anpassa (F) axlarna i det valda deldiagrammet till data och behåll den aktuella orienteringen. Dubbelklicka på ett deldiagram för att anpassa det.
HSV colormap values must be in the range [0, 1].|HSV-färgkartans värden måste ligga i intervallet [0, 1].
HTML figure export is unavailable (replayer plumbing not found).|Export av figuren till HTML är inte tillgänglig (stödet för återuppspelning hittades inte).
Invalid bubble legend title.|Ogiltig titel för bubbeldiagrammets teckenförklaring.
Invalid figure handle.|Ogiltig referens till en figur.
Invalid legend argument.|Ogiltigt argument för teckenförklaringen.
Invalid parent: Figure or UI container graphics object expected.|Ogiltigt överordnat objekt: ett grafikobjekt av typen figur eller UI-behållare förväntas.
Invalid parent: container is not attached to a figure.|Ogiltigt överordnat objekt: behållaren är inte kopplad till någon figur.
Invalid web figure key event.|Ogiltig tangentbordshändelse för webbfiguren.
Menu or context menu graphics object expected.|Ett grafikobjekt för en meny eller kontextmeny förväntas.
More figure actions|Fler figuråtgärder
No exported figure received.|Ingen exporterad figur togs emot.
No figure received for printing.|Ingen figur togs emot för utskrift.
Open in figure window|Öppna i figurfönster
Pan (P): drag to move the view inside the axes; keep the subplot in place|Panorera (P): dra för att flytta vyn inom axlarna och behåll deldiagrammet på plats
Pan exceeds the finite axes range.|Panoreringen överskrider axlarnas ändliga intervall.
ParallelCoordinatesPlot cannot be a child of Axes.|ParallelCoordinatesPlot kan inte vara ett underordnat objekt till Axes.
Parent is a deleted graphics object.|Det överordnade objektet är ett borttaget grafikobjekt.
Parent must be a figure or UI container graphics object.|Det överordnade objektet måste vara ett grafikobjekt för en figur eller en UI-behållare.
Parent must be a figure, a panel, a tab or a TiledChartLayout.|Det överordnade objektet måste vara en figur, en panel, en flik eller en TiledChartLayout.
Parent must be a figure, a ui container or a tiled layout.|Det överordnade objektet måste vara en figur, en UI-behållare eller en layout med rutor.
Plot details bar|Fält med plottdetaljer
Plot sin(x) from -pi to pi|Plotta sin(x) från -pi till pi
Plotting is only supported for two-dimensional inputs.|Plottning stöds endast för tvådimensionella indata.
Preparing figure…|Förbereder figur…
Redo figure edit|Gör om figurändring
Replace the reference for Restore view with the selected subplot’s current view|Ersätt referensvyn för Återställ vy med det valda deldiagrammets aktuella vy
Restore the saved orientation, camera and limits of the selected subplot|Återställ den sparade orienteringen, kameran och gränserna för det valda deldiagrammet
Rotate (R): change the 3D orientation of the selected subplot|Rotera (R): ändra 3D-orienteringen för det valda deldiagrammet
Scalar graphics object expected.|Ett skalärt grafikobjekt förväntas.
Slice surface arrays must have the same size.|Arrayerna för skivytorna måste ha samma storlek.
The figure print preview could not be loaded.|Figurens utskriftsförhandsvisning kunde inte laddas.
Too many variables to plot.|För många variabler att plotta.
Toolbar must be an axes toolbar handle or empty.|Verktygsfältet måste vara en referens till ett axelverktygsfält eller vara tomt.
Tree or TreeNode graphics object expected.|Ett grafikobjekt av typen Tree eller TreeNode förväntas.
Undock the figure from the Nelson desktop|Frigör figuren från Nelsons skrivbord
Unknown figure action.|Okänd figuråtgärd.
Unknown output plot type.|Okänd typ av utdataplott.
Valid figure and path of a supported image format expected.|En giltig figur och en sökväg för ett bildformat som stöds förväntas.
Web graphics handle expected.|En referens till ett webbgrafikobjekt förväntas.
WordCloudChart cannot be a child of Axes.|WordCloudChart kan inte vara ett underordnat objekt till Axes.
figure|figur
render figures with the web backend (no Qt figure windows)|rendera figurer med webbens bakände (inga Qt-figurfönster)"""
fixes={}
for row in rows.splitlines():
 k,v=row.split('|',1)
 assert k in m,k
 fixes[k]=v;o[k]=v
(p/'reviewed-overrides.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
(p/'graphics-followup.json').write_text(json.dumps(fixes,ensure_ascii=False,indent=2)+'\n')
print('Reviewed',len(fixes))
