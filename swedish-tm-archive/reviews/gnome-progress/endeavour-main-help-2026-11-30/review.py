import polib
from pathlib import Path
p=Path(__file__).parent/'latest.sv.po'
po=polib.pofile(str(p), encoding='utf-8')
updates={
'Endeavour is a simple app, with that you can create, process and manage your tasks, to raise your productivity. Also you can synchronize your tasks through your online accounts, so you can check them on all your devices.':'Endeavour är ett enkelt program där du kan skapa, bearbeta och hantera uppgifter för att bli mer produktiv. Du kan också synkronisera uppgifterna via dina konton på nätet och komma åt dem på alla dina enheter.',
'A simple to-do app for GNOME.':'Ett enkelt program för att hantera uppgifter i GNOME.',
'Contributing and getting support':'Bidra och få hjälp',
'Expand the task by clicking on it in the list.':'Visa uppgiften genom att klicka på den i listan.',
'Write something in the textfield labeled with <gui style="button">Notes</gui>.':'Skriv något i textfältet <gui style="button">Anteckningar</gui>.',
'You can edit this later whenever you want.':'Du kan ändra anteckningen när du vill.',
'Navigate to your task list.':'Gå till uppgiftslistan.',
'Open the menu (<_:media-1/>) on the right side of the headerbar.':'Öppna menyn (<_:media-1/>) till höger i rubrikraden.',
'You can access your archived task lists through the <gui>Archived</gui> category in the utility pane.':'Du hittar arkiverade uppgiftslistor i kategorin <gui>Arkiverade</gui> i sidopanelen.',
'From there you can unarchive them:':'Där kan du återställa uppgiftslistorna från arkivet:',
'The <gui style="button">Unarchive</gui> button moves your task list again to all others.':'Knappen <gui style="button">Återställ från arkiv</gui> flyttar tillbaka uppgiftslistan till de övriga.',
'Choose one of the given colors by clicking on them.':'Välj en av färgerna genom att klicka på den.',
'Click on the button labeled with <gui style="button">Today</gui>, <gui style="button">Tomorrow</gui> or with the arrow icon to assign another date.':'Klicka på knappen <gui style="button">I dag</gui> eller <gui style="button">I morgon</gui>, eller på pilikonen om du vill välja ett annat datum.',
'To delete the date, click on the button with the arrow icon and then on <gui style="button">None</gui>.':'Ta bort datumet genom att klicka på knappen med pilikonen och sedan på <gui style="button">Inget</gui>.',
'There are multiple ways of helping to improve Endeavour:':'Det finns flera sätt att hjälpa till att förbättra Endeavour:',
'Correct issues or implement new features':'Rätta fel eller utveckla nya funktioner',
'For filing an issue go to the <link href="https://gitlab.gnome.org/World/Endeavour/issues">issuetracker</link>.':'Rapportera fel i <link href="https://gitlab.gnome.org/World/Endeavour/issues">felrapporteringssystemet</link>.',
'And for contributing code or translations go to the <link href="https://welcome.gnome.org/">welcome guide</link>.':'Om du vill bidra med kod eller översättningar kan du läsa <link href="https://welcome.gnome.org/">välkomstguiden</link>.',
'Click on the <gui style="button">New List</gui> button in the headerbar.':'Klicka på knappen <gui style="button">Ny lista</gui> i rubrikraden.',
'Then hit <keyseq><key>Enter</key></keyseq> or click on <gui style="button">Create List</gui>.':'Tryck på <keyseq><key>Retur</key></keyseq> eller klicka på <gui style="button">Skapa lista</gui>.',
'Now you can access your list through the entries in the utility pane.':'Nu hittar du listan bland posterna i sidopanelen.',
'Type the title of the new task in the textfield labeled with <gui style="button">New Task</gui> next to + .':'Skriv in den nya uppgiftens titel i textfältet <gui style="button">Ny uppgift</gui> bredvid +.',
'Then hit <keyseq><key>Enter</key></keyseq> or click on + to save it.':'Tryck på <keyseq><key>Retur</key></keyseq> eller klicka på + för att spara uppgiften.',
'Note that you can always undo deleting a task if you change your mind. Click <gui style="button">Undo</gui> on the pop-up notification that appears. But when the popup disappears, you cannot recover it anymore.':'Om du ångrar dig kan du återställa en borttagen uppgift. Klicka på <gui style="button">Ångra</gui> i aviseringen som visas. När aviseringen har försvunnit går det inte längre att återställa uppgiften.',
'When you want to delete the task, expand the task by clicking on it in the list and then click on <gui style="button">Delete</gui>.':'Om du vill ta bort uppgiften visar du den genom att klicka på den i listan och klickar sedan på <gui style="button">Ta bort</gui>.',
'Note that you can always undo deleting a task list if you change your mind. Click <gui style="button">Undo</gui> on the pop-up notification that appears. But when the popup disappears, you cannot recover it anymore.':'Om du ångrar dig kan du återställa en borttagen uppgiftslista. Klicka på <gui style="button">Ångra</gui> i aviseringen som visas. När aviseringen har försvunnit går det inte längre att återställa listan.',
'Click on the empty field on the left side of the task in the list, to give it a check. Then it disappears from <gui>Inbox</gui>, and similar categories. When the task was in a task list, you can still find it there and remove the check to make it again not executed.':'Markera rutan till vänster om uppgiften i listan. Då försvinner den från <gui>Inkorg</gui> och liknande kategorier. Om uppgiften finns i en uppgiftslista ligger den kvar där. Avmarkera rutan om du vill markera uppgiften som ej utförd.',
'Sometimes you have tasks with a very high priority or want to find them easier in a long list. In that case you can give tasks a star.':'Du kanske vill prioritera vissa uppgifter eller lättare hitta dem i en lång lista. Då kan du stjärnmärka dem.',
'Click on the small star on the right side of the task in the list to toggle its state. When it is filled you have starred it.':'Klicka på den lilla stjärnan till höger om uppgiften i listan för att markera eller avmarkera den. När stjärnan är ifylld är uppgiften stjärnmärkt.',
'The user interface of Endeavour is composed of the utility pane on the left and the tasks in lists on the right. You can let you show your tasks in different modes. They can be selected through the utility pane.':'Användargränssnittet i Endeavour består av en sidopanel till vänster och uppgiftslistor till höger. I sidopanelen väljer du hur uppgifterna ska visas.',
'<gui>Today</gui> all tasks with the date of today and <gui>Next 7 Days</gui> all tasks assigned to one of the next seven days.':'<gui>I dag</gui> visar uppgifter med dagens datum och <gui>De närmaste 7 dagarna</gui> visar uppgifter som är planerade till någon av de kommande sju dagarna.',
'<gui>All</gui> shows all tasks in a chronological order and <gui>Archived</gui> archived task lists. At last there are also your custom task lists':'<gui>Alla</gui> visar uppgifterna i kronologisk ordning och <gui>Arkiverade</gui> visar arkiverade uppgiftslistor. Sist visas dina egna uppgiftslistor.',
'Go to the title of the task in the list, the cursor should change then.':'För muspekaren över uppgiftens titel i listan. Markören ändras.',
'When you have questions, ask them on <link href="https://discourse.gnome.org/tag/todo">gnome discourse</link>.':'Om du har frågor kan du ställa dem på <link href="https://discourse.gnome.org/tag/todo">GNOME Discourse</link>.',
'You can also get in conversation with the developers of Endeavour by joining the <link href="https://gnome.element.io/#/room/#gnome-todo:gnome.org">matrix channel</link>.':'Du kan också prata med utvecklarna bakom Endeavour genom att gå med i <link href="https://gnome.element.io/#/room/#gnome-todo:gnome.org">Matrix-kanalen</link>.',
'Click on the dark or light circle, and the theme switches to it.':'Klicka på den mörka eller ljusa cirkeln för att byta tema.',
'Managing tasks is very personal. Therefore Endeavour only ships with a default Workflow that can be altered to the needs of the user.':'Hur man hanterar uppgifter är personligt. Därför levereras Endeavour med ett standardarbetsflöde som du kan anpassa efter dina behov.',
'Tasks follow a lifecycle that consists of 3 phases:':'Uppgifter genomgår en livscykel som består av tre faser:',
'Each phase changes the state of the task, starting from the uncaptured state, leading up to the task completion.':'Varje fas ändrar uppgiftens tillstånd: från att den inte har fångats upp till att den är slutförd.',
'1. Capturing':'1. Registrering',
'Capturing a task is the act of storing the task in a permanent storage - your hard drive.':'Att registrera en uppgift innebär att spara den permanent på hårddisken.',
'Captured tasks go to the inbox, which is the list of unprocessed tasks.':'Registrerade uppgifter hamnar i inkorgen, som innehåller de uppgifter som ännu inte har bearbetats.',
'Processing a task consists of moving it to an appropriate task list, or doing it right away if it\'s a trivial task, or even throwing it in the wastebasket if you don\'t plan on doing it.':'När du bearbetar en uppgift flyttar du den till en lämplig uppgiftslista, utför den direkt om den är enkel eller slänger den i papperskorgen om du inte tänker göra den.',
'Optionally, adding more description, setting an end date, and marking it as important are done in this step.':'I det här steget kan du också lägga till en beskrivning, ange ett förfallodatum och markera uppgiften som viktig.',
'3. Executing':'3. Utföra',
'Executing a task is what leads the task to its conclusion.':'När du utför uppgiften blir den slutförd.',
'Then the <gui style=\"button\">Delete</gui> button deletes your task list.':'Knappen <gui style=\"button\">Ta bort</gui> raderar uppgiftslistan.',
'<gui>All</gui> shows all tasks in a chronological order and <gui>Archived</gui> archived task lists. At last there are also your custom task lists':'<gui>Alla</gui> visar uppgifterna i kronologisk ordning och <gui>Arkiverade</gui> visar arkiverade uppgiftslistor. Sist visas dina egna uppgiftslistor',
}
seen=set()
for m in po:
 if m.msgid in updates:
  m.msgstr=updates[m.msgid]; seen.add(m.msgid)
missing=set(updates)-seen
if missing: raise SystemExit('Missing entries: '+repr(missing))
po.metadata['PO-Revision-Date']='2026-11-30 00:00+0000'
po.metadata['Last-Translator']='Daniel Nylander <gnome@danielnylander.se>'
po.save(str(Path(__file__).parent/'reviewed.sv.po'))
print('changed',len(updates))
