# Hunspell-SV: manuellt granskade flaggningar — krb5-auth-dialog main/po

Svensk ordlista `sv_SE` kördes mot katalogens översättningar. Flaggningarna kontrollerades manuellt. Inga vanliga stavfel återstår.

| Flaggningar | Bedömning |
|---|---|
| `ASN.1`, `EOC`, `GSSAPI`, `IAKERB`, `KDC`, `KDF`, `Kerberos`, `Krb5`, `OID`, `PKINIT`, `RPC`, `TGT`, `UID`, `X.509`, `DES`, `FAST`, `SAM`, `KCM` | Protokoll, kryptografiska format, autentiseringstjänster och etablerade Kerberos-/biblioteksnamn. |
| `ccache`, `rcache`, `padata`, `getaddrinfo`, `gmtime`, `sendauth`, `obtain_sam_padata`, `user2user`, `hw-authent` | Bevarade Kerberos-/C API-termer och identifierare; källkoden använder dem som protokollvärden, funktionsnamn eller flaggor. |
| `krb5_address`, `krb5_context`, `krb5_creds`, `krb5_keytab_entry` och övriga `krb5_*`-former | Exakta C-struktur- och fältnamn i Kerberos felmeddelanden. De ska inte översättas. Hunspell delar upp identifierarna i engelska fragment som `address`, `context`, `creds`, `keytab`, `entry`, `response`, `safe`, `transited` och `pwd`. |
| `Kerberos-principal`, `Kerberos-sfär`, `biljettutfärdarbiljett`, `återspelningscache`, `förautentiseringsuppgifter`, `nyckeltabellnamn`, `nyckelringsankarnamn`, `insticksmodulnamnet` | Korrekt svenska facktermer eller sammansättningar; ordlistan saknar flera Kerberos-termer. |
| `Proxybar`, `proxybara`, `Vidarebefordringsbar`, `vidarebefordringsbara`, `Vbf` | Kerberos-biljettflaggor och kort kolumnförkortning. Källkoden kommenterar `Fwd` som förkortning av *forwardable*; svensk kolumntext är `Vbf`. |
| `.2d`, `.2dh` | Delar av printf-formatet `%.2d:%.2dh`; platshållarna är bevarade exakt. |
| `Tolknings-`, `Värd-`, `ningar`, `ppna`, `vsluta`, `vbryt` | Orddelar som Hunspell flaggar när den delar sammansättningar eller GTK-acceleratorer vid understreck, bland annat `Ö_ppna`, `A_vsluta`, `A_vbryt` och `Inställ_ningar`. |

Se `hunspell-input.txt` och `hunspell-unknown.txt` för exakt ordlisteunderlag och råa flaggningar.
