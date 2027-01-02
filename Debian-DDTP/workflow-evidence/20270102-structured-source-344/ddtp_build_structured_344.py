#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

COMMON=[
 {'intro':'Crypto++ är ett bibliotek för att skapa C++-program som använder kryptografiska algoritmer. Biblioteket använder en Pipes & Filters-arkitektur med omfattande användning av mallar och abstrakta basklasser. De kryptografiska verktygen omfattar:',
  'bullets':[
   'Autentiserade krypteringsscheman (GCM, CCM, EAX)',
   'Snabba strömkrypton (Panama, Sosemanuk, Salsa20, XSalsa20)',
   'AES och kandidater (Rijndael, RC6, MARS, Twofish, Serpent, CAST-256)',
   'Andra symmetriska blockkrypton (IDEA, Triple-DES, Camellia, SEED, RC5, Blowfish, TEA, XTEA, Skipjack, SHACAL-2)',
   'Blockchifferlägen (ECB, CBC, CTS, CFB, OFB, CTR)',
   'Meddelandeautentiseringskoder (VMAC, HMAC, CMAC, CBC-MAC, DMAC, Two-Track-MAC)',
   'Hashfunktioner (SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, Tiger, WHIRLPOOL, RIPEMD-128, RIPEMD-256, RIPEMD-160, RIPEMD-320)',
   'Kryptografi med publika nycklar (RSA, DSA, ElGamal, NR, RW, LUC, LUCELG, DLIES, ESIGN)',
   'Utfyllnadsscheman för system med publika nycklar (PKCS#1, OAEP, PSS, PSSR, EMSA2, EMSA5)',
   'Nyckelöverenskommelsescheman (DH, MQV, LUCDIF, XTR-DH)',
   'Kryptografi med elliptiska kurvor (ECDSA, ECNR, ECIES, ECDH, ECMQV)',
   'Algoritmer för bakåtkompatibilitet (MD2, MD4, MD5, Panama Hash, DES, ARC4, SEAL 3.0, WAKE, WAKE-OFB, DESX, RC2, SAFER, 3-WAY, GOST, SHARK, CAST-128, Square)',
   'Pseudoslumptalsgeneratorer'],
  'tail':'Därtill kommer mycket annat. Alternativa bibliotek är libgcrypt och nettle.'}]
DRAFTS={
 'libcrypto++-dev':dict(source='0e27824a5e1dde2ab17cca59f10020ee50bb290c17d7541f57912fa5694761aa',
  short='Allmänt kryptografibibliotek för utveckling i C++',
  sections=[*COMMON,'Detta paket innehåller huvudfilerna som behövs för utveckling med Crypto++-klassbiblioteket och det statiska biblioteket med stöd för libtool.']),
 'libcrypto++-doc':dict(source='10b187e3bd65d4119da8992cb4d2f683053ab327d44a71af0276179b324c826a',
  short='Allmänt kryptografibibliotek – dokumentation',
  sections=[*COMMON,'Detta paket innehåller HTML-referenshandboken till källkoden.'])
}

def build(row,config):
 if row['source_sha256'] != config['source'] or sha(row['original_short'],row['original_long']) != config['source']:
  raise ValueError('Source revision changed')
 def wrap(t):
  return textwrap.fill(t,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
 parts=[]
 for section in config['sections']:
  if isinstance(section,str):
   parts.append(wrap(section))
   continue
  lines=[wrap(section['intro'])] if section['intro'] else []
  lines += [textwrap.fill(t,79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for t in section['bullets']]
  if section.get('tail'):lines.append(wrap(section['tail']))
  parts.append('\n'.join(lines))
 target='\n .\n'.join(parts)
 problems=structure_issues(row['original_long'],target)
 if problems:raise ValueError((row['package'],problems))
 return dict(row,local_short=config['short'],local_paragraphs=parts,
  structured_candidate_long=target,structured_source_sha256=config['source'],
  structured_candidate_sha256=sha(config['short'],target),advisory_only=True)

def main():
 rows={r['package']:r for r in signed_rows(Path.cwd()) if r['package'] in DRAFTS}
 drafts=[]
 for name,config in DRAFTS.items():
  row=build(rows[name],config)
  row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
  drafts.append(row)
 with Path('DDTP-structured-reviewed-344.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
