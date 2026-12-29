import json,polib
from pathlib import Path
src=json.load(open('live-warning-review-389/scanopy--scanopy.json'))
changes={
'meta_ports_AMQP_description':'Protokoll för köhantering av meddelanden',
'meta_ports_Http_description':'Protokoll för överföring av hypertext',
'meta_ports_Https_description':'Säkert protokoll för överföring av hypertext',
'meta_ports_Ipp_description':'Protokoll för internetutskrift',
'meta_ports_Ldap_description':'Protokoll för åtkomst till katalogtjänster',
'meta_ports_LdpTcp_description':'Bakgrundsprocess för radskrivare (TCP)',
'meta_ports_LdpUdp_description':'Bakgrundsprocess för radskrivare (UDP)',
'meta_ports_Sip_description':'Protokoll för initiering av sessioner',
'meta_ports_Snmp_description':'Enkelt protokoll för nätverkshantering',
'meta_ports_Ssh_description':'Säker skalanslutning',
'topology_tier_spanningTree':'Spännträd',
'topology_tier_spanningTreeVlan':'Spännträd, VLAN {vlan}',
}
plan=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for u in src:
 k=u['context']
 if k not in changes:continue
 assert len(u['source'])==len(u['target'])==1 and not u['approved']
 after=changes.pop(k)
 plan.append(dict(url=u['url'],context=k,source=u['source'][0],before=u['target'][0],after=after))
 po.append(polib.POEntry(msgctxt=k,msgid=u['source'][0],msgstr=after))
assert not changes
Path('scanopy-context-390-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2))
po.save('scanopy-context-390.po')
Path('scanopy-context-390-text.txt').write_text('\n'.join(x['after'] for x in plan))
print('Förslag',len(plan))
