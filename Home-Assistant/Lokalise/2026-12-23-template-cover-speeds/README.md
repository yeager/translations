# Home Assistant – Template Cover supported speeds

Granskade två nya, aktiva nycklar mot Core upstream `baf3d84acfeaf09d37bfd7fe1a646589c7e203d3`. `strings.json` placerar fältet under Template Cover-position och koden i `cover.py` skickar valt värde till öppna/stänga/ställ in position-åtgärder. Översättningen bevarar kodvärdena `speed` och `none`.

Lokalise-förvillkor: båda exakta engelska källtexterna, tomma svenska mål och `is_unverified=true`. Inskickade översättningar lästes tillbaka separat; båda har `is_unverified=false`.

QA finns i `qa.json`; förvillkor och readback i JSON-filerna; PO-par i `reviewed.sv.po`.
