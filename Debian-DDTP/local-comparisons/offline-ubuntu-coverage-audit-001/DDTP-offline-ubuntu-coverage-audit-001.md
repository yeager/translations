# Ubuntu-kandidaters täckning i offlinegranskningen

Skrivskyddad ögonblicksbild för signerad Debian-utgåva `aa30677b74fcabf37802a6be16bacf22febfac56755198cbb15d48648d5f2c7a`. Skriptet verifierar Ubuntu-cachefilens SHA-256 mot manifestet och den aktuella signerade releasefilen, och följer de relevanta grindarna i `ddtp_offline_review.prepare` för Ubuntu-rader. JSON-filen innehåller tidpunkt, antal och exempel.

| Första utfall | Antal |
| --- | ---: |
| Redan använd källa eller alias | 8 631 |
| Källtext med listmarkörer | 2 065 |
| Känsligt innehåll för separat granskning | 90 |
| Riskuttryck | 53 |
| Rådgivande triage | 446 |
| Strukturproblem | 24 |
| Passerar grindarna | 19 838 |
| **Totalt** | **31 147** |

De 31 147 raderna avser 31 107 paket. Endast 4 142 exakta paket/källhash finns redan bland jobbnycklarna; 27 005 saknas ännu där. Detta är inte i sig förlorade kandidater: förberedelsen hämtar högst 50 paket per körning och väljer bland flera källor. 19 838 passerade Ubuntu-grindarna vid denna ögonblicksbild (19 832 unika paket), men de behöver fortsatt femverktygs-QA, semantisk och separat granskning samt live-källkontroll före någon insändning.

Kön hade 17 613 jobb: 7 332 `model_pending`, 1 290 `qa_pending` och 5 104 `superseded` vid mätningen. `prepare` och `qa` har gränsen 50 var; modellsteget har gränsen 6. Därför är inte 50-gränsen den aktuella flaskhalsen för färdiga semantiska jämförelser. Att höja den utan större granskningskapacitet skulle främst öka väntande kö.

Listspärren behålls. Ubuntu-exporten kan platta ut Debians punktlistor: exempelvis blir flera `libflac14`-punkter en sammanhängande svensk rad. En automatisk passage skulle kunna publicera läsbarhets- eller innehållsfel. Källhash, omfångsspärrar och signerad källkontroll har inte försvagats.

Kör igen: `python3 ddtp_audit_offline_ubuntu_coverage.py --output DDTP-offline-ubuntu-coverage-audit-001.json`. Mätningen är en rörlig kö-ögonblicksbild och ingen attest av översättningarna eller publiceringsstatus.
