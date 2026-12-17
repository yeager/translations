# Stavningsundantag

Crowdins QA samt lokal `hunspell-sv`/`sv_SE` flaggar ord som är korrekta i den här OpenProject-komponenten:

- **Hocuspocus** är namnet på samarbetsservern. Sammansättningarna **Hocuspocus-server**, **Hocuspocus-servern** och länketiketten `hocuspocus_server_link` bevarar produktnamnet.
- **BlockNote** är namnet på redigeraren. **BlockNote-redigeraren** är en korrekt svensk sammansättning.
- **WebSocket**, **WebSocket-adressen**, **WebSocket-protokoll**, `ws://` och `wss://` är tekniska namn/protokoll. URL-värdena bevarades exakt.
- **filkategorier** är ett korrekt svenskt sammansatt ord.
- `link` i `hocuspocus_server_link` är en teknisk länkidentifierare och ska inte översättas.

QA efter uppladdning innehåller även ett tillfälligt stavningskontrollfel på string 1409856 (“service encountered an error”). Ingen översättningsändring behövs för det.
