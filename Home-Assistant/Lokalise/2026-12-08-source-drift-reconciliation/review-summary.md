# Home Assistant Core – avstämning av källdrift

Datum: 2026-12-08

Femton befintliga svenska strängar som hade källdrift kontrollerades via Lokalise API mot aktuell HA Core-revision `c59afd2716e0e0db8f0239afd2b58efa0409a811`. Deras befintliga svenska måltexter är fortfarande kompletta och språkligt rimliga; inga svenska API-ändringar behövdes i denna avstämning. Samtliga 15 aktuella engelska källtexter synkades till HA-TMX med key ID, translation ID, aktuell revision och status `reconciled-current-source`.

Ändringshistoriken för 13 rader styrker deras svenska mål i sak. Lyric- och Telegram-källorna saknade exakta historikträffar i den lokala checkouten; de svenska målen bevarar nödvändiga platshållare. Telegrams källtext innehåller litteralt `\\n` medan måltexten har riktig radbrytning, vilket följer visad sammansättning.

Inga tomma svenska mål eller platshållaravvikelser hittades bland de 15 raderna. Readback och fullständiga ID:n finns i `readback.json`.
