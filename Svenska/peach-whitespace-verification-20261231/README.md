# Peach Swedish fragment spacing

A fresh authenticated export confirmed 27 previously submitted fragments still differ only in edge whitespace. All 27 retain the desired text after stripping whitespace. A direct unit PATCH of shell format.listSeparator with target [", "] and state 20 returned HTTP 200 with [","]. A subsequent GET also returned [","]. Repeating PO uploads or unit edits did not preserve the space.

Several fragments are joined directly in frontend/src/i18n/index.ts and frontend/src/react components. Missing spaces can therefore affect rendered lists and prefixes. The source at revision 945ae9bbcc3f6fb3a98271d8ac22a6a347497041 lists only zh-CN and en in INTERFACE_LANGUAGES. Swedish runtime support was not verified.

The remaining fix requires a change in how these fragments are stored or assembled. No upstream code change or new translation submission was made in this audit. The read-only verification script requires the existing desktop keyring credential and local review manifest.
