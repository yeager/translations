# Stavningsundantag – Wiki.js batch 7

`hunspell -d sv_SE -l`-flaggorna gäller tekniska DNS-/e-postautentiseringsvärden, standardnamn, API-värden, platshållare och godtagbara svenska facktermer/sammansättningar. De har granskats:

- Protokoll och format: `SPF`, `DMARC`, `DKIM`, `DNSKEY`, `DS`, `TXT`, `DNS`, `Base64`, `mailto:`.
- Standarder och registret: `IANA`, `RFC 7489`, `RFC 7208`, `RFC 8624`, `SHA-1`, `SHA-256`, `SHA-384`.
- DNSSEC-nyckelvärden: `SEP`, `KSK`, `ZSK`.
- Oförändrade värden från SPF/DMARC-syntaxen: `v=spf1`, `v=DMARC1`, `p`, `none`, `all`, `redirect`, `exp`, `ptr`, `rua`, `0`, `1`, `d`, `s`.
- Svenska fackord och sammansättningar: `DKIM-domänmatchning`, `SPF-domänmatchning`, `DMARC-post`, `DNSKEY-postdata`, `DNSKEY-post`, `hashningstyp`, `nyckeltagg`, `zonnyckelflaggan`, `rua-adress`.
- Platshållare bevarade exakt: `{term}`, `{limit}`, `{type}`, `{name}`.
