developer-role-owner = Ägare
developer-role-admin = Administratör
developer-role-developer = Utvecklare
developer-members-role = Roll
developer-members-since = { $email } · medlem sedan { $date }
developer-members-more = Fler alternativ för { $name }
developer-members-make = { $role ->
    [admin] Gör till administratör
   *[developer] Gör till utvecklare
}
developer-members-make-approval = { $role ->
    [admin] Gör { $name } till administratör
   *[developer] Gör { $name } till utvecklare
}
developer-members-remove = Ta bort
developer-members-remove-approval = Ta bort { $name }
developer-members-invited = Inbjuden
developer-members-invite-facts = { $role }, till { $date }
developer-members-invite-facts-by = { $role }, till { $date }, från { $by }
developer-members-take-back = Dra tillbaka
developer-members-take-back-title = Dra tillbaka inbjudan till { $who }?
developer-members-take-back-description = Länken i personens e-post slutar fungera.
developer-members-taken-back = Inbjudan till { $who } har dragits tillbaka
developer-members-invite-title = Bjud in till { $publisher }
developer-members-who = E-postadress eller GitHub-användarnamn
developer-members-who-placeholder = name@example.com eller @username
developer-members-invite-approval = Bjud in { $who }

developer-verification-draft = Påbörjad, ännu inte inskickad
developer-verification-open = Väntar på granskare
developer-verification-more-requested = Granskaren har begärt mer information
developer-verification-approved = Godkänd
developer-verification-rejected = Nekad
developer-verification-revoked = Återkallad
developer-verification-decided = { $status } { $date }
developer-verification-gives-mark = En bock bredvid namnet på varje sida
developer-verification-gives-short = Kortnamn för verktyg, som sch add lumi
developer-verification-gives-extensions = Tillägg som får köras inuti { -luft }
developer-verification-gives-domain = Hämtningslänkar på en egen domän
developer-verification-verified = { $publisher } är verifierad
developer-verification-unverified = { $publisher } är inte verifierad
developer-verification-open-browser = Öppna i webbläsaren
developer-verification-continue-browser = Fortsätt i webbläsaren
developer-verification-start-browser = Börja i webbläsaren
developer-verification-reason = Granskarens motivering
developer-verification-legal-name = Juridiskt namn
developer-verification-proven-by = { $proof ->
    [well-known] Styrkt med en fil på webbplatsen
    [dns] Styrkt med en DNS-post
   *[namespace] Styrkt med en namnrymd
}
developer-verification-gives = Vad det ger
developer-verification-would-give = Vad det skulle ge
developer-verification-namespaces = Namnrymder
developer-verification-proven-on = Styrkt { $date }
developer-verification-proven = Styrkt

developer-release-why-review = Varför utgåvan behövde granskas
developer-release-reason = { $check }: { $summary }
developer-release-reviewed = Granskad: { $decision }
developer-release-waiting = Väntar på granskare
developer-release-on = På { $channel }
developer-release-published-approved = Publicerad { $date }, godkänd av { $by }
developer-release-offer-other = Erbjud på en annan kanal…
developer-release-built = Byggd med GitHub Actions
developer-release-by-hand = Uppladdad manuellt
developer-release-commit = Vid { $commit }
developer-release-see-build = Visa bygget
developer-release-inside-luft = Kör inuti { -luft }
developer-release-ask = Fråga
developer-release-inside-luft-approval = Kör { $version } inuti { -luft }
developer-release-rollout = Stegvis utrullning
developer-release-notes = Versionsinformation
developer-release-files = Filer
developer-release-file = { $platform } · { $size }
developer-release-file-part = { $part } för { $platform } · { $size }
