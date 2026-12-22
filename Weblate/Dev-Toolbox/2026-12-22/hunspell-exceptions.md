# Hunspell-undantag, Dev Toolbox Swedish

`hunspell -d sv_SE` flaggar 124 token i den granskade filen. Genomgången visar inga vanliga felstavningar. Undantagen är:

- Produkt- och projektnamn: Dev Toolbox, Vue, Svelte, Jinja, Mustache, Astro, Vento, Angular.
- Format, standarder och algoritmer: JSON, YAML/YML, XML, HTML, CSS, SQL, JavaScript/JSX/TSX, TOML, Base64, CRON, GZip, X.509, DER, DSA, EC, RSA, GOST, OID, HSL, WCAG, RFC, URI, QR, UUID, SHA, MD5, Blake3, chmod, UID och GID.
- Kodvärden och exempel som måste stå kvar: `A-Z`, `a-z`, `0-9`, datum-/tidsformat, filnamn, filändelsen `{ext}`, `camelCase`, `snake_case`, `PascalCase`, `CONSTANT_CASE`, `kebab-case`, `COBOL-CASE`, `Train-Case` och `dot.case`.
- Platshållare och dynamiska värden: `{message}`, `{error}`, `{count}`, `{ext}`, `{num}`, `{path}`, `{serial}`, `{verifier}` med flera.
- Facktermer och sammansättningar: akromatomali, akromatopsi, deuteranopi, protanopi, tritanopi, maskgenereringsfunktion, CRL-distributionspunkter, certifikatparser, validerare och minifiering.
- Avsiktliga exempelsträngar: Lorem Ipsum-ord, växlande skiftläge och ordfragment med bindestreck som bildar sammansättningar på intilliggande rader.

Ordlistan kontrollerades mot den lokala svenska FOSS-termbasen. Inga flaggor bedömdes som faktiska stavfel.
