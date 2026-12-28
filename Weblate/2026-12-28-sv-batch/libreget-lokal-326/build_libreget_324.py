import json,re,polib
a=json.load(open('libreget-323-pending.json'))
# Only the two inspected ranges. Exclude ambiguous or security-sensitive technical labels.
overrides={
 'settings.appearance.accessibility_title':'Tillgänglighet',
 'settings.ai.style_short':'Kort',
 'settings.typography.display_label':'Rubriker',
 'settings.storage.dedupe_stats':'{{objects}} filer lagrade, {{saved}} sparat',
 'librebox.quality_480p':'Medel (480p) – snabb',
 'librebox.formats_presets_label':'Formatförinställning',
 'librebox.timerange_start':'Start',
 'librebox.video_or_list':'Videon ingår i en lista. Vad vill du hämta?',
 'librebox.video_or_list_mix':'Videon ingår i en automatisk mix. Vad vill du hämta?',
 'marketplace.community_badge':'Från gemenskapen',
 'convert.status_complete':'Slutfört',
 'notifications.filter_unread':'Olästa',
 'tools.rename.renamed':'namnändrad',
 'tools.stitch.align_start':'Början',
 'tools.stitch.align_end':'Slutet',
 'tools.exif.taken':'Fotograferat',
 'tools.sysclean.found':'hittade',
 'tools.disk.free':'ledigt',
}
skip=('tools.ctf.','tools.mcp.','tools.ig.publish.token','tools.hosts.','librebox.adv.args_placeholder','librebox.referer_','librebox.cookie_','settings.cookies.','tools.shred.')
done=[];pending=[]
for i,x in enumerate(a):
 k=x['key']
 if i<300 and not k.startswith(skip):
  t=overrides.get(k,x['candidate'])
  pattern=lambda s:sorted(re.findall(r'\{\{[^{}]+\}\}|(?<!\{)\{[^{}]+\}(?!\})|%\(\w+\)s',s))
  assert pattern(x['source'])==pattern(t),(k,t)
  done.append(dict(x,translation=t,review='context-reviewed-local'))
 else:pending.append(x)
for name,data in [('reviewed',done),('pending',pending)]:
 json.dump(data,open('libreget-324-'+name+'.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in done:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['translation']))
p.save('libreget-324-reviewed.po');print(len(done),len(pending))
