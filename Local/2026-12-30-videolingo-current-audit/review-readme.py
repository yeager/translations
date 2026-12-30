from pathlib import Path
import difflib,re,subprocess
r=Path(__file__).parent
old=(r/'pr-readme.md').read_text()
s=old
fix={
'Delning av undertexter med NLP och AI':'Segmentering av undertexter med NLP och AI',
'Delning av undertexter med inställbara längdgränser':'Segmentering av undertexter med inställbara längdgränser',
'Detaljerad loggning, och arbetet kan återupptas':'Detaljerad loggning och möjlighet att återuppta arbetet',
'Sökruta för modeller som hämtar leverantörens hela modellista via API':'Sök och filtrera bland leverantörens modeller, som hämtas automatiskt via API',
'eller välj ElevenLabs eller MAI-Transcribe-2':'eller välj ElevenLabs Scribe v3 eller MAI-Transcribe-2',
'WhisperX ingår inte i installationen; följ [WhisperX (manuell installation)]':'WhisperX är en valfri motor som installationsprogrammet kan lägga till. Se [WhisperX (valfritt)]',
'F5-TTS och en egen adapter':'F5-TTS, ModelBest VoxCPM och en egen adapter',
'Priserna hos OpenLux finns i installationsguiden.':'Priserna för OpenLux som förmedlingstjänst finns i installationsguiden.',
'[English](/docs/pages/docs/start.en-US.md) | [中文](/docs/pages/docs/start.zh-CN.md)':'[English](https://docs.videolingo.io/en-US/docs/start) | [中文](https://docs.videolingo.io/docs/start). Källguiderna finns också i projektet på [engelska](/docs/pages/docs/start.en-US.md) och [kinesiska](/docs/pages/docs/start.zh-CN.md)',
'https://github.com/Qwen/Qwen3-ASR':'https://github.com/QwenLM/Qwen3-ASR',
}
for a,b in fix.items():
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
(r/'README.sv.proposed.md').write_text(s)
(r/'readme-followup.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='a/translations/README.sv.md',tofile='b/translations/README.sv.md')))
repo=Path(Path('/tmp/videolingo-review-path').read_text().strip())
paths=set(re.findall(r'\]\((/[^)#]+)\)',s))|set(re.findall(r'(?:src|href)="(/[^"#]+)"',s))
missing=[]
for p in sorted(paths):
 if p=='/translations/README.sv.md':continue
 if subprocess.run(['git','-C',str(repo),'cat-file','-e','HEAD:'+p.lstrip('/')],capture_output=True).returncode:missing.append(p)
print('Internal paths',len(paths),'missing',missing)
assert not missing
# Code blocks must remain identical.
assert re.findall(r'```.*?```',old,re.S)==re.findall(r'```.*?```',s,re.S)
