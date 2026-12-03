# Hunspell-undantag – Geary main/po

Kontrollerad med Hunspell-SV (`sv_SE`). Okända ord granskades mot källkod och svensk katalog; de finns listade i `hunspell-unknown.txt`.

- Produktnamn, personnamn, juridiska namn och konton: Geary, GMail, Outlook.com, Unity, Software Freedom Conservancy, Bcc/Cc.
- Protokoll, bibliotek, format och inställningsvärden: IMAP, SMTP, TLS, StartTLS, OAuth2, POSIX-lokaler, GLib, GTK, WebKitGTK, HTML, MIME, samt de engelska enum-värdena `exact`, `conservative` och `horizon` som visas som kodvärden.
- Svenska tekniska sammansättningar: MIME-typen, SMTP-inloggningsuppgifter, IMAP-nätverksaktivitet, IMAP-nätverksdata, avserialisering, null-listan, mappsynkronisering, meddelandemenyaviseringar, konversationsvyn och webbvy(er).
- Acceleratormarkörer delar upp ord som `Ö_ppna`, `Ä_mne` och `Å_ngra`; Hunspell flaggar då rester som `ppna`, `mne` och `ngra`. `Sva`, `ra`, `e-po`, `erif`, `osätt`, `Åsid`, `ov`, `dh`, `iktigt` och `stkortkommandon` är tokeniseringsfragment i sammansättningar eller ord med bindestreck, inte separata felstavade ord.
- `smtp.exempel.se` och `exempel.se` är avsiktligt lokaliserade exempeladresser enligt projektets instruktioner.

Alla 65 flaggade poster bedömdes; inga kvarvarande stavfel hittades.
