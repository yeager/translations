"""Conservative checks for observed untranslated prose and agreement errors."""
import re

PATTERNS = (
    (r'\bKarp::\s*Alltid\b|\bvarning\(\)ing\b', 'förvanskat Perl-identifierarnamn'),
    (r'\bArkiv:Extract\b', 'förvanskat modulnamn'),
    (r'\b(?:Caja|MATE|NSS|XML|DTD)-\s+[a-zåäö]', 'mellanslag efter bindestreck'),
    (r'\bPerl (?:moduler|modul|förlängning)\b', 'felaktig svensk sammansättning'),
    (r'\b(?:arkivutdrag|snabbinfoset|snabb infoset)\w*\b', 'felaktig teknisk term'),
    (r'\b(?:manuella sidor|utvecklingshuvudfiler)\b', 'felaktig teknisk term'),
    (r'\b(?:Norsk Nynorsk|stackbacktraces|kärnan klass)\b', 'felaktig svensk formulering'),
    (r'\bfilsystemanvändningskapsyler\b', 'felöversättning av usage caps'),
    (r'\bDenna paket\b', 'fel genus: Denna paket'),
    (r'\bC\+\+ bindings\b', 'oöversatt bindings i rubrik'),
    (r'\bsample code\b', 'oöversatt sample code'),
    (r'\bCamera Kalibreringsbiblioteket\b', 'blandad terminologi'),
    (r'\bMachine Learning bibliotek\b', 'blandad terminologi'),
    (r'\bDescriptor Extraction bibliotek\b', 'blandad terminologi'),
    (r'\bskalbar med flera kärnor CPU\b', 'felaktig ordföljd'),
    (r'\bHemlig butik\b|\bpalettquantization\b|\bfullt presenterade\b',
     'felöversatt teknisk term'),
    (r'\bGnuPG gjorde det enkelt\b|\butvecklingsrubriker\b',
     'förvanskat produktnamn eller teknisk term'),
    (r'\bX11-\s*raderingsbibliotek\b', 'felöversättning av rasterisering'),
)
def issues(row):
    text=row.get('candidate_short','')+'\n'+row.get('candidate_long','')
    problems=[reason for pattern,reason in PATTERNS if re.search(pattern,text,re.I)]
    source=row.get('original_short','')+'\n'+row.get('original_long','')
    identifiers=set(re.findall(r'\b[A-Za-z_]\w*(?:::[A-Za-z_]\w*)+', source))
    for identifier in sorted(identifiers):
        if identifier not in text:
            problems.append('saknat identifierarnamn: '+identifier)
    if (re.search(r'\bdevelopment headers\b', source, re.I)
            and re.search(r'\b(?:utvecklingshuvudfiler|utvecklingsrubriker)\b', text, re.I)):
        problems.append('development headers bör översättas med headerfiler')
    if (re.search(r'\bsandboxed image loaders\b', source, re.I)
            and not re.search(r'bild(?:inläs|läs|ladd)', text, re.I)):
        problems.append('bildinläsare saknas i översättningen')
    return problems
