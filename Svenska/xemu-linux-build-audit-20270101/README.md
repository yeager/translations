# xemu – Linux-byggverifiering

Den exakta revisionen i revision.txt byggdes lokalt till qemu-system-i386 med gettext aktiverat. Den svenska MO-filen byggdes med projektets xemu-gmo-mål. Fem isolerade starter med -display help passerade.

native-gettext.py kontrollerade alla 300 svenska kataloguppslag mot den byggda MO-filen med glibcs gettext och svensk locale i fem omgångar. Resultat och konfigurationsflaggor finns i build-summary.txt.

Första konfigurationen saknade utvecklingspaket. Curl, OpenSSL, pcap och samplerate hämtades som Ubuntu-paket och extraherades till en lokal byggcache. Ett temporärt kvotfel i /tmp löstes med TMPDIR på hemfilsystemet. Pcap-huvudfilerna gjordes tillgängliga med C_INCLUDE_PATH och CPLUS_INCLUDE_PATH.

Ingen visuell granskning av fönstren, Windows- eller macOS-byggnad har utförts för denna revision.
