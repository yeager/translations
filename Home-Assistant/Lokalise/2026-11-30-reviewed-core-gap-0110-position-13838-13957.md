# Home Assistant Core, batch 110: position 13838–13957

## Omfattning och verifiering

120 Lokalise-rader granskades mot Core `7c74666feee00510df9b690fd6bcbdc5cc40e700` och tidigare rapporter: 37 direkta källmatchningar, 63 referenser och 20 historiska nycklar utan aktiv källväg. Alla 20 historiska källnycklar var tidigare rapporterade; fem aktiva nycklar hade också tidigare fullnyckelgranskats.

Alla 100 aktiva värden behölls efter granskning. Inga Lokalise-texter behövde ändras. Alla 63 aliasreferenser matchar sina 21 ägare. Platshållare 120/120, tomma mål 0, pluralposter 0. `svlang skrivregler` och `svlang svengelska` gav inga fynd. Hunspell-SV kompletterades med Meddelandetagg och böjningar; 20 tester passerade, commit `545e56d`. Endast autentiseringsvärden, filformat och URL-platshållarfragment flaggas. TMX-appendverktyget som upptäcktes felaktigt i föregående bunt är fixat i commit `eb24e7ba`; 27 regressionstester passerade.

## Aktiva källnycklar

### 13838. `component::telegram_bot::services::send_photo::fields::parse_mode::name`
- Engelska: Parse mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13839. `component::telegram_bot::services::send_photo::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13840. `component::telegram_bot::services::send_photo::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13845. `component::telegram_bot::services::send_photo::fields::url::description`
- Engelska: Remote path to an image.
- Befintlig svenska: Fjärrsökväg till en bild.
- Granskad svenska: Fjärrsökväg till en bild.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13846. `component::telegram_bot::services::send_photo::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13847. `component::telegram_bot::services::send_photo::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13848. `component::telegram_bot::services::send_photo::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13849. `component::telegram_bot::services::send_photo::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13850. `component::telegram_bot::services::send_photo::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13851. `component::telegram_bot::services::send_photo::name`
- Engelska: Send photo
- Befintlig svenska: Skicka bild
- Granskad svenska: Skicka bild
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13852. `component::telegram_bot::services::send_poll::description`
- Engelska: Sends a poll.
- Befintlig svenska: Skickar en omröstning.
- Granskad svenska: Skickar en omröstning.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13853. `component::telegram_bot::services::send_poll::fields::allows_multiple_answers::description`
- Engelska: If the poll allows multiple answers.
- Befintlig svenska: Om omröstningen tillåter flera svar.
- Granskad svenska: Om omröstningen tillåter flera svar.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13854. `component::telegram_bot::services::send_poll::fields::allows_multiple_answers::name`
- Engelska: Allow multiple answers
- Befintlig svenska: Tillåt flera svar
- Granskad svenska: Tillåt flera svar
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13855. `component::telegram_bot::services::send_poll::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13856. `component::telegram_bot::services::send_poll::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13857. `component::telegram_bot::services::send_poll::fields::is_anonymous::description`
- Engelska: If the poll needs to be anonymous. This is the default.
- Befintlig svenska: Om omröstningen behöver vara anonym. Detta är standardinställningen.
- Granskad svenska: Om omröstningen behöver vara anonym. Detta är standardinställningen.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13858. `component::telegram_bot::services::send_poll::fields::is_anonymous::name`
- Engelska: Is anonymous
- Befintlig svenska: Är anonym
- Granskad svenska: Är anonym
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13859. `component::telegram_bot::services::send_poll::fields::open_period::description`
- Engelska: Amount of time in seconds the poll will be active after creation, 5-600.
- Befintlig svenska: Tidsperiod som omröstningen är aktiv efter att den skapats, 5–600 sekunder.
- Granskad svenska: Tidsperiod som omröstningen är aktiv efter att den skapats, 5–600 sekunder.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13860. `component::telegram_bot::services::send_poll::fields::open_period::name`
- Engelska: Open period
- Befintlig svenska: Aktiv period
- Granskad svenska: Aktiv period
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13861. `component::telegram_bot::services::send_poll::fields::options::description`
- Engelska: List of answer options, 2-10 strings 1-100 characters each.
- Befintlig svenska: Lista med svarsalternativ: 2–10 strängar med 1–100 tecken vardera.
- Granskad svenska: Lista med svarsalternativ: 2–10 strängar med 1–100 tecken vardera.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13862. `component::telegram_bot::services::send_poll::fields::options::name`
- Engelska: Options
- Befintlig svenska: Alternativ
- Granskad svenska: Alternativ
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13863. `component::telegram_bot::services::send_poll::fields::question::description`
- Engelska: Poll question, 1-300 characters.
- Befintlig svenska: Omröstningsfråga, 1–300 tecken.
- Granskad svenska: Omröstningsfråga, 1–300 tecken.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13864. `component::telegram_bot::services::send_poll::fields::question::name`
- Engelska: Question
- Befintlig svenska: Fråga
- Granskad svenska: Fråga
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13869. `component::telegram_bot::services::send_poll::name`
- Engelska: Send poll
- Befintlig svenska: Skicka omröstning
- Granskad svenska: Skicka omröstning
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13870. `component::telegram_bot::services::send_sticker::description`
- Engelska: Sends a sticker.
- Befintlig svenska: Skickar ett klistermärke.
- Granskad svenska: Skickar ett klistermärke.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13871. `component::telegram_bot::services::send_sticker::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13872. `component::telegram_bot::services::send_sticker::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13873. `component::telegram_bot::services::send_sticker::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13874. `component::telegram_bot::services::send_sticker::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13875. `component::telegram_bot::services::send_sticker::fields::file::description`
- Engelska: Local path to a static .webp or animated .tgs sticker.
- Befintlig svenska: Lokal sökväg till ett statiskt .webp- eller animerat .tgs-klistermärke.
- Granskad svenska: Lokal sökväg till ett statiskt .webp- eller animerat .tgs-klistermärke.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13876. `component::telegram_bot::services::send_sticker::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13877. `component::telegram_bot::services::send_sticker::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13878. `component::telegram_bot::services::send_sticker::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13879. `component::telegram_bot::services::send_sticker::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13880. `component::telegram_bot::services::send_sticker::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13881. `component::telegram_bot::services::send_sticker::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13882. `component::telegram_bot::services::send_sticker::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13883. `component::telegram_bot::services::send_sticker::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13884. `component::telegram_bot::services::send_sticker::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13885. `component::telegram_bot::services::send_sticker::fields::sticker_id::description`
- Engelska: ID of a sticker that exists on telegram servers.
- Befintlig svenska: ID för ett klistermärke som finns på Telegram-servrarna.
- Granskad svenska: ID för ett klistermärke som finns på Telegram-servrarna.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13886. `component::telegram_bot::services::send_sticker::fields::sticker_id::name`
- Engelska: Sticker ID
- Befintlig svenska: Klistermärkes-ID
- Granskad svenska: Klistermärkes-ID
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13891. `component::telegram_bot::services::send_sticker::fields::url::description`
- Engelska: Remote path to a static .webp or animated .tgs sticker.
- Befintlig svenska: Fjärrsökväg till ett statiskt .webp- eller animerat .tgs-klistermärke.
- Granskad svenska: Fjärrsökväg till ett statiskt .webp- eller animerat .tgs-klistermärke.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13892. `component::telegram_bot::services::send_sticker::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13893. `component::telegram_bot::services::send_sticker::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13894. `component::telegram_bot::services::send_sticker::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13895. `component::telegram_bot::services::send_sticker::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13896. `component::telegram_bot::services::send_sticker::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13897. `component::telegram_bot::services::send_sticker::name`
- Engelska: Send sticker
- Befintlig svenska: Skicka klistermärke
- Granskad svenska: Skicka klistermärke
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13898. `component::telegram_bot::services::send_video::description`
- Engelska: Sends a video.
- Befintlig svenska: Skickar en video.
- Granskad svenska: Skickar en video.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13899. `component::telegram_bot::services::send_video::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13900. `component::telegram_bot::services::send_video::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13901. `component::telegram_bot::services::send_video::fields::caption::description`
- Engelska: The title of the media.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13902. `component::telegram_bot::services::send_video::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13903. `component::telegram_bot::services::send_video::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13904. `component::telegram_bot::services::send_video::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13905. `component::telegram_bot::services::send_video::fields::file::description`
- Engelska: Local path to a video.
- Befintlig svenska: Lokal sökväg till en video.
- Granskad svenska: Lokal sökväg till en video.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13906. `component::telegram_bot::services::send_video::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13907. `component::telegram_bot::services::send_video::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13908. `component::telegram_bot::services::send_video::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13909. `component::telegram_bot::services::send_video::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13910. `component::telegram_bot::services::send_video::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13911. `component::telegram_bot::services::send_video::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13912. `component::telegram_bot::services::send_video::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13913. `component::telegram_bot::services::send_video::fields::parse_mode::description`
- Engelska: Parser for the message text.
See [formatting options]({formatting_options_url}) for more details.
- Befintlig svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Granskad svenska: Tolkningsläge för meddelandetexten.
Se [formateringsalternativen]({formatting_options_url}) för mer information.
- Oförändrad efter granskning.
- Kommentar: Tidigare fullnyckelgranskad; tidigare rapport kontrollerad och inget nytt fel hittades.

### 13914. `component::telegram_bot::services::send_video::fields::parse_mode::name`
- Engelska: Parse mode
- Befintlig svenska: Tolkningsläge
- Granskad svenska: Tolkningsläge
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13915. `component::telegram_bot::services::send_video::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13916. `component::telegram_bot::services::send_video::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13921. `component::telegram_bot::services::send_video::fields::url::description`
- Engelska: Remote path to a video.
- Befintlig svenska: Fjärrsökväg till en video.
- Granskad svenska: Fjärrsökväg till en video.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13922. `component::telegram_bot::services::send_video::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13923. `component::telegram_bot::services::send_video::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13924. `component::telegram_bot::services::send_video::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13925. `component::telegram_bot::services::send_video::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13926. `component::telegram_bot::services::send_video::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13927. `component::telegram_bot::services::send_video::name`
- Engelska: Send video
- Befintlig svenska: Skicka video
- Granskad svenska: Skicka video
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13928. `component::telegram_bot::services::send_voice::description`
- Engelska: Sends a voice message.
- Befintlig svenska: Skickar ett röstmeddelande.
- Granskad svenska: Skickar ett röstmeddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13929. `component::telegram_bot::services::send_voice::fields::authentication::description`
- Engelska: Define which authentication method to use. Set to 'Basic' for HTTP basic authentication, 'Digest' for HTTP digest authentication, or 'Bearer token' for OAuth 2.0 bearer token authentication.
- Befintlig svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Granskad svenska: Ange vilken autentiseringsmetod som ska användas. Använd 'Basic' för HTTP Basic-autentisering, 'Digest' för HTTP Digest-autentisering eller 'Bearer token' för OAuth 2.0-autentisering med Bearer-token.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13930. `component::telegram_bot::services::send_voice::fields::authentication::name`
- Engelska: Authentication method
- Befintlig svenska: Autentiseringsmetod
- Granskad svenska: Autentiseringsmetod
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13931. `component::telegram_bot::services::send_voice::fields::caption::description`
- Engelska: The title of the media.
Can't parse entities? Format your message according to the [formatting options]({formatting_options_url}).
- Befintlig svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Granskad svenska: Mediets rubrik.
Går det inte att tolka entiteterna? Formatera ditt meddelande enligt [formateringsalternativen]({formatting_options_url}).
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13932. `component::telegram_bot::services::send_voice::fields::caption::name`
- Engelska: Caption
- Befintlig svenska: Bildtext
- Granskad svenska: Bildtext
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13933. `component::telegram_bot::services::send_voice::fields::disable_notification::description`
- Engelska: Sends the message silently. iOS users and Web users will not receive a notification, Android users will receive a notification with no sound.
- Befintlig svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Granskad svenska: Skickar meddelandet tyst. iOS-användare och webbanvändare får ingen avisering, medan Android-användare får en avisering utan ljud.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13934. `component::telegram_bot::services::send_voice::fields::disable_notification::name`
- Engelska: Disable notification
- Befintlig svenska: Inaktivera avisering
- Granskad svenska: Inaktivera avisering
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13935. `component::telegram_bot::services::send_voice::fields::file::description`
- Engelska: Local path to a voice message.
- Befintlig svenska: Lokal sökväg till ett röstmeddelande.
- Granskad svenska: Lokal sökväg till ett röstmeddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13936. `component::telegram_bot::services::send_voice::fields::file::name`
- Engelska: File
- Befintlig svenska: Fil
- Granskad svenska: Fil
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13937. `component::telegram_bot::services::send_voice::fields::inline_keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom inline keyboard with buttons with associated callback data.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat inline-tangentbord med knappar och tillhörande callback-data.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13938. `component::telegram_bot::services::send_voice::fields::inline_keyboard::name`
- Engelska: Inline keyboard
- Befintlig svenska: Inline-tangentbord
- Granskad svenska: Inline-tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13939. `component::telegram_bot::services::send_voice::fields::keyboard::description`
- Engelska: List of rows of commands, comma-separated, to make a custom keyboard.
- Befintlig svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Granskad svenska: Kommaseparerad lista över rader med kommandon för att skapa ett anpassat tangentbord.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13940. `component::telegram_bot::services::send_voice::fields::keyboard::name`
- Engelska: Keyboard
- Befintlig svenska: Tangentbord
- Granskad svenska: Tangentbord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13941. `component::telegram_bot::services::send_voice::fields::message_tag::description`
- Engelska: Tag for sent message.
- Befintlig svenska: Tagg för skickat meddelande.
- Granskad svenska: Tagg för skickat meddelande.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13942. `component::telegram_bot::services::send_voice::fields::message_tag::name`
- Engelska: Message tag
- Befintlig svenska: Meddelandetagg
- Granskad svenska: Meddelandetagg
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13943. `component::telegram_bot::services::send_voice::fields::password::description`
- Engelska: Password (or bearer token) for a URL that requires authentication.
- Befintlig svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Granskad svenska: Lösenord (eller Bearer-token) för en URL som kräver autentisering.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13944. `component::telegram_bot::services::send_voice::fields::password::name`
- Engelska: Password
- Befintlig svenska: Lösenord
- Granskad svenska: Lösenord
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13949. `component::telegram_bot::services::send_voice::fields::url::description`
- Engelska: Remote path to a voice message.
- Befintlig svenska: Fjärrsökväg till ett röstmeddelande.
- Granskad svenska: Fjärrsökväg till ett röstmeddelande.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13950. `component::telegram_bot::services::send_voice::fields::url::name`
- Engelska: URL
- Befintlig svenska: URL
- Granskad svenska: URL
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13951. `component::telegram_bot::services::send_voice::fields::username::description`
- Engelska: Username for a URL that requires 'Basic' or 'Digest' authentication.
- Befintlig svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Granskad svenska: Användarnamn för en URL som kräver autentisering av typen "Basic" eller "Digest".
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13952. `component::telegram_bot::services::send_voice::fields::username::name`
- Engelska: Username
- Befintlig svenska: Användarnamn
- Granskad svenska: Användarnamn
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13953. `component::telegram_bot::services::send_voice::fields::verify_ssl::description`
- Engelska: Enable or disable SSL certificate verification. Disable if you're downloading the file from a URL and you don't want to validate the SSL certificate of the server.
- Befintlig svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Granskad svenska: Aktivera eller inaktivera verifiering av SSL-certifikat. Inaktivera om du laddar ned filen från en URL och du inte vill verifiera serverns SSL-certifikat.
- Oförändrad efter granskning.
- Kommentar: Referensvärdet kontrollerades mot sin aktiva ägarsträng.

### 13954. `component::telegram_bot::services::send_voice::fields::verify_ssl::name`
- Engelska: Verify SSL
- Befintlig svenska: Verifiera SSL
- Granskad svenska: Verifiera SSL
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13955. `component::telegram_bot::services::send_voice::name`
- Engelska: Send voice
- Befintlig svenska: Skicka röstmeddelande
- Granskad svenska: Skicka röstmeddelande
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13956. `component::timer::services::cancel::description`
- Engelska: Resets a timer's duration to the last known initial value without firing the timer finished event.
- Befintlig svenska: Återställer en timers varaktighet till det senast kända startvärdet utan att utlösa händelsen när timern har slutförts.
- Granskad svenska: Återställer en timers varaktighet till det senast kända startvärdet utan att utlösa händelsen när timern har slutförts.
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

### 13957. `component::timer::services::cancel::name`
- Engelska: Cancel timer
- Befintlig svenska: Avbryt timern
- Granskad svenska: Avbryt timern
- Oförändrad efter granskning.
- Kommentar: Granskad mot aktuell Core-källtext; befintlig översättning behölls.

## Historiska nycklar utan aktuell källväg

- Position 13841: `component::telegram_bot::services::send_photo::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13842: `component::telegram_bot::services::send_photo::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13843: `component::telegram_bot::services::send_photo::fields::timeout::description` — `Timeout for sending the photo in seconds.` → `Tidsgräns för att skicka fotot, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13844: `component::telegram_bot::services::send_photo::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13865: `component::telegram_bot::services::send_poll::fields::target::description` — `An array of pre-authorized chat IDs to send the location to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som omröstningen ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13866: `component::telegram_bot::services::send_poll::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13867: `component::telegram_bot::services::send_poll::fields::timeout::description` — `Timeout for sending the poll in seconds.` → `Tidsgräns för att skicka omröstningen, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13868: `component::telegram_bot::services::send_poll::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13887: `component::telegram_bot::services::send_sticker::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13888: `component::telegram_bot::services::send_sticker::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13889: `component::telegram_bot::services::send_sticker::fields::timeout::description` — `Timeout for sending the sticker in seconds.` → `Tidsgräns för att skicka klistermärket, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13890: `component::telegram_bot::services::send_sticker::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13917: `component::telegram_bot::services::send_video::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13918: `component::telegram_bot::services::send_video::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13919: `component::telegram_bot::services::send_video::fields::timeout::description` — `Timeout for sending the video in seconds.` → `Tidsgräns för att skicka videon, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13920: `component::telegram_bot::services::send_video::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13945: `component::telegram_bot::services::send_voice::fields::target::description` — `An array of pre-authorized chat IDs to send the document to. If not present, first allowed chat ID is the default.` → `En matris med förgodkända chatt-ID:n som dokumentet ska skickas till. Om den inte anges används det första tillåtna chatt-ID:t.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13946: `component::telegram_bot::services::send_voice::fields::target::name` — `Target` → `Mål`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13947: `component::telegram_bot::services::send_voice::fields::timeout::description` — `Timeout for sending the voice in seconds.` → `Tidsgräns för att skicka röstmeddelandet, i sekunder.`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.
- Position 13948: `component::telegram_bot::services::send_voice::fields::timeout::name` — `Read timeout` → `Lästidsgräns`. Tidigare rapporterad och källvägen kontrollerad igen; ingen aktiv motsvarighet i aktuell Core-revision.

## Osäker referens och uppföljning

Uppföljning: verifiera fortfarande RainMachine-appens menyväg `Settings > Weather > Developer` mot enheten. Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; språktexterna är däremot sparade och API-återlästa.

Lokalise-API:t nekar statusflaggan `is_reviewed` med HTTP 403; översättningstexterna är sparade och API-återlästa. Referensvärden synkades automatiskt med sina ägare.

## TMX och fortsatt status

TMX: 53870 poster (0 nya och 120 uppdaterade/återverifierade); fyra speglar byteidentiska, SHA-256 `25fb53a7e14bdcd6f61cd95b06f447cbb636f5ad748cfa686dc7299f88e436ef`.

Nästa position: **13958**. Core-granskningen fortsätter; omfattningen är inte färdig.
