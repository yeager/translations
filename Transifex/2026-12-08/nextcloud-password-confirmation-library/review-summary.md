# Nextcloud password confirmation library – svenskgranskning

- Radgranskade alla 8 strängar i API-kontekst. Alla befintliga översättningar behölls.
- `swedish-foss-terminology` bekräftade `Autentisering krävs` (0,971), `Bekräfta` och `Lösenord` (1,0). `sv-lang` gav 10/10 naturlighet och Hunspell hittade inga stavfel.
- API-avläsning bekräftade alla 8 översättningar oförändrade. Försök att sätta `reviewed=true` returnerade HTTP 403, så serverflaggorna förblir olästa/ej markerade. Inga fler statusförsök gjordes.
