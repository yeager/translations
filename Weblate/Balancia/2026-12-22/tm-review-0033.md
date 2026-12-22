# TM and terminology review — batch 0033

Manually inspected all 24 exact matches across 13 contexts; no TM result was accepted automatically. Contextual matches retained include `Datum`, `Valuta`, `Delsumma`, `Alla`, `Avisering` and `Stäng`. In receipt rows, generic `Objekt` was rejected in favor of `Vara/Varor`; `Tjänst` was rejected for the receipt's additional service charge (`Serviceavgift`), `Tips` for gratuity (`Dricks`), and `Totalt` for the total field (`Summa`). The muted badge describes a state, so `Tystad` fits better than context-free `Tyst`.

The full FOSS TBX parsed as XML. Context-relevant glossary terms were checked: `tax` → **Moms**, `subtotal` → **Delsumma**, `item` → **Objekt** (generic; `vara` chosen for receipt context), `tip` → **Tips** (generic; `dricks` chosen for receipt context), and `notification` → **avisering**. The Weblate project glossary is empty.
