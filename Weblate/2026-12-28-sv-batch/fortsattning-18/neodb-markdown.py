import json,pathlib
D=pathlib.Path(__file__).parent
s="""
## Underrubrik

  Stycken behöver skiljas åt med en tom rad

[Länk](https://zh.wikipedia.org/wiki/Markdown)

**Fetstil**  *Kursiv* ~~Genomstruken~~

==Markera==  ^Super^skript ~Index~text

> Citat
>> Citat på flera nivåer

Inline >! spoilervarning !<

>! Flera rader
>! Spoiler

---

- Punkt
- Punkter

```
kod
```

Tabellrubrik  | Andra rubriken
------------- | --------------
Cellinnehåll  | Cellinnehåll
Cellinnehåll  | Cellinnehåll

Klistra in eller ladda upp en bild ![](https://upload.wikimedia.org/wikipedia/en/8/80/Wikipedia-logo-v2.svg)

"""
(D/'neodb-markdown.json').write_text(json.dumps({1506:s},ensure_ascii=False,indent=2))
