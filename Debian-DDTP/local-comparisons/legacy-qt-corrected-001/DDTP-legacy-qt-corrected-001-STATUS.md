# Four corrected legacy Qt drafts

Malin's independent local reviews of legacy batches 002 and 003 marked four precise candidate revisions incorrect: libqt5quick5 added animation not present in the source; qml-module-qtquick-window2 omitted the Window 2 designation; qml-module-qtqml lacked the Swedish QML-typer hyphen; qml-module-qtqml-models2 translated the named Models module as a generic plural.

The corrected v2 batch preserves exact signed Forky English and received current five-tool QA for all four with zero lint errors and warnings. The author compared each corrected source/candidate and Malin independently found all four equivalent. The new and old report hashes and source/candidate hashes are recorded.

The guarded `ddtp_replace_legacy_held.py` dry run found four exact unlive `needs_check` predecessors, each bound to Malin's incorrect verdict. Its SQLite transaction superseded only those four and inserted corrected `qa_pending` revisions. The normal bound import advanced all four to `assistant_compared`. Two local passes are recorded and `independent_account_review=False`. No DDTSS submission, account vote, or publication is asserted.
