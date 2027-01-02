# F-Droid website posts integrity audit

The full 4,890-entry draft was compared for URLs, Liquid expressions and
inline code. Two missing exact inline-code matches were reported.
The source has a stray dot in `.txt.`, corrected to `.txt` in Swedish.
The other finding is the localized spacing of `8MB` as `8 MB`.
These are intentional. The audit does not establish semantic accuracy
or validate every code block.
