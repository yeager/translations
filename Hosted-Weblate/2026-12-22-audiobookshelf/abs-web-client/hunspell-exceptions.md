# Hunspell exceptions reviewed

Checked with the installed `sv_SE` Hunspell dictionary. The following unknowns are intentional technical tokens, product names, runtime values, or Swedish compounds:

- Product/service names and media formats: Audiobookshelf, Apprise, Audible, Chromecast, Discord, ASIN, EPUB, M4B, OPML, ZIP, NFS, CORS, OIDC, JWKS, SSO, STARTTLS, URI, SDK, NFS, and `nodemailer.com`.
- Runtime and protocol values kept verbatim: `abs`, `admin`, `groups`, `guest`, `root`, `user`, `false`, ICU `count`/`one`/`other`, and time formats `h:mma`/`HH:mm`.
- Swedish compounds or inflections not in this dictionary build: aviseringskön, bokhyllsvy, CORS-ursprung, EPUB-filer, Hämtningskö, M4B-fil/format/omkodning, mappbevakning, metadatatagg, objektmetadata, Poddavsnittskö, Släppzon, URI:er, and ZIP-arkiv.
- `-talet`, `128k`, `am`, and punctuation forms are a decade suffix, a bitrate example, a time suffix, and Hunspell tokenization artifacts.

No unexplained spelling errors remain. `hunspell-sv` is not installed as a standalone command; the installed `hunspell -d sv_SE -l` dictionary was used.
