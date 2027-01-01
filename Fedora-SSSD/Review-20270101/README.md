# SSSD – svenska, granskning av ofullständiga enheter

Weblate-filtret `state:<translated` gav 12 enheter i sssd-manpage-master. Alla 12 har översatts eller korrigerats, kontrollerats mot källtexten och verifierats efter publicering. Övriga komponenter hade inga träffar i filtret.

Den granskade delmängden finns i `sssd-manpage-master.sv.po`. `lint.json`, `qa-summary.json` och JSONL-filen redovisar språk- och termkontrollerna. XML-element och attribut har jämförts med källan. Tekniska namn, inställningar och felmeddelanden behålls där de behöver återges ordagrant. `publication.json` redovisar enhetsverifieringen och `remaining.json` resultatet av en ny filtersökning.

De fullständiga lokala Weblate-exporterna omfattar även tidigare översatta enheter. Dessa har inte radgranskats inom denna insats.

Källa [SSSD i Fedora Weblate](https://translate.fedoraproject.org/projects/sssd/). Projektets angivna licens är GPL-3.0-or-later.
