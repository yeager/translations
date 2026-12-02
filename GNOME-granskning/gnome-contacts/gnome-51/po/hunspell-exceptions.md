# Hunspell-undantag för GNOME Kontakter

`hunspell-sv` kördes mot alla översatta strängar. Acceleratorunderstrykningar, markup och formatplatshållare togs bort före stavningskontrollen. Följande 27 okända tokens är granskade och avsiktliga:

- **Varumärken, tjänster och protokoll**: AOL, Gadu-Gadu, Groupwise, ICQ, ISDN, Jabber, Livejournal, MXit, MySpace, Napster, Ovi, QQ, Sametime, SILC, `sip`, Tencent, Trepia, Zephyr, TTY. Flera förekommer i oförändrade produktnamn, exempelvis AOL Instant Messenger, Windows Live Messenger, IBM Lotus Sametime och Tencent QQ.
- **Juridisk förkortning**: Inc. i upphovsrättstext.
- **Standard och filnamn**: `vCard-filer` och det oförändrade standardfilnamnet `contacts.vcf`.
- **Tekniskt booleskt värde**: `true`, som är GSettings-värdet och visas med svensk förklaring i den omgivande texten.
- **Svenska sammansättningar**: `Inställningsvyn`, `Redigeringsvyn`.

Inget av dessa ord ändrades enbart för att tysta stavningskontrollen.
