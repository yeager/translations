# Reviewed protocol names, literal examples, paths, and numeric defaults.
import pathlib,json
D=pathlib.Path(__file__).parent
s=json.loads((D/'scanopy-source-current.json').read_text())
keep={'/','2375','-----BEGIN CERTIFICATE-----','/var/run/docker.sock','9339','gnmi-user','scanopy@example.com','qemu:///system','/run/podman/podman.sock','8006','scanopy@pve!discovery','custom-community-string','MD5','SHA-1','SHA-256','AES-128','AES-256','DES','snmp-user','SHA256:…','22','scanopy','/usr/local/bin/scanopy-inventory.sh','Windows','60','443','default','9','01:23:45:67:89:ab','90','50','2','15','3','21600','200','500'}
special={"(all sites)":"(alla platser)","(default)":"(standard)","(host's subnet broadcast)":"(värdens undernäts broadcastadress)","Linux, macOS or BSD":"Linux, macOS eller BSD"}
out={}
for k,x in s.items():
 if k.startswith('meta_') and ('_placeholder' in k or '_option_' in k):
  if x in keep or x in special or 'placeholderBy_' in k:
   out[k]=special.get(x,x)
(D/'scanopy-examples.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('reviewed literal examples',len(out))
