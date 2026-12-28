# Dwarf Fortress Steam – svensk granskning

Senaste verifierade utgåva 53.18, 17 december 2026 enligt [Bay 12](https://bay12games.com/dwarves/).

Projektets 41 248 strängar återlästes via API. 37494 ändringar har verifierats. Efter återställning av tre dialogposter återstår 342 tomma granskade poster. Ytterligare 830 granskade poster har källidentiska värden. Inga nya sträng-ID:n hittades. Se live-status-per-resurs.json för serverstatistik vid avstämningen.

Transifex nekar ändringar av granskade poster med HTTP 403 för tillgänglig token. Alla 1 172 återlästes och var oförändrade. Förslag och tekniska bedömningar finns i locked-review-delivery.json och locked-review-proposals.po. Förslagen har inte skickats. En språkgranskare eller administratör behöver bedöma och tillämpa dem. Tekniska nycklar måste bevaras där programmet kräver dem.

Arbetet är ofullständigt. Förslagsfilen klarar msgfmt och l10n-lint rapporterar 0 fel och 34 varningar, huvudsakligen tekniska värden och skiljetecken. Se locked-lint.json och validering-anteckningar.md.
