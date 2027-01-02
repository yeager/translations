# Exact CTAN list punctuation correction

The signed `texlive-bibtex-extra` source has 176 description paragraphs. The old candidate was independently reviewed equivalent but held by a punctuation warning in the `vak` paragraph. The corrected candidate changes exactly paragraph 172 (zero-based): a terminal period is restored after “böcker med mera.” The other 175 candidate paragraphs are byte-identical to the independently reviewed prior revision.

The current signed English, source and candidate hashes, format and advisory triage were verified. Current five-tool QA is 1/1 with zero lint errors and warnings. The author compared the exact delta; Malin independently found the corrected candidate equivalent.

Guarded local replacement verified the exact old equivalent review and warning report, unlive old item and no account receipt. A SQLite transaction superseded the old revision and inserted the corrected `qa_pending` row. The normal bound import advanced it to `assistant_compared`. Two local passes are recorded and `independent_account_review=False`. No DDTSS submission, account vote, or publication is asserted.
