# libencode-locale-perl description source issue

Package description ID 85364 says that Encode::encode converts bytes to Unicode and Encode::decode converts back. The installed Encode::Locale documentation and implementation show the opposite direction.

The documentation's environment example uses Encode::encode on a Unicode key and Encode::decode on bytes read from the environment. A local UTF-8 round trip confirmed the same behavior.

Suggested English correction

    Bytes obtained from the environment can be converted to Unicode strings
    with Encode::decode(locale => $bytes), and converted back with
    Encode::encode(locale => $string).

This is a local report draft. The English source was not modified and no bug report was sent. The Swedish candidate remains on hold pending source review.
