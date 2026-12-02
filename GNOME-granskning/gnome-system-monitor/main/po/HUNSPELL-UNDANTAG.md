# Hunspell-SV: manuellt granskade flaggningar

Ordlistan `sv_SE` flaggade följande. Samtliga kontrollerades i sammanhanget; inget vanligt svenskt stavfel återstår.

| Flaggning | Bedömning |
|---|---|
| `autofs`, `procfs`, `SELinux`, `IEC`, `FD`, `TRUE` | Fil- och kärntermer, säkerhetsprodukt, enhetssystem, filbeskrivare respektive schema-/konfigurationsvärde. |
| `Irix-läge`, `Bézierkurvor`, `Inod`, `kill-signal` | Produkt-/algoritmterm, svensk teknisk term och signalnamn. |
| `Filsystemsvy`, `Processlistvy`, `processvyn`, `diskvyn`, `ytdiagram`, `IEC-enheter`, `GNU-processoraffinitetsfel` | Korrekt böjda eller sammansatta svenska facktermer. |
| `Oavbrytbar`, `nice-värde`, `tim` | Processstatus, schemaläggningsvärde och svensk tidsförkortning; `tim`, `min` och `sek` böjs inte efter antal. |
| `minnes-`, `nätverks-`, `processor-` | Avsiktliga förleder före efterföljande sammansättningsled. |
| `Ak`, `tiva`, `ppna`, `cesser`, `vsluta`, `ycket`, `ud` | Fragment som ordlistan ser när den delar ord kring GTK-acceleratorn `_` eller formatsträngar; fullständiga gränssnittstexter är korrekta (exempelvis `Ak_tiva`, `Ö_ppna`, `pro_cesser`). |
| `.0f`, `.1f`, `02u`, `02uh` | Delar av printf-formatsträngar som inte är ord. |
| `nice-värde.` | Korrekt term följd av meningspunkt; flaggningen orsakas av interpunktionen. |

Hunspell-input och den råa, unika flaggningslistan finns i `hunspell-input.txt` och `hunspell-unknown.txt`.
