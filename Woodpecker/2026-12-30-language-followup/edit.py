import json,csv,pathlib
root=pathlib.Path(__file__).parent
before=json.loads((root/'baseline.sv.json').read_text())
after=json.loads((root/'baseline.sv.json').read_text())
changes={
 'repo.pipeline.config':'Konfiguration',
 'repo.pipeline.actions.skipped':'Det här steget hoppades över.',
 'repo.pipeline.status.declined':'avvisad',
 'repo.pipeline.agent.no_permission':'Du har inte behörighet att visa agenten för det här arbetsflödet',
 'repo.pipeline.debug.no_permission':'Du saknar behörighet att komma åt felsökningsinformationen',
 'admin.settings.agents.custom_labels.desc':'Anpassade etiketter som agentadministratören anger när agenten startas.',
 'admin.settings.agents.filters.desc':'Agentetiketter som servern kräver för filtrering av arbetsflöden',
}
en=json.loads((root/'en.json').read_text())
with (root/'changes.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['key','source','before','after'])
 for key,value in changes.items():
  parts=key.split('.');a=after;b=before;e=en
  for p in parts[:-1]:a=a[p];b=b[p];e=e[p]
  k=parts[-1];w.writerow([key,e[k],b[k],value]);a[k]=value
(root/'sv.json').write_text(json.dumps(after,ensure_ascii=False,indent=2)+'\n')
print('Updated',len(changes),'strings')
