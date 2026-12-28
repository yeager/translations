developer-checks-title = Kontroller
developer-checks-details = Detaljer
developer-checks-more-passed = { $count ->
    [one] Ytterligare { $count } godkänd
   *[other] Ytterligare { $count } godkända
}
developer-checks-all-passed = { $count ->
    [one] Alla { $count } kontroller godkändes
   *[other] Alla { $count } godkändes
}
developer-checks-of = Kontroller av { $version }
developer-fix-namespace = Styrk namnrymden som appens ID tillhör och publicera sedan igen.
developer-fix-version = Publicera en utgåva med högre versionsnummer än den senaste.
developer-fix-platforms = Ge varje fil ett namn som anger systemet, till exempel …-linux-x86_64.AppImage.
developer-fix-files = Publicera igen från samma arbetsflöde.
developer-fix-attestation = Ge publiceringsjobbet behörigheten attestations: write och publicera från arbetsflödet du anslöt.
developer-fix-listing = Fyll i det som saknas i presentationen och publicera sedan igen.
developer-fix-permissions = Om appen verkligen behöver mer åtkomst, förklara varför i versionsinformationen. Användarna får frågan innan de uppdaterar.
developer-fix-impersonation = En person kontrollerar detta under granskningen. Om namnet är ditt behöver du inte göra något.
developer-fix-licence = Lägg till en LICENSE-fil med en öppen licens eller ange licensen i presentationen.

developer-rollout-resume = Återuppta
developer-rollout-pause = Pausa
developer-rollout-resumed = Den stegvisa utrullningen har återupptagits
developer-rollout-set = Ange procentandel…
developer-rollout-everyone-button = Släpp till alla
developer-rollout-progress = Stegvis utrullning
developer-rollout-roll-back-to = Återgå till { $version }
developer-rollout-stops = Stoppar { $version } för alla
developer-rollout-roll-back = Återgå
developer-rollout-reaches = { $version } når { $percent } av användarna
developer-rollout-everyone-title = Släppa { $version } till alla?
developer-rollout-everyone-description = Alla får den nästa gång deras system söker efter uppdateringar.
developer-rollout-out = { $version } är tillgänglig för alla
developer-rollout-dialog-title = Ange stegvis utrullning
developer-rollout-dialog-description = Andelen fortsätter sedan att öka ett steg per dag om du inte pausar utrullningen.
developer-rollout-percentage = Andel användare
developer-rollout-set-to = Ange { $percent }

developer-promote-title = Erbjud { $version } på en annan kanal
developer-promote-channel = Kanal
developer-promote-offer = Erbjud
developer-promote-done = { $version } finns nu även på { $channel }
