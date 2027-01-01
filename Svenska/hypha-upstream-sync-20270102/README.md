# Hypha upstream source verification

The current main revision was checked against the pinned source template and Swedish candidate. All 2,243 active source keys match the local candidate. The two invitation messages are present in the upstream template and HTML, but absent from the Weblate export.

The four activity labels refer to Event.type choices. Event.__str__ places the actor before get_type_display(), confirming that Swedish past-tense action labels fit this context. Source paths and line references are recorded in verification.json.

The candidate is local. The four existing Weblate suggestions were verified in the separate full-file upload report. The two new source messages still require source synchronization before they can be matched on Weblate.

The full candidate passed msgfmt. L10n-lint reported 0 errors and 42 warnings. Swedish spelling and language checks were run on the six focused messages, with terminology and translation-memory checks for those messages. These checks do not certify every entry semantically.
