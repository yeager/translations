# F-Droid – ombaserat aktiveringsförslag

[MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) var öppen som utkast och låg två commits efter master vid kontrollen. GitLab angav att fast-forward kräver ombasering. Källgrenens konfiguration jämfördes med master vid 5cc8983551e091e5770270d0f1f92905c325dfef.

enable-swedish.patch lägger till sv i språklistan utan att ändra övriga inställningar. Konfigurationen blir identisk med MR-grenens konfiguration. Patchen applicerades med git apply och YAML kontrollerades. En lokal commit med master som förälder finns i commit.txt.

## Publicering

Ett pushförsök med force-with-lease nekades eftersom GitLab saknar tillgänglig lokal autentisering. Webbläsarsessionen var utloggad. MR:n har därför inte uppdaterats. Utkastet bör vara kvar tills de svenska webbplatskomponenterna kan hanteras i projektets officiella Weblate-flöde. Den lokala patchen bekräftar ingen driftsättning.
