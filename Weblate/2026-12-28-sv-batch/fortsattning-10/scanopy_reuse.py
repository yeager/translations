import json,collections,pathlib
D=pathlib.Path(__file__).parent
s=json.loads((D/'scanopy-source-current.json').read_text())
v=json.loads((D/'scanopy-reviewed.json').read_text())
r=collections.defaultdict(set)
for k,t in v.items():r[s[k]].add(t)
# Only explicitly reviewed source labels with compatible metadata contexts.
approved={'Application','Host','Ungrouped','Hypervisor','Password','Site','Windows','API Key','Unknown','Access Control','LLDP','Network','Rescan','Containers','Dependency','Protocol','Service','Tag','Category','Name','IP Address','Port','Assignments','Beta','Created','Credential Type','Daemon OS','Description','Integration','Targets','Unofficial API','Expires','Enabled','Maintainer','Operating system','Status','Color','Source','Duration','Last run','Progress','Warnings','Hostname','IP Addresses','Interfaces','MAC Address','Manufacturer','Model','Network Tier','Ports','Serial Number','Services','Software Revision','Contact','Location','Interface','Permissions','License key','Last check-in','Non-production','IP Address Bindings','Port Bindings','Subnets','VLANs','CIDR','Utilization','Tag order','Icon','Tag Group','Type','Sites','User','Email','System','Onboarding Call','Access','Discovery','Virtualization','Dependencies','Account','Scans','Servers','Billing','Support','Hosts','Tags','Workloads'}
out={k:next(iter(r[x])) for k,x in s.items() if k not in v and k.startswith('meta_') and (k.endswith('_name') or k.endswith('_label')) and x in approved and len(r[x])==1}
(D/'scanopy-reuse.tsv').write_text(''.join(f'{k}|{t}\n' for k,t in out.items()))
print('context-compatible labels',len(out))
