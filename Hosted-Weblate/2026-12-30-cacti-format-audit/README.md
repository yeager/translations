# Cacti – kontroll av printf-argument

32 sparade komponentkataloger granskades. Bland 22 431 aktiva, icke-fuzzy poster hade 2 170 formatargument. 380 pluralmål kontrollerades. Inga avvikelser i argumentposition eller konverteringstyp hittades av kontrollen.

Kontrollen använder ett reguljärt uttryck för vanliga PHP/printf-format och ignorerar %% samt procenttal i löptext. Den bevisar inte att varje formatsträng kan köras i PHP och kontrollerar inte översättningens betydelse. Saknade måltexter kontrolleras inte av argumentjämförelsen.

check.py läser de lokalt sparade PO-filerna i cacti-sv/remote-after. Weblates aktuella kataloger ingår inte i resultatet.
