"""Conservative checks for observed untranslated prose and agreement errors."""
import re

PATTERNS = (
    (r'\bKarp::\s*Alltid\b|\bvarning\(\)ing\b', 'förvanskat Perl-identifierarnamn'),
    (r'\bArkiv:Extract\b', 'förvanskat modulnamn'),
    (r'\b(?:Caja|MATE|NSS|XML|DTD)-\s+(?!(?:och|eller|samt|respektive)\b)[a-zåäö]', 'mellanslag efter bindestreck'),
    (r'\bPerl (?:moduler|modul|förlängning)\b', 'felaktig svensk sammansättning'),
    (r'\b(?:arkivutdrag|snabbinfoset|snabb infoset)\w*\b', 'felaktig teknisk term'),
    (r'\b(?:manuella sidor|utvecklingshuvudfiler)\b', 'felaktig teknisk term'),
    (r'\b(?:Norsk Nynorsk|stackbacktraces|kärnan klass)\b', 'felaktig svensk formulering'),
    (r'\bfilsystemanvändningskapsyler\b', 'felöversättning av usage caps'),
    (r'\bDenna paket\b', 'fel genus: Denna paket'),
    (r'\bQt-saker\b', 'vag Qt-terminologi behöver granskas'),
    (r'\bgnuddrescue\b', 'projektnamnet ska skrivas GNU ddrescue'),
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

# Exact English copied into a translation is a strong signal when it contains
# ordinary English prose. Product names and identifiers alone are excluded.
ENGLISH_WORDS = set('the a an of for and or with to from is are this that by in on '
                    'library libraries tools utility utilities provides contains '
                    'supports compiler arrays functions package uses using'.split())

def untranslated_parts(row):
    normalize=lambda s: ' '.join(s.split()).casefold()
    paragraphs=lambda s: re.split(r'\n[ \t]*\.[ \t]*\n', s.strip())
    source=[row.get('original_short',''), *paragraphs(row.get('original_long',''))]
    target=[row.get('candidate_short',''), *paragraphs(row.get('candidate_long',''))]
    found=[]
    for i, (a,b) in enumerate(zip(source,target)):
        words=set(re.findall(r'[a-z]+', normalize(a)))
        lines=[line.strip() for line in a.splitlines() if line.strip()]
        # Font family names are proper names and must be preserved verbatim.
        if (row.get('package') == 'fonts-aenigma' and i > 1 and lines
            and all(line.startswith('* ') for line in lines)
            and a.strip() == b.strip()
            and source[1].strip() == 'Fonts included in this package:'
            and target[1].strip() == 'Typsnitt som ingår i paketet:'):
            continue
        # Code examples under an explicit example label must remain verbatim.
        # Preserve internal whitespace, which can be significant in Python.
        if (i > 1 and re.fullmatch(r'(?:example|exempel):', source[i-1].strip(), re.I)
            and re.fullmatch(r'(?:example|exempel):', target[i-1].strip(), re.I)
            and a.strip() == b.strip()
            and re.search(r'(?m)^\s*(?:with|def|from|import|yield|for|if)\b', a)):
            continue
        # Literal code and lists of API symbols under a descriptive label.
        # Dedenting permits DDTSS indentation changes while retaining code structure.
        if i > 1 and source[i-1].strip().endswith(':') and target[i-1].strip().endswith(':'):
            import textwrap
            code = re.match(r'^\s*(?:[$%][\w]+\s*=|print\s+["$]|[A-Za-z_]+\(\))', a)
            symbol_list = (lines and all(re.fullmatch(r'[\w*,. :()]+', line) for line in lines)
                           and all(line.startswith('* ') or line.startswith('_')
                                   or line.split(',')[0].isupper() for line in lines)
                           and re.search(r'\b(?:functions|macros|symbols) are:$', source[i-1].strip(), re.I))
            if ((code and textwrap.dedent(a).strip() == textwrap.dedent(b).strip())
                    or (symbol_list and normalize(a) == normalize(b))):
                continue
        # Parser input examples are literals and must remain in their input language.
        if (i > 0 and lines and all(line.startswith('* ') for line in lines)
            and re.search(r'\bpars(?:e|er|ing)\b.*\b(?:date|time)', row.get('original_short',''), re.I)
            and normalize(a) == normalize(b)):
            continue
        prose=[line for line in lines if not re.match(
            r'^(?:>>>|\$|https?://|from\s+\S+\s+import\b|import\s+|'
            r'[\w.]+\s*=|[\w:]+->|\*\s+\S+$)', line)]
        prose_words=set(re.findall(r'[a-z]+', normalize(' '.join(prose))))
        english=prose_words & ENGLISH_WORDS
        likely_prose=(len(english)>=1 and len(prose_words)>=3 if i==0
                      else len(english)>=2 and len(prose_words)>=4)
        if normalize(a) and normalize(a)==normalize(b) and likely_prose:
            found.append('oförändrad engelsk text i ' + ('kortbeskrivningen' if i==0 else f'stycke {i}'))
    if re.search(r'(?:^\s*|[.!?]\s+|\n\s*)(?:Parses|Provides|Includes|Supports|Contains)\s+'
                 r'(?:the|a|an|http|data|tools|support|functions|libraries)\b',
                 row.get('candidate_long',''), re.I):
        found.append('engelsk meningsinledning i långbeskrivningen')
    return found

def technical_false_friends(row):
    """Check concrete mistranslations in the corresponding source paragraph."""
    split=lambda s:re.split(r'\n[ \t]*\.[ \t]*\n',s.strip())
    # URL paths are identifiers, not prose. Other checks still validate the
    # literal URLs against the source.
    prose=lambda s:re.sub(r'https?://[^\s<>]+','',s,flags=re.I)
    source=[row.get('original_short',''), *split(row.get('original_long',''))]
    target=[row.get('candidate_short',''), *split(row.get('candidate_long',''))]
    rules=((r'\bone[- ]time(?:\s+or\s+static)?\s+passwords?\b',r'\ben gång\s+(?:eller|statiska|lösenord)',
            'one-time passwords avser engångslösenord'),
           (r'\bpackage(?:d)?\b',r'\bpaketering\s+installerar\b',
            'package avser här paketet'),
           (r'\bcredentials\b',r'\bcredentials\b',
            'engelska credentials behöver svensk terminologigranskning'),
           (r'\bUSB tokens\b',r'\bUSB tokens\b',
            'USB tokens behöver svensk terminologigranskning'),
           (r'\bthreading\b',r'\bgängning(?:en|ar)?\b',
            'threading avser trådning eller Python-modulen threading'),
           (r'\bservers and clients\b',r'\bkunder(?:na)?\b',
            'clients i serverkontext avser klienter'))
    return [reason for en,sv in zip(source,target) for a,b,reason in rules
            if re.search(a,prose(en),re.I) and re.search(b,prose(sv),re.I)]

def issues(row):
    text=row.get('candidate_short','')+'\n'+row.get('candidate_long','')
    problems=[reason for pattern,reason in PATTERNS if re.search(pattern,text,re.I)]
    problems.extend(untranslated_parts(row))
    problems.extend(technical_false_friends(row))
    source=row.get('original_short','')+'\n'+row.get('original_long','')
    # These are observed false translations. Restrict checks to the matching
    # source terminology so ordinary Swedish uses are left alone.
    source_target_checks = (
        (r'\bone.shot imports?\b', r'\ben enda bild\b',
         'one-shot import avser engångsimport'),
        (r'\bWine\b', r'\bVin\b', 'Wine är ett produktnamn'),
        (r'\batomic call\b', r'\batomsamtal\b', 'atomic call avser ett atomärt anrop'),
        (r'\bpolll?\(2\)', r'\bpolly\(2\)', 'funktionsnamnet poll(2) ska bevaras'),
        (r'\bgobject-introspection\b', r'\b(?:trolldjur|gubject)\b',
         'gobject-introspection är ett projektnamn'),
        (r'\bstateful firewall\b', r'\bstatlig\w* brandvägg',
         'stateful avser tillståndsbevarande'),
        (r'\bconcurrency\b', r'\bkonverger\w*',
         'concurrency avser samtidighet'),
        (r'\bpickle\b', r'\bgurka\b', 'pickle är ett Python-namn'),
        (r'\bheader files\b', r'\bsidhuvudfiler\w*', 'header files avser headerfiler'),
        (r'\bnewsbeuter\b', r'\bnyhetsbeuter\b', 'newsbeuter är ett programnamn'),
        (r'\bOpenID\b', r'\bOpenID-decentraliserat\b',
         'OpenID ska inte fogas till felböjt adjektiv'),
        (r'\bimage viewer\b', r'\bGTK\+\s+bildvisning\b',
         'image viewer avser en bildvisare'),
        (r'\bcomputer vision library\b', r'\bdatorseende bibliotek\b',
         'bibliotek för datorseende behöver svensk sammansättning'),
        (r'\bStandard Template Library\b', r'\bStandard Mall Library\b',
         'namnet på C++-biblioteket ska bevaras'),
        (r'\bsupport(?:ed)? devices\b', r'\bsupportenheter\b',
         'avser enheter som stöds'),
        (r'\bprogramming API\b', r'\bprogrammerings API\b',
         'programmeringsgränssnitt ska skrivas samman'),
        (r'\bMariaDB compatibility\b', r'\bMariaDB kompatibilitet\b',
         'MariaDB-kompatibilitet ska skrivas med bindestreck'),
        (r'\bnative (?:methods|libraries|component)\b', r'\binfödda?\b',
         'native avser här plattformsberoende kod'),
        (r'\b(?:development )?headers?\b', r'\bwraster\.h-huvud(?:et)?\b',
         'header avser en headerfil'),
        (r'\bEnlightenment Foundation Libraries\b', r'\bUpplysningsstiftelsens\b',
         'Enlightenment Foundation Libraries är ett projektnamn'),
        (r'\b(?:meta-analytical|forest|GOSH) plots\b', r'\btomter\b',
         'plots avser diagram'),
        (r'\b(?:home|cable)\b.*\brouters?\b', r'\bhemannonser\b',
         'home routers avser routrar i hemmet'),
        (r'\bslurping\b', r'\bsluddringsmetoder\b',
         'slurping avser inläsning av hela resultatet'),
        (r'\b(?:call|calling)\b.*\b(?:method|isa|triggers)\b',
         r'\b(?:ringa|ringa till)\b', 'metoder och utlösare anropas'),
        (r'\bCairo\b', r'\bKairos\b', 'Cairo är bibliotekets namn'),
        (r'\bVamp\b', r'\bvampyrvärdar\b', 'Vamp är ett produktnamn'),
        (r'\bscatter plots\b', r'\b(?:3D-)?spridare\b', 'scatter plots avser spridningsdiagram'),
        (r'\brunning kernel\b', r'\blöpande kärna\b', 'running kernel avser en kärna som körs'),
        (r'\bstatement handles\b', r'\buttalande handtag\b', 'statement handles avser satshandtag'),
        (r'\breader and writer\b', r'\bläsare och författare\b', 'reader and writer avser läsning och skrivning'),
        (r'\bhash table\b', r'\bhaschbord(?:et|en)?\b', 'hash table avser en hashtabell'),
        (r'\b(?:fitted (?:point process )?models|models are fitted|models can be fitted)\b',
         r'\bmonter(?:ad|ade|at|as)\b', 'statistical fitting avser modellanpassning'),
        (r'\bdependence on marks\b', r'\bvarumärken\b',
         'marks i punktprocesser avser markeringar'),
        (r'\b(?:residual plots|Q-Q plots)\b', r'\b(?:restytor|Q-Q-ytor)\b',
         'plots avser diagram'),
        (r'\bwrapper\b', r'\bR-omslag\b', 'wrapper avser ett gränssnitt'),
        (r'\b(?:plots|plotting|plots? in)\b', r'\btomter\b',
         'plots avser diagram'),
        (r'\bfitting functions\b', r'\bmonteringsfunktioner\b',
         'statistical fitting avser modellanpassning'),
        (r'\bmaximum likelihood estimates\b', r'\bmaximala sannolikhetsberäkningar\b',
         'maximum likelihood estimates avser skattningar'),
        (r'\bnovelty detection\b', r'\bnybörjardetektering\b',
         'novelty detection avser upptäckt av nya mönster'),
        (r'\bR-squared\b', r'\bR-skarvat\b', 'felöversättning av R-squared'),
        (r'\bSnapcast client\b', r'\bklientName\b', 'felaktigt tillägg i klientnamnet'),
        (r'\bCyrus mail system\b', r'\bCyrus postsystem\b',
         'mail system avser ett e-postsystem'),
        (r'\bTom.s Obvious Markup Language\b', r"Tom.s Uppenbara Markup Language",
         'egennamnet Tom’s Obvious Markup Language ska bevaras'),
        (r'\bthread(?:ing)?\b', r'\bgängmodell\w*', 'threading avser trådar'),
        (r'\bgain control\b', r'\bvinstkontroll\w*', 'gain control avser förstärkningsreglering'),
        (r'\bprogress bar\b', r'\bförloppstangent\w*', 'progress bar är en förloppsindikator'),
        (r'\bunivariate\b', r'\bunik(?:a|t)?\b', 'univariate betyder univariat'),
        (r'\bDataTables\b', r'\bDatatabeller\b', 'biblioteksnamnet DataTables ska bevaras'),
        (r'\bttkthemes\b', r'\bttktemas\b', 'paketnamnet ttkthemes ska bevaras'),
        (r'\btrust region\b', r'\bförtroende region\b', 'felöversättning av trust region'),
        (r'\bfeature engineering\b', r'\bfunktionstekni[ks]\w*', 'felöversättning av feature engineering'),
        (r'\brout(?:e|es|ing)\b', r'\brouting\s+(?:dem|varningarna)\b', 'routing behöver svensk verbform'),
        (r'\bJupyter notebook\b|\bPython 3 notebooks\b', r'\bbärbara datorer\b',
         'notebooks avser anteckningsböcker'),
        (r'\bBioconductor\b', r'\bbioledare\b', 'egennamnet Bioconductor ska bevaras'),
        (r'\b(?:Ecore|Eio)\b', r'\b(?:händelse loopar|timers val|gängad I/O)\b',
         'felaktig översättning av Ecore-terminologi'),
        (r'\b(?:Java|ANSI)\b', r'\b(?:Java bibliotek|ANSI flyktsekvenser)\b',
         'felaktig svensk sammansättning'),
    )
    for source_pattern, target_pattern, reason in source_target_checks:
        if re.search(source_pattern, source, re.I) and re.search(target_pattern, text, re.I):
            problems.append(reason)
    identifiers=set(re.findall(r'\b[A-Za-z_]\w*(?:::[A-Za-z_]\w*)+', source))
    for identifier in sorted(identifiers):
        if identifier not in text:
            problems.append('saknat identifierarnamn: '+identifier)
    for identifier in sorted(set(re.findall(r'\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+\b', source))):
        # Dictionary language labels are descriptive locale names in this context.
        if (identifier.lower() in ('english_american', 'english_british', 'portuguese_brazilian')
            and (re.search(r'\bdictionary\b', source, re.I)
                 or re.search(r'\blanguage package\b', row.get('original_short',''), re.I))):
            continue
        # The source of this package misspells bcrypt_pbkdf as bcrypt_pdkfd.
        if (row.get('package') == 'ruby-bcrypt-pbkdf' and identifier == 'bcrypt_pdkfd'
                and 'bcrypt_pbkdf' in text):
            continue
        if identifier not in text:
            problems.append('saknad kodidentifierare: '+identifier)
    if (re.search(r'\bnon[- ]developers likely have little use\b', source, re.I)
            and re.search(r'\bUtvecklare\s+har\s+sannolikt\s+liten\s+nytta\b', text)):
        problems.append('icke-utvecklare har översatts som utvecklare')
    if (re.search(r'\bdevelopment headers\b', source, re.I)
            and re.search(r'\b(?:utvecklingshuvudfiler(?:na)?|utvecklingsrubriker(?:na)?)\b', text, re.I)):
        problems.append('development headers bör översättas med headerfiler')
    if (re.search(r'\bsandboxed image loaders\b', source, re.I)
            and not re.search(r'bild(?:inläs|läs|ladd)', text, re.I)):
        problems.append('bildinläsare saknas i översättningen')
    return problems
