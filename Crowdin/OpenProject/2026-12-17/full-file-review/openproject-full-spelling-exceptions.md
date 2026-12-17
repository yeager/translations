# Stavningsflaggor i helfilsgranskningen

`hunspell-sv` läste den granskade PO-filen utan körfel. Verktyget flaggade 894 ordträffar (485 unika efter den senaste rättningen). Flaggorna är manuellt bedömda och ska inte tolkas som 485 stavfel.

Godtagna grupper:

- Produkt- och projektnamn: OpenProject, Jira, Nextcloud, ClamAV och ImageMagick.
- Protokoll, standarder och tekniska format: LDAP, OAuth2, SCIM, SSO, CORS, VAPID, MIME, iCalendar, TTF, PNG, CSV, APIv3 och MCP.
- Kodidentifierare och värden som måste behållas: `createdAt`, `author`, `projectValue`, `targetVersions`, `uid`, `ou`, `state`, `null`, `client`, `owner` och `Doorkeeper.configure.resource`.
- Svenska sammansättningar och böjningar: exempelvis `arbetspaketsvyer`, `arbetspaketsstatus`, `värdnamnsinställningen`, `inloggningsbegäranden`, `LDAP-synkronisering` och `OAuth2-auktoriseringsservern`.
- Källnära exempel eller engelska tekniska värden som visas oförändrade i gränssnittet.

Tydliga språkfel rättades innan uppladdning. Exempel: `Escapa` och `oescapade` ersattes med naturlig svensk text om att skydda kalkylbladsformler och lämna cellvärden oförändrade. Nya stavningsflaggor från Crowdin API bedömdes mot strängarnas källtext och sammanhang; produktnamn, API-värden och korrekta sammansättningar lämnades kvar.
