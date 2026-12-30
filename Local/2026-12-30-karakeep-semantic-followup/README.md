# Karakeep – Swedish follow-up

Current main was checked at 157660d52f505a5eb22dfb72e879379c22ac5e8a.
The English catalogs contain 1,572 web and 884 mobile strings. Upstream
Swedish lacks 106 web and 137 mobile entries. The earlier local proposal
contains all entries. No English source changes were found since that draft.

Nine local translations were refined, including connected-app descriptions,
referral credit timing, archive controls and permission text. See changes.tsv.
followup.patch applies after the previous local Swedish proposal, and its
application was checked byte-for-byte against proposed/.

Msgfmt and l10n-lint passed. Svlang, hunspell-sv, Swedish FOSS terminology
and 15 Swedish TMX memories were used as supporting checks. i18next 23.16.5
rendered all 2,456 strings without unresolved interpolation. Device and
full UI testing remain unverified.

No PR or external message was sent. Karakeep's contribution rules require
maintainer coordination and personal review by the contributor.
