import pathlib,json,collections,re
D=pathlib.Path(__file__).parent
src=json.loads((D/'scanopy-source-current.json').read_text())
vals=dict(x.split('|',1) for x in (D/'scanopy-reviewed.tsv').read_text().splitlines())
vals.update({'common_'+k:v for k,v in (x.split('|',1) for x in (D/'scanopy-common.tsv').read_text().splitlines())})
if (D/'scanopy-settings.tsv').exists():
 vals.update({'settings_'+k:v for k,v in (x.split('|',1) for x in (D/'scanopy-settings.tsv').read_text().splitlines())})
if (D/'scanopy-extra.tsv').exists():
 vals.update(dict(x.split('|',1) for x in (D/'scanopy-extra.tsv').read_text().splitlines()))
if (D/'scanopy-reuse.tsv').exists():
 vals.update(dict(x.split('|',1) for x in (D/'scanopy-reuse.tsv').read_text().splitlines()))
if (D/'scanopy-meta-names.tsv').exists():
 names=dict(x.split('|',1) for x in (D/'scanopy-meta-names.tsv').read_text().splitlines())
 vals.update({k:names[x] for k,x in src.items() if k.startswith('meta_') and k.endswith('_name') and k not in vals and x in names})
if (D/'scanopy-meta-labels.tsv').exists():
 labels=dict(x.split('|',1) for x in (D/'scanopy-meta-labels.tsv').read_text().splitlines())
 vals.update({k:labels[x] for k,x in src.items() if k.startswith('meta_') and k.endswith('_label') and k not in vals and x in labels})
for file,prefix in [('scanopy-device-desc.tsv','meta_device_types_'),('scanopy-interface-desc.tsv','meta_interface_types_'),('scanopy-subnet-desc.tsv','meta_subnet_types_')]:
 if (D/file).exists():
  for line in (D/file).read_text().splitlines():
   k,t=line.split('|',1); vals[prefix+k+'_description']=t
if (D/'scanopy-meta-desc.tsv').exists():
 section=None
 for line in (D/'scanopy-meta-desc.tsv').read_text().splitlines():
  if line.startswith('['):section=line[1:-1];continue
  k,t=line.split('|',1);vals['meta_'+section+'_'+k+'_description']=t
if (D/'scanopy-ui-more.tsv').exists():
 vals.update(dict(x.split('|',1) for x in (D/'scanopy-ui-more.tsv').read_text().splitlines()))
if (D/'scanopy-multiline.json').exists():
 vals.update(json.loads((D/'scanopy-multiline.json').read_text()))
if (D/'scanopy-port-descriptions.tsv').exists():
 ports=dict(x.split('|',1) for x in (D/'scanopy-port-descriptions.tsv').read_text().splitlines())
 vals.update({k:ports[x] for k,x in src.items() if k.startswith('meta_ports_') and k.endswith('_description') and x in ports})
if (D/'scanopy-field-text.tsv').exists():
 fields=dict(x.split('|',1) for x in (D/'scanopy-field-text.tsv').read_text().splitlines())
 vals.update({k:fields[x] for k,x in src.items() if k.startswith('meta_') and k.endswith(('_helpText','_transportNote')) and x in fields and k not in vals})
if (D/'scanopy-issue-sentences.tsv').exists():
 for line in (D/'scanopy-issue-sentences.tsv').read_text().splitlines():
  k,t=line.split('|',1);vals['meta_warning_codes_'+k+'_issueSentence']=t
if (D/'scanopy-other-text.tsv').exists():
 other=dict(x.split('|',1) for x in (D/'scanopy-other-text.tsv').read_text().splitlines())
 vals.update({k:other[x] for k,x in src.items() if k.startswith('meta_') and x in other and k not in vals})
if (D/'scanopy-examples.json').exists():
 vals.update(json.loads((D/'scanopy-examples.json').read_text()))
pat=r'\{[^{}]+\}|%[A-Za-z_][\w]*%|<[^<>]+>'
for k,v in vals.items():
 assert k in src and k!='$schema',k
 assert collections.Counter(re.findall(pat,src[k]))==collections.Counter(re.findall(pat,v)),k
(D/'scanopy-reviewed.json').write_text(json.dumps(vals,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(vals))
