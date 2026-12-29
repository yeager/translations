from pathlib import Path
import csv,collections
p=Path(__file__).resolve().parent
terms=list(csv.DictReader((p/'terminology.tsv').open(),delimiter='\t'))
wanted={r['English'].casefold():r for r in terms}
with open('/usr/share/swedish-foss-terminology/termbank-flat.csv') as h:
 rows=[r for r in csv.DictReader(h) if r['source'].casefold() in wanted]
with (p/'qa/termbank-matches.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['English','Project choice','FOSS candidate','Confidence'])
 for r in rows:w.writerow([r['source'],wanted[r['source'].casefold()]['Swedish'],r['canonical'],r['confidence']])
print(len(rows),'terminology candidates')
