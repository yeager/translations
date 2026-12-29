# Locale source hold

Follow-up to the Ubuntu locale proposal. The submission worker correctly retained the existing source hold. The English description reverses the Encode::encode and Encode::decode directions. The installed Perl module and a UTF-8 round trip confirmed the discrepancy.

The semantic staging worker now excludes exact held source revisions before comparison and staging. Eleven related tests passed. The local English bug-report draft was not sent. Batch 474 was staged locally before this finding and remains held; it was not submitted.
