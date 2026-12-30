# xl-Pipette PR 1 – GTK-kontroll

Den svenska katalogen från PR-huvud 3266347659ace71f297c0a675461542799e512d5 kompilerades med msgfmt och laddades av programmets egen gettext-kod. Ett isolerat Xvfb-fönster körde programmets vanliga GTK-vy med sv_SE.UTF-8.

GTK-trädet innehöll Kontrast, Bakgrund, Färg, Palett och Stäng. Fem av fem förväntade texter hittades utan felutskrifter. gui-result.json innehåller resultatet. Testet kontrollerar widgettexter och täcker inte alla dialoger eller visuell layout.

gui-check.py innehåller kontrollen. run-gui.py startar och stänger den isolerade X-servern. Testmiljön använder Python med GTK 3/PyGObject, svensk systemlokal och Xvfb med lokalt uppackade beroenden. Ingen ändring av PR:n gjordes.
