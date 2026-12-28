## Sign-in prompts

# Placeholder of the password field
auth-prompt-password = Password
auth-prompt-password-delay =
    { $seconds ->
        [one] Try again in one second.
       *[other] Try again in { $seconds } seconds.
    }
# Placeholder of the field for a security key's PIN
auth-prompt-key-pin = Security key PIN
# Placeholder of the field for a smart card's PIN
auth-prompt-card-pin = Smart card PIN
auth-prompt-activate-home = Enter your personal recovery key to finish setting up your account.
auth-prompt-wrong-personal-key = That isn’t your personal recovery key.
auth-prompt-waiting-for-recovery = Everyone needs to sign in and save a recovery key first.
auth-prompt-startup-admin = An administrator needs to sign in to enable trusted startup.
auth-prompt-startup-unavailable = Trusted startup is unavailable. Check Secure Boot and the TPM.
auth-prompt-startup-recovery = Luft couldn’t verify startup. Enter your recovery key.
auth-prompt-wrong-password = That isn’t your password
auth-prompt-failed = Something went wrong. Try again.
auth-prompt-home-failed = Your files couldn’t be opened: { $reason }
auth-prompt-plug-in-key = Plug in your security key
auth-prompt-touch-key = Touch your security key
auth-prompt-insert-card = Insert your smart card
# Shown when an organization doesn't let people sign in with their password
auth-prompt-password-off = Password sign-in is turned off
auth-prompt-pin-blocked = The PIN is blocked after too many wrong tries
auth-prompt-not-enrolled = This isn’t set up for your account
# Shown when a security key or smart card was used from another computer, such as over SSH
auth-prompt-not-here = Security keys and smart cards only work at the computer itself
# Shown on the login screen when the password was right but the desktop didn't start
auth-prompt-session-failed = The desktop didn’t start. Try again.

## Fingerprint

# Shown while the fingerprint reader gets ready, before it listens
fingerprint-preparing = Getting the sensor ready
# Shown while the fingerprint reader waits for a finger
fingerprint-scanning = Touch the fingerprint reader
fingerprint-retry-scan = Scan your finger again
fingerprint-swipe-too-short = Swipe was too short, try again
fingerprint-finger-not-centered = Center your finger and try again
fingerprint-remove-and-retry = Lift your finger and try again
fingerprint-not-recognized = Fingerprint not recognized
# Shown above the password field when the fingerprint stops working
fingerprint-unavailable = Fingerprint isn’t available, enter your password
# Shown when the fingerprint stops working and an organization leaves the password out
fingerprint-unavailable-no-password = Fingerprint isn’t available

## Recovery words
auth-recovery-start = Press Enter to type your recovery key.
auth-recovery-hint = Type four letters, then press Space.
auth-recovery-unknown = Check the spelling of word { $number }.
auth-recovery-check = Check the spelling and order of the words.
auth-recovery-ready = Press Enter to continue.
auth-recovery-count = { $count } of { $total } words. Enter the remaining words.
