from pathlib import Path
import csv
p=Path(__file__).resolve().parent
terms={x['English'].casefold():x for x in csv.DictReader((p/'terminology.tsv').open(),delimiter='\t')}
with open('/usr/share/swedish-foss-terminology/termbank-flat.csv') as h:
 rows=[x for x in csv.DictReader(h) if x['source'].casefold() in terms]
with (p/'qa/termbank-matches.tsv').open('w',newline='') as h:
 w=csv.writer(h,delimiter='\t');w.writerow(['English','Project choice','FOSS candidate','Confidence'])
 for x in rows:w.writerow([x['source'],terms[x['source'].casefold()]['Swedish'],x['canonical'],x['confidence']])
print(len(terms),'project terms;',len(rows),'FOSS candidates')
