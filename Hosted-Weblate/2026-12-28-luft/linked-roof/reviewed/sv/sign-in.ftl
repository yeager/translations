## Sign-in prompts

auth-prompt-password = Lösenord

## Fingerprint

fingerprint-scanning = Rör vid fingeravtrycksläsaren
fingerprint-retry-scan = Skanna fingret igen
fingerprint-swipe-too-short = Svepningen var för kort, försök igen
fingerprint-finger-not-centered = Placera fingret i mitten och försök igen
fingerprint-remove-and-retry = Lyft fingret och försök igen
fingerprint-not-recognized = Fingeravtrycket kändes inte igen
fingerprint-unavailable = Fingeravtryck är inte tillgängligt, ange ditt lösenord

auth-prompt-password-delay =
    { $seconds ->
        [one] Försök igen om en sekund.
       *[other] Försök igen om { $seconds } sekunder.
    }
auth-prompt-key-pin = Säkerhetsnyckelns PIN-kod
auth-prompt-card-pin = Det smarta kortets PIN-kod
auth-prompt-activate-home = Ange din personliga återställningsnyckel för att slutföra konfigurationen av kontot.
auth-prompt-wrong-personal-key = Det är inte din personliga återställningsnyckel.
auth-prompt-waiting-for-recovery = Alla måste först logga in och spara en återställningsnyckel.
auth-prompt-startup-admin = En administratör måste logga in för att aktivera betrodd start.
auth-prompt-startup-unavailable = Betrodd start är inte tillgänglig. Kontrollera Secure Boot och TPM.
auth-prompt-startup-recovery = Luft kunde inte verifiera starten. Ange din återställningsnyckel.
auth-prompt-wrong-password = Det är inte ditt lösenord
auth-prompt-failed = Något gick fel. Försök igen.
auth-prompt-home-failed = Det gick inte att öppna dina filer: { $reason }
auth-prompt-plug-in-key = Anslut säkerhetsnyckeln
auth-prompt-touch-key = Vidrör säkerhetsnyckeln
auth-prompt-insert-card = Sätt in ditt smarta kort
auth-prompt-password-off = Inloggning med lösenord är avstängd
auth-prompt-pin-blocked = PIN-koden har spärrats efter för många felaktiga försök
auth-prompt-not-enrolled = Det här är inte konfigurerat för ditt konto
auth-prompt-not-here = Säkerhetsnycklar och smarta kort fungerar bara direkt vid datorn
auth-prompt-session-failed = Skrivbordet startade inte. Försök igen.
fingerprint-preparing = Förbereder sensorn
fingerprint-unavailable-no-password = Fingeravtryck är inte tillgängliga
auth-recovery-start = Tryck på Retur för att skriva in återställningsnyckeln.
auth-recovery-hint = Skriv fyra bokstäver och tryck sedan på mellanslag.
auth-recovery-unknown = Kontrollera stavningen av ord { $number }.
auth-recovery-check = Kontrollera stavningen och ordningen på orden.
auth-recovery-ready = Tryck på Retur för att fortsätta.
auth-recovery-count = { $count } av { $total } ord. Ange de återstående orden.
