import pathlib,json,hashlib
r=pathlib.Path(__file__).resolve().parent
raw=(r/'sv.json').read_bytes();sv=json.loads(raw);en=json.loads((r/'en.json').read_bytes())
changes={
 'taler.intro_2':'Vi har baserat den här handledningen på <a href="https://demo.taler.net/">den offentliga Taler-demon</a>, eftersom de som bidrar till F-Droid inte har tillgång till någon annan instans. Har du tillgång till ett schweiziskt bankkonto kan du ta emot Taler-donationer på <a href="https://taler-ops.ch/">den schweiziska instansen</a>.',
 'taler.overview.summary':'GNU Taler är ett betalningssystem med fri programvara som förhindrar leverantörsinlåsning för handlare och ger kunder möjlighet att granska och ändra sin plånboksprogramvara. Det skyddar användarnas integritet med inbyggda tekniska åtgärder i stället för att förlita sig på policyer.',
 'taler.steps.step_4':'Gå till <a href="https://backend.demo.taler.net">administrationsgränssnittet för handlare i Taler-demot</a>, leta upp länken för att skapa ett nytt konto och klicka på den.',
}
ledger=[]
for path,after in changes.items():
 parts=path.split('.');a=sv;b=en
 for k in parts[:-1]:a=a[k];b=b[k]
 k=parts[-1];before=a[k];a[k]=after
 ledger.append(dict(key=path,source=b[k],before=before,after=after))
(r/'submitted.json').write_text(json.dumps(sv,ensure_ascii=False,indent=4)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in ledger)+'\n')
