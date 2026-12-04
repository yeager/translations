from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import polib

root = Path(__file__).parent
original_path = root / 'gnome-panel.clock.master.sv.original.po'
reviewed_path = root / 'gnome-panel.clock.master.sv.reviewed.po'
audit_path = root / 'review-audit.tsv'
source_po = polib.pofile(str(original_path))

changes = {
    'Clock Manual': 'Handbok för miniprogrammet Klocka',
    'GNOME Documentation Project': 'GNOME:s dokumentationsprojekt',
    'Introduction': 'Inledning',
    'To Add Clock to a Panel': 'Lägg till miniprogrammet Klocka på en panel',
    'Many of the names used by companies to distinguish their products and services are claimed as trademarks. Where those names appear in any GNOME documentation, and the members of the GNOME Documentation Project are made aware of those trademarks, then the names are in capital letters or initial capital letters.': 'Många namn som företag använder för att skilja sina produkter och tjänster åt är varumärken. När sådana namn förekommer i GNOME-dokumentation och medlemmarna i GNOME:s dokumentationsprojekt känner till varumärkena, skrivs namnen med versaler eller inledande versal.',
    'Perform the following steps:': 'Gör så här:',
    'Right-click on the panel.': 'Högerklicka på panelen.',
    'Scroll down the list of items in the <guilabel>Add to Panel</guilabel> dialog, then select <guilabel>Clock</guilabel>.': 'Rulla nedåt i listan med objekt i dialogrutan <guilabel>Lägg till i panelen</guilabel> och välj sedan <guilabel>Klocka</guilabel>.',
    'Click <guibutton>Add</guibutton>.': 'Klicka på <guibutton>Lägg till</guibutton>.',
    'The <application>Clock</application> applet displays the date and time, and when clicked, displays a calendar. The <application>Clock</application> can be customized to show seconds or a 12 or 24 hour clock.': 'Miniprogrammet <application>Klocka</application> visar datum och tid. När du klickar på det visas även en kalender. Du kan ställa in <application>Klocka</application> så att den visar sekunder och tiden i 12- eller 24-timmarsformat.',
    'Click on the applet to open a small calendar showing the current month. To close the calendar, click again on the part of the applet that is in the panel.': 'Klicka på miniprogrammet för att öppna en liten kalender med den aktuella månaden. Stäng kalendern genom att klicka en gång till på den del av miniprogrammet som finns i panelen.',
    'You can change the month shown in the calendar by clicking the arrows to each side of the month and year text.': 'Du kan ändra vilken månad kalendern visar genom att klicka på pilarna på var sida om texten med månad och år.',
    'Double-click a day in the calendar to launch the <application>Evolution</application> groupware application.': 'Dubbelklicka på en dag i kalendern för att starta grupprogrammet <application>Evolution</application>.',
    'To Insert the Date or Time Into an Application': 'Infoga datum eller tid i ett program',
    'To insert the date or time from the <application>Clock</application> applet into an application, perform the following steps:': 'Gör så här för att infoga datum eller tid från miniprogrammet <application>Klocka</application> i ett program:',
    'Choose one of the following menu items from the applet popup menu:': 'Välj ett av följande menyalternativ på miniprogrammets snabbmeny:',
    'Point to the location in your application where you want to insert the item.': 'Placera markören där du vill infoga posten i programmet.',
    'Choose <menuchoice><guimenu>Edit</guimenu><guimenuitem>Paste</guimenuitem> </menuchoice> or middle-click to insert the item.': 'Välj <menuchoice><guimenu>Redigera</guimenu><guimenuitem>Klistra in</guimenuitem> </menuchoice> eller klicka med musens mittknapp för att infoga posten.',
    'To Adjust the System Date or Time': 'Ändra systemdatum eller systemtid',
    'To adjust the system date or time that the <application>Clock</application> applet displays, perform the following steps:': 'Gör så här om du vill ändra det systemdatum eller den systemtid som miniprogrammet <application>Klocka</application> visar:',
    'Type the <literal>root</literal> password, then click <guibutton>OK</guibutton>.': 'Ange lösenordet för <literal>root</literal> och klicka på <guibutton>OK</guibutton>.',
    'The <application>Clock</application> applet starts the system tool that sets the system date and time. Use the tool to adjust the date and time.': 'Miniprogrammet <application>Klocka</application> startar systemverktyget som ställer in systemdatum och systemtid. Använd verktyget för att ändra datum och tid.',
    'To configure the <application>Clock</application>, right-click on the applet, then choose <guimenuitem>Preferences</guimenuitem>. You will be presented with three tabs to change preferences for <guimenuitem>General</guimenuitem>, <guimenuitem>Locations</guimenuitem> or <guimenuitem>Weather</guimenuitem>.': 'Högerklicka på miniprogrammet och välj <guimenuitem>Inställningar</guimenuitem> om du vill ställa in <application>Klocka</application>. Då visas tre flikar där du kan ändra inställningarna för <guimenuitem>Allmänt</guimenuitem>, <guimenuitem>Platser</guimenuitem> eller <guimenuitem>Väder</guimenuitem>.',
    '<guilabel>12 hour</guilabel>': '<guilabel>12-timmarsformat</guilabel>',
    'Display the time in the a.m./p.m. format.': 'Visa tiden med förmiddags- och eftermiddagsangivelse.',
    'This option is not shown if your session language does not use the 12 hour clock.': 'Det här alternativet visas inte om sessionsspråket inte använder 12-timmarsformat.',
    '<guilabel>24 hour</guilabel>': '<guilabel>24-timmarsformat</guilabel>',
    'Select this option to display the date in the applet.': 'Välj det här alternativet om du vill visa datumet i miniprogrammet.',
    'Select this option to display the current weather forecast at your location. The weather will be displayed as an icon for sunny, cloudy, rain or more.': 'Välj det här alternativet om du vill visa väderprognosen för din plats. Vädret visas med en ikon, till exempel för sol, moln eller regn.',
    'You can add one or more locations and their local time to be displayed in the Clock. To add a location:': 'Du kan lägga till en eller flera platser och visa lokal tid för dem i Klocka. Så här lägger du till en plats:',
    'Press <guilabel>Add</guilabel>': 'Klicka på <guilabel>Lägg till</guilabel>',
    'Type the city, region or country name and as you type a list of options will appear in a drop down box. Select a match from the pop-up and the <guilabel>Timezone</guilabel>, <guilabel>Latitude</guilabel>, and <guilabel>Longitude</guilabel> entries will be automatically filled in.': 'Skriv namnet på en stad, region eller ett land. Medan du skriver visas en lista med förslag. Välj ett av dem så fylls fälten <guilabel>Tidszon</guilabel>, <guilabel>Latitud</guilabel> och <guilabel>Longitud</guilabel> i automatiskt.',
    'You can display the Temperature unit in one of the following options from the drop down box:': 'Välj temperaturenhet i listrutan:',
    'You can display the Speed unit in one of the following options from the drop down box:': 'Välj hastighetsenhet i listrutan:',
    'Feedback': 'Synpunkter',
}

# Use the reviewed GNOME Panel TM entries for the standard GFDL legal clauses,
# after checking that the source wording and DocBook tags match this catalog.
for entry in source_po:
    if entry.msgid.startswith('Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free DocumentationLicense'):
        if '<_:ulink-1/>' in entry.msgid:
            changes[entry.msgid] = 'Du får kopiera, distribuera och/eller ändra det här dokumentet enligt villkoren i GNU Free Documentation License (GFDL), version 1.1 eller senare, publicerad av Free Software Foundation, utan oföränderliga avsnitt, framsidestexter eller baksidestexter. En kopia av GFDL finns på den här <_:ulink-1/> eller i filen COPYING-DOCS som medföljer handboken.'
        else:
            changes[entry.msgid] = 'Du får kopiera, distribuera och/eller ändra det här dokumentet enligt villkoren i GNU Free Documentation License (GFDL), version 1.1 eller senare, publicerad av Free Software Foundation, utan oföränderliga avsnitt, framsidestexter eller baksidestexter. En kopia av GFDL finns på den här <ulink url="help:fdl" type="help">länken</ulink> eller i filen COPYING-DOCS som medföljer handboken.'
    elif entry.msgid.startswith('DOCUMENT IS PROVIDED ON AN "AS IS" BASIS, WITHOUT WARRANTY OF ANY KIND'):
        changes[entry.msgid] = 'DOKUMENTET TILLHANDAHÅLLS I ”BEFINTLIGT SKICK”, UTAN NÅGON SOM HELST GARANTI, UTTRYCKLIG ELLER UNDERFÖRSTÅDD. DETTA INKLUDERAR, UTAN BEGRÄNSNING, GARANTIER OM ATT DOKUMENTET ELLER EN ÄNDRAD VERSION AV DET ÄR FELFRI, AV SÄLJBAR KVALITET, LÄMPLIG FÖR ETT VISST ÄNDAMÅL ELLER INTE GÖR INTRÅNG I NÅGONS RÄTTIGHETER. DU BÄR HELA RISKEN FÖR DOKUMENTETS ELLER EN ÄNDRAD VERSIONS KVALITET, KORREKTHET OCH FUNKTION. OM ETT DOKUMENT ELLER EN ÄNDRAD VERSION VISAR SIG HA NÅGON BRIST SKA DU (INTE DEN URSPRUNGLIGA SKRIBENTEN, FÖRFATTAREN ELLER NÅGON MEDARBETARE) STÅ FÖR ALLA KOSTNADER FÖR NÖDVÄNDIG SERVICE, REPARATION ELLER KORRIGERING. DENNA GARANTIFRISKRIVNING ÄR EN VÄSENTLIG DEL AV LICENSEN. DOKUMENTET ELLER EN ÄNDRAD VERSION FÅR ENDAST ANVÄNDAS I ENLIGHET MED DENNA FRISKRIVNING; OCH'
    elif entry.msgid.startswith('UNDER NO CIRCUMSTANCES AND UNDER NO LEGAL THEORY, WHETHER IN TORT'):
        changes[entry.msgid] = 'UNDER INGA OMSTÄNDIGHETER OCH OAVSETT RÄTTSLIG GRUND, VARE SIG DET GÄLLER UTOMOBLIGATORISKT SKADESTÅND (INKLUSIVE VÅRDSLÖSHET), AVTAL ELLER ANNAT, SKA FÖRFATTAREN, DEN URSPRUNGLIGA SKRIBENTEN, VARJE MEDARBETARE ELLER DISTRIBUTÖR AV DOKUMENTET ELLER EN ÄNDRAD VERSION AV DET, ELLER LEVERANTÖR TILL NÅGON AV DESSA PARTER, INTE ANSVARA GENTEMOT NÅGON FÖR DIREKTA, INDIREKTA, SÄRSKILDA, TILLFÄLLIGA ELLER FÖLJDRELATERADE SKADOR AV NÅGOT SLAG. DETTA GÄLLER BLAND ANNAT FÖRLUST AV GOODWILL, ARBETSAVBROTT, DATORFEL ELLER FUNKTIONSSTÖRNINGAR OCH ALLA ANDRA SKADOR ELLER FÖRLUSTER SOM UPPSTÅR TILL FÖLJD AV ELLER HAR SAMBAND MED ANVÄNDNINGEN AV DOKUMENTET ELLER ÄNDRADE VERSIONER AV DET, ÄVEN OM PARTEN HAR INFORMERATS OM RISKEN FÖR SÅDANA SKADOR.'
    elif entry.msgid.startswith('DOCUMENT AND MODIFIED VERSIONS OF THE DOCUMENT ARE PROVIDED UNDER THE TERMS'):
        changes[entry.msgid] = 'DOKUMENTET OCH MODIFIERADE VERSIONER AV DOKUMENTET TILLHANDAHÅLLS ENLIGT VILLKOREN I GNU FREE DOCUMENTATION LICENSE OCH MED FÖRSTÅELSEN ATT: <_:orderedlist-1/>'

# Swedish month names are lowercase, including in the revision-history dates.
month_names = {'Januari': 'januari', 'Februari': 'februari', 'Mars': 'mars', 'April': 'april', 'Juni': 'juni', 'Augusti': 'augusti', 'September': 'september'}
for entry in source_po:
    if entry.msgid.startswith('<revnumber>Clock Applet Manual'):
        target = entry.msgstr
        for english, swedish in month_names.items():
            target = target.replace(f'<date>{english} ', f'<date>{swedish} ')
        if target != entry.msgstr:
            changes[entry.msgid] = target

# Preserve the original PO's comments, references, ordering and source wrapping.
parts = re.split(r'(\n{2,})', original_path.read_text(encoding='utf-8'))
entries = [e for e in source_po if not e.obsolete and e.msgid]
active_index = 0
out: list[str] = []
for part in parts:
    if part.startswith('\n') or not part.strip() or part.lstrip().startswith('#~'):
        out.append(part)
        continue
    if not re.search(r'^msgid\s+', part, re.M) or 'Project-Id-Version:' in part:
        part = re.sub(r'("PO-Revision-Date: ).*?(\\n")', r'\g<1>2026-12-04 23:00+0100\2', part)
        part = re.sub(r'("Last-Translator: ).*?(\\n")', r'\g<1>Daniel Nylander <gnome@danielnylander.se>\\n"', part)
        out.append(part)
        continue
    entry = entries[active_index]
    active_index += 1
    target = changes.get(entry.msgid, entry.msgstr)
    if target and target != entry.msgstr:
        replacement = 'msgstr ' + json.dumps(target, ensure_ascii=False)
        pattern = r'^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*'
        if not re.search(pattern, part, re.M):
            raise RuntimeError(f'msgstr missing at entry {active_index}: {entry.msgid!r}')
        part = re.sub(pattern, lambda _match: replacement, part, count=1, flags=re.M)
    out.append(part)
if active_index != len(entries):
    raise RuntimeError(f'entry mismatch: {active_index} != {len(entries)}')
reviewed_path.write_text(''.join(out), encoding='utf-8')
reviewed_po = polib.pofile(str(reviewed_path))
reviewed_entries = [e for e in reviewed_po if not e.obsolete and e.msgid]
if len(reviewed_entries) != len(entries):
    raise RuntimeError('active entry count changed')
for old, new in zip(entries, reviewed_entries):
    expected = changes.get(old.msgid, old.msgstr)
    if new.msgstr != expected:
        raise RuntimeError(f'translation verification failed: {old.msgid!r}')

changed = 0
with audit_path.open('w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['rad', 'kontext', 'engelsk källsträng', 'ursprunglig svenska', 'granskad svenska', 'utfall', 'granskningsnotering'])
    for i, (old, new) in enumerate(zip(entries, reviewed_entries), 1):
        was_changed = old.msgstr != new.msgstr
        changed += was_changed
        if old.msgid == 'translator-credits':
            reason = 'Attributionsmetadata kontrollerad; behållen oförändrad, eftersom posterna anger tidigare översättare.'
        elif was_changed:
            reason = 'Korrigerad efter kontroll mot källtext, DocBook-kontext och GNOME:s svenska TM; markup och identifierare bevarade.'
        else:
            reason = 'Kontrollerad mot källtext, aktuell DocBook-kontext och TM; betydelse, svenska och markup godkända utan ändring.'
        w.writerow([i, old.msgctxt, old.msgid, old.msgstr, new.msgstr, 'ändrad' if was_changed else 'oförändrad', reason])

print(f'active_entries={len(entries)} changed_entries={changed} reviewed={reviewed_path}')
