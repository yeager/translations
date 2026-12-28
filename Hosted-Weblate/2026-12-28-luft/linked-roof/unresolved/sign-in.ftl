auth-prompt-password-delay =
    { $seconds ->
        [one] Try again in one second.
       *[other] Try again in { $seconds } seconds.
    }
auth-prompt-key-pin = Security key PIN
auth-prompt-card-pin = Smart card PIN
auth-prompt-activate-home = Enter your personal recovery key to finish setting up your account.
auth-prompt-wrong-personal-key = That isn’t your personal recovery key.
auth-prompt-waiting-for-recovery = Everyone needs to sign in and save a recovery key first.
auth-prompt-startup-admin = An administrator needs to sign in to enable trusted startup.
auth-prompt-startup-unavailable = Trusted startup is unavailable. Check Secure Boot and the TPM.
auth-prompt-startup-recovery = Luft couldn’t verify startup. Enter your recovery key.
auth-prompt-wrong-password = That isn’t your password
auth-prompt-home-failed = Your files couldn’t be opened: { $reason }
auth-prompt-insert-card = Insert your smart card
auth-prompt-password-off = Password sign-in is turned off
auth-prompt-not-enrolled = This isn’t set up for your account
auth-prompt-not-here = Security keys and smart cards only work at the computer itself
auth-prompt-session-failed = The desktop didn’t start. Try again.
fingerprint-preparing = Getting the sensor ready
fingerprint-unavailable-no-password = Fingerprint isn’t available
auth-recovery-start = Press Enter to type your recovery key.
auth-recovery-hint = Type four letters, then press Space.
auth-recovery-unknown = Check the spelling of word { $number }.
auth-recovery-check = Check the spelling and order of the words.
auth-recovery-ready = Press Enter to continue.
auth-recovery-count = { $count } of { $total } words. Enter the remaining words.
