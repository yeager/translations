"""Compare Luft strings with the installed Swedish FOSS terminology bank.
Matches are review candidates, since inflection and context affect terminology.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv, gzip, hashlib, json, os, re, sys
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
bank = Path(os.environ.get("SWEDISH_FOSS_TERMS", "/usr/share/swedish-foss-terminology/termbank-flat.csv"))
parser = FluentParser()
serializer = FluentSerializer()
word = re.compile(r"[^\W\d_]+(?:[-’'][^\W\d_]+)*", re.UNICODE)
def tokens(t):
    return [w.casefold() for w in word.findall(t)]
def text(node):
    if isinstance(node, ast.TextElement):
        return node.value
    if isinstance(node, ast.BaseNode):
        return " ".join(text(v) for k,v in vars(node).items() if k != "span")
    if isinstance(node, list):
        return " ".join(text(v) for v in node)
    return ""
def entries(path):
    return {("-" if isinstance(x, ast.Term) else "") + x.id.name: x for x in parser.parse(path.read_text()).body if isinstance(x, (ast.Message, ast.Term))}
terms = defaultdict(set)
with bank.open(encoding="utf-8-sig", newline="") as stream:
    for row in csv.DictReader(stream):
        try:
            confidence = float(row["confidence"])
        except (ValueError, KeyError):
            continue
        key = tuple(tokens(row["source"]))
        target = row["canonical"].strip()
        if confidence >= .9 and 1 <= len(key) <= 5 and len(" ".join(key)) >= 5 and target:
            terms[key].add(target)
checkout = Path(sys.argv[1]) if len(sys.argv) > 1 else None
manifest = json.loads((root / "supplements/manifest.json").read_text())
out = root / "qa" / ("pr-foss-terms" if checkout else "foss-terms")
out.mkdir(parents=True, exist_ok=True)
counts = Counter()
with gzip.GzipFile(filename=str(out / "candidates.tsv.gz"), mode="wb", mtime=0) as compressed:
    import io
    with io.TextIOWrapper(compressed, encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(["area", "key", "source_term", "canonical_candidates", "match", "English", "Swedish"])
        for f in sorted((root / "original/supplements").glob("*/locales/en/messages.ftl")):
            slug = f.parts[-4]
            source = entries(f)
            target = entries(checkout / manifest[slug].replace("/en/", "/sv/") if checkout else root / f"reviewed/supplements/{slug}/locales/sv/messages.ftl")
            for key, en in source.items():
                sv = target[key]
                e, s = " ".join(text(en).split()), " ".join(text(sv).split())
                words, svwords = tokens(e), " " + " ".join(tokens(s)) + " "
                counts["entries"] += 1
                seen = set()
                for size in range(1, 6):
                    for i in range(len(words)-size+1):
                        term = tuple(words[i:i+size])
                        if term in seen or term not in terms:
                            continue
                        seen.add(term)
                        counts["matches"] += 1
                        choices = sorted(terms[term])
                        if any(" " + " ".join(tokens(v)) + " " in svwords for v in choices if tokens(v)):
                            counts["canonical_present"] += 1
                            continue
                        whole = term == tuple(words)
                        counts["whole_string_candidates" if whole else "phrase_candidates"] += 1
                        writer.writerow([slug,key," ".join(term)," | ".join(choices),"whole" if whole else "phrase",e,s])
summary = {"bank_sha256":hashlib.file_digest(bank.open("rb"),"sha256").hexdigest(),
           "confidence_min":.9,"counts":dict(counts),
           "note":"Candidates require contextual review. Exact token matching does not handle Swedish inflection or disambiguate meanings."}
(out / "summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(summary,ensure_ascii=False))
