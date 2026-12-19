# Batch 036 spelling and QA exceptions

All Hunspell-sv candidates were reviewed against source context. `QOwnNotes`, `Setext`, `ATX`, `AES`, `RSA`, and `SimpleCrypt` are product, protocol, or technical names. The combinations `QOwnNotes-instansen`, `webbapplikationsservern`, `radslutsmarkörer`, `Setext-stil`, `ATX-stil`, `RSA-chiffer`, `AES-chiffer`, `AES-nyckel` and `SimpleCrypt-krypteringen` are correctly formed Swedish compounds.

Crowdin reported 15 pre-upload spellcheck warnings, all covered by those valid names/compounds. After upload it also reported 50 duplicate-suggestion warnings because these phrases match existing translations used for other source strings. Each is an appropriate repeated label/message; none warrants changing or approving an existing translation. No colon-inflection warning occurred.
