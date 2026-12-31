import json
import textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_surface_language import issues

root = Path(__file__).resolve().parent
reviews = {
    "python3-pymonoprice": (
        "Python-API för styrning av Monoprice-förstärkare med 6 zoner",
        "Detta bibliotek ansluter till Monoprice 6-Zone Home Audio Controller via en seriell anslutning. Det gör det möjligt att styra flera ljudzoner, till exempel ändra volym, strömläge, ljudavstängning och ljudkälla. Användare kan också hantera avancerade inställningar som diskant, bas och balans samt olika lägen, däribland Public Announcement och Do Not Disturb. Varje ljudzon kan styras separat och biblioteket stöder både synkron och asynkron drift."
    ),
    "python3-pynina": (
        "Python-API för att hämta varningar från den tyska NINA-appen",
        "Detta bibliotek ansluter till den tyska NINA-appen (Emergency Information and News App) och ger ett enkelt gränssnitt för att hämta varningsinformation. Användare kan ange regionernas unika ID:n för att hämta relevanta varningar. Biblioteket hämtar aktuella varningar från NINA-tjänsten, bland annat om extremt väder, naturkatastrofer och andra kritiska offentliga meddelanden. Det bearbetar uppgifterna till ett användbart format för program som behöver varningsinformation i realtid."
    ),
    "python3-pyodc-docs": (
        "Dokumentation för Python-modulen ODC",
        "Denna modul innehåller dokumentation för Python 3-gränssnittet till ECMWF:s ODC-bibliotek för filer med observationsdatabaser.\n\nECMWF är Europeiska centrumet för medellånga väderprognoser."
    ),
}
source = json.loads((root.parent / "DDTP-review-workbench-local-072.json").read_text())
rows = []
for name, (short, long) in reviews.items():
    meta = next(r for r in source if r["package"] == name)
    assert sha(meta["original_short"], meta["original_long"]) == meta["source_sha256"]
    row = {k: meta[k] for k in ("package", "description_id", "description_md5", "popcon_rank", "original_short", "original_long", "source_sha256")}
    blocks = [textwrap.fill(p, 79, initial_indent=" ", subsequent_indent=" ", break_long_words=False, break_on_hyphens=False) for p in long.split("\n\n")]
    row.update(candidate_short=short, candidate_long="\n .\n".join(blocks), language_checked=True, live_source_checked=True, second_pass_checked=False, approved=False, submitted=False)
    validate(row)
    print(name, "structure", structure_issues(row["original_long"], row["candidate_long"]), "triage", triage(row)["issues"], "surface", issues(row))
    rows.append(row)
(root / "draft.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
