from pathlib import Path
from html import escape
from datetime import date
root=Path(__file__).resolve().parents[1]
sources=[('Home Assistant Core',root/'Home-Assistant/terminology.md'),('Music Assistant',root/'Music-Assistant/2026-11-14-config-terminology/TERMINOLOGY.md')]
rows=[]
for product,p in sources:
 for line in p.read_text(encoding='utf8').splitlines():
  if not line.startswith('|') or '---' in line:continue
  cells=[x.strip() for x in line.strip('|').split('|')]
  if len(cells)<3 or cells[0].lower() in ('english','engelska','term','källa','source') or cells[0].startswith('**'):continue
  
  if not cells[0] or not cells[1] or not cells[2]:raise ValueError(f'{p}: incomplete terminology row: {line}')
  rows.append((product,cells[0].replace('`',''),cells[1].replace('`',''),cells[2].replace('`','')))
# merge exact duplicates within a product while preserving original order
seen=set();unique=[]
for r in rows:
 k=(r[0].casefold(),r[1].casefold())
 if k in seen:continue
 seen.add(k);unique.append(r)
rows=unique
body='\n'.join('<tr data-product="{}"><td>{}</td><td lang="en">{}</td><td lang="sv">{}</td><td>{}</td></tr>'.format(escape(row[0]), escape(row[0]), escape(row[1]), escape(row[2]), escape(row[3])) for row in rows)
html=f'''<!doctype html>
<html lang="sv"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Svensk terminologirapport – Home Assistant och Music Assistant</title>
<style>
:root{{color-scheme:light dark;--bg:#f5f7fa;--card:#fff;--fg:#17212b;--muted:#5d6b78;--line:#d9e0e7;--accent:#146c75}}@media(prefers-color-scheme:dark){{:root{{--bg:#11171c;--card:#192127;--fg:#e8eef2;--muted:#adbac4;--line:#33414b;--accent:#82d6d6}}}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif}}main{{max-width:1200px;margin:0 auto;padding:32px 20px}}h1{{line-height:1.2;margin:0 0 8px}}.meta,.note{{color:var(--muted)}}.card{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px;margin:20px 0}}.controls{{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0}}input,select{{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--fg)}}input{{flex:1;min-width:240px}}table{{width:100%;border-collapse:collapse;background:var(--card)}}th,td{{padding:11px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}}th{{position:sticky;top:0;background:var(--card);z-index:1;color:var(--accent)}}td:nth-child(2){{font-weight:600}}td:nth-child(3){{font-weight:600}}caption{{text-align:left;padding:0 0 10px;color:var(--muted)}}.tag{{display:inline-block;padding:2px 8px;border:1px solid var(--line);border-radius:99px;color:var(--muted);font-size:.85rem}}.empty{{font-style:italic;color:var(--muted)}}@media(max-width:720px){{table,tbody,tr,td{{display:block}}thead{{position:absolute;clip:rect(0,0,0,0)}}tr{{border-bottom:2px solid var(--line);padding:8px 0}}td{{border:0;padding:4px 10px}}td::before{{content:attr(data-label) ': ';font-weight:600;color:var(--muted)}}}}
</style></head><body><main>
<h1>Svensk terminologirapport</h1><div class="meta">Home Assistant Core och Music Assistant · uppdaterad {date.today().isoformat()} · {len(rows)} termposter</div>
<section class="card"><p>Rapporten samlar befintliga, kontextgranskade termbeslut och nya HA Core-termer från den pågående radgranskningen. Kommentarer förklarar användningskontext eller avgränsningar. ”—” betyder att ingen särskild kommentar behövs.</p><p><span class="tag">HA Core</span> <span class="tag">Music Assistant</span></p></section>
<div class="controls"><input id="q" type="search" placeholder="Sök efter term eller kommentar" aria-label="Sök i terminologin"><select id="product" aria-label="Filtrera efter produkt"><option value="">Alla produkter</option><option>Home Assistant Core</option><option>Music Assistant</option></select><span id="count" class="meta"></span></div>
<div class="card" style="overflow:auto"><table><caption>Engelsk term, rekommenderad svensk term och eventuell kommentar</caption><thead><tr><th>Produkt</th><th>Engelska</th><th>Svenska</th><th>Kommentar</th></tr></thead><tbody id="rows">{body}</tbody></table></div>
<p class="note">Källfiler: <code>Home-Assistant/terminology.md</code> och <code>Music-Assistant/2026-11-14-config-terminology/TERMINOLOGY.md</code>. Ändra källterminologin där och generera rapporten på nytt vid framtida uppdateringar.</p>
</main><script>const q=document.querySelector('#q'),p=document.querySelector('#product'),rs=[...document.querySelectorAll('#rows tr')],c=document.querySelector('#count');function filter(){{let n=0;for(const r of rs){{const ok=(!p.value||r.dataset.product===p.value)&&r.textContent.toLocaleLowerCase('sv').includes(q.value.toLocaleLowerCase('sv'));r.hidden=!ok;if(ok)n++}}c.textContent=n+' av '+rs.length+' poster visas'}}q.addEventListener('input',filter);p.addEventListener('change',filter);filter();</script></body></html>'''
out=root/'TERMINOLOGY-REPORT-HA-MA-2026-11-29.html';out.write_text(html,encoding='utf8');print(out,'rows',len(rows))
