"""Version arabe des supports de maths. SOUTIEN_LANGUE=ar : chaque texte affiché passe par tr(), au moment où il est écrit.
Clés : le paragraphe français, morceaux de couleurs différentes séparés par « ‖ ». Une phrase absente est cherchée sous sa forme à trous (nombres → #), puis phrase par phrase.
Les nombres et les calculs se lisent de gauche à droite, avec les chiffres 0 à 9, comme dans les manuels marocains."""
import os, re, json, atexit, glob
AR = os.environ.get('SOUTIEN_LANGUE') == 'ar'
ICI = os.path.dirname(os.path.abspath(__file__)); D = {}; MANQUE = {}
nrm = lambda t: re.sub(r'\s+', ' ', re.sub('…+', '…', t).replace('\u00a0', ' ').replace('’', "'")).strip()
if AR:
    for f in sorted(glob.glob(ICI + '/ar/*.tsv')):
        for l in open(f, encoding='utf8'):
            if '\t' in l: a, b = l.rstrip('\n').split('\t')[:2]; D[nrm(a)] = b.strip() if b.strip() else None
    D = {k: v for k, v in D.items() if v}; SEG = {}
    for k, v in list(D.items()):
        if '‖' in k: SEG.setdefault(k.count('‖'), []).append((k.split('‖'), v.split('‖'))); D.setdefault(nrm(k.replace('‖', '')), re.sub(' +', ' ', v.replace('‖', ' ').replace(' .', '.')))
NB = r'\d+(?:[ \u00a0]\d{3})*(?:,\d+)?'
UN = r'(?:DH|km|hm|dam|dm|cm|mm|m|kg|hg|dag|dg|cg|mg|g|h|min|s|hL|daL|dL|cL|mL|L|t|q|km²|hm²|dam²|m²|dm²|cm²|mm²|cm³|dm³|m³|MA|FR)'
LAT = re.compile(r'[A-Za-zÀ-ÿœŒ]'); ARA = re.compile('[\u0600-\u06ff]')
def neutre(t):
    """Rien à traduire : calculs, unités, symboles."""
    return not LAT.search(re.sub(rf'(?<![A-Za-zÀ-ÿ]){UN}(?![A-Za-zÀ-ÿ])', '', t))
def motif(t): return re.sub(NB, '#', t)
def _un(t):
    k = nrm(t)
    if not k or ARA.search(k) or neutre(k): return t
    if k in D: return D[k]
    m = motif(k)
    if m in D:
        v = re.findall(NB, k); r = D[m]; i = iter(v)
        return re.sub(r'#(\d)', lambda q: v[int(q[1]) - 1], r) if re.search(r'#\d', r) else re.sub('#', lambda _: next(i), r)
NOMS = {'أعشار': 'عشرا', 'أسباع': 'سبعا', 'وحدات': 'وحدة', 'عشرات': 'عشرة', 'مئات': 'مئة', 'آلاف': 'ألف', 'دقائق': 'دقيقة', 'ثوان': 'ثانية', 'ساعات': 'ساعة', 'أيام': 'يوما', 'دراهم': 'درهما', 'تمارين': 'تمرينا', 'شرائح': 'شريحة', 'بطيقات': 'بطيقة', 'بطاقات': 'بطاقة', 'مكعبات': 'مكعبا', 'قضبان': 'قضيبا', 'أجزاء': 'جزءا', 'متعلمين': 'متعلما', 'تلاميذ': 'تلميذا', 'أقلام': 'قلما', 'كتب': 'كتابا', 'أسئلة': 'سؤالا', 'أجوبة': 'جوابا', 'أوراق': 'ورقة', 'علب': 'علبة', 'مربعات': 'مربعا', 'خانات': 'خانة', 'أرقام': 'رقما', 'أكياس': 'كيسا', 'قطع': 'قطعة', 'صفوف': 'صفا', 'مجموعات': 'مجموعة', 'كرات': 'كرة', 'حلويات': 'حلوى', 'دفاتر': 'دفترا', 'تذاكر': 'تذكرة', 'بيضات': 'بيضة', 'خبزات': 'خبزة', 'نقط': 'نقطة', 'أضلاع': 'ضلعا', 'أشخاص': 'شخصا', 'أصدقاء': 'صديقا', 'كؤوس': 'كأسا', 'زليجات': 'زليجة', 'أتساع': 'تسعا', 'أرباع': 'ربعا', 'أخماس': 'خمسا', 'أيام': 'يوما', 'كراس': 'كرسيا', 'مثلثات': 'مثلثا'}
PLUR = {v: k for k, v in NOMS.items()} | {'درهم': 'دراهم', 'يوم': 'أيام', 'جزء': 'أجزاء', 'متعلم': 'متعلمين', 'تلميذ': 'تلاميذ', 'مكعب': 'مكعبات', 'كتاب': 'كتب', 'قلم': 'أقلام', 'سؤال': 'أسئلة', 'تمرين': 'تمارين', 'مربع': 'مربعات'}
def accord(t):
    """Nom compté : pluriel de 3 à 10, singulier au-delà."""
    t = re.sub(r'(?<![\d,/])([12])[ \u00a0]مرات(?![\u0621-\u064a])', lambda m: 'مرة واحدة' if m[1] == '1' else 'مرتان', t)
    def f(m):
        n = m[1].replace('\u00a0', '').replace(' ', '')
        if ',' in n: return m[0]
        n = int(n); w = m[3]; r = n % 100
        p = PLUR.get(w, w); g = NOMS.get(p, w)
        return m[1] + m[2] + (p if 3 <= r <= 10 else g if r > 10 else g.removesuffix('ا') if g != w and (n == 1 or n > 10) or w in PLUR and n > 10 else w)
    return re.sub(rf'(?<![\d,/])({NB})([ \u00a0])([\u0621-\u064a]+)(?![\u0621-\u064a])', f, t)
LET = dict(zip('abcdefgh', 'أبجدهوزح'))
def decoupe(k):
    """Phrases d'un texte ; une citation « … » reste entière."""
    out, cur, q = [], '', 0
    for i, c in enumerate(k):
        q += (c == '«') - (c == '»'); cur += c
        if q == 0 and (c in '.?!…' or c == '»' and k[max(0, i - 2):i].strip()[-1:] in '.?!…') and re.match(r' (?:[A-ZÀÉÊ«\d]|[a-h]\. )', k[i + 1:i + 5]) and not re.fullmatch(r' ?[a-h]\.', cur): out.append(cur.strip()); cur = ''
    return out + ([cur.strip()] if cur.strip() else [])
def resout(t):
    """Traduction complète, ou (None, textes manquants)."""
    k = nrm(t)
    if re.fullmatch('[a-f]', k): return LET[k], []          # g et h restent des unités
    r = _un(t)
    if r is not None: return r, []
    def suite(parts, sep):
        R = [resout(x) for x in parts]; m = [y for _, z in R for y in z]; return (None, m) if m else (sep.join(r for r, _ in R), [])
    if '\n' in t: return suite(t.split('\n'), '\n')
    if '‖' in k:
        P = k.split('‖')
        for a, b in SEG.get(len(P) - 1, []):
            if all(x == y or x == '…' for x, y in zip(P, a)): return '‖'.join('…' if x == '…' else z for x, z in zip(P, b)), []
        if P[0].rstrip().endswith(':') or P[0].startswith('MA '): r = suite([x for x in P], '‖'); return r
        return None, [k]
    m = re.match(r'^([a-h])([.)]?) (.+)$', k)
    if m: r, z = resout(m[3]); return (f'{LET[m[1]]}{m[2] or ":"} {r}', []) if r else (None, z)
    m = re.match(r'^(\d+)([.)]) (.+)$', k)
    if m: r, z = resout(m[3]); return (f'{m[1]}{m[2]} {r}', []) if r else (None, z)
    m = re.match(r'^((?:MA )?\d+[ABC]?)(?:, ([a-h]))? : (.+)$', k)
    if m: r, z = resout(m[3]); return (f'{m[1]}{"، " + LET[m[2]] if m[2] else ""}: {r}', []) if r else (None, z)
    if re.fullmatch(r'\d+[ABC], [a-h]\.?', k): return k[:-1].replace(', ' + k.rstrip('.')[-1], '، ' + LET[k.rstrip('.')[-1]]) if k[-1] == '.' else k, []
    if re.fullmatch(r'(MA|FR) \d+', k) or re.fullmatch(r'\d+[ABC]\.?', k): return k, []
    if k[0] == '«' and k[-1] == '»' and k.count('«') == 1: r, z = resout(k[1:-1].strip()); return (f'«\u00a0{r}\u00a0»', []) if r else (None, z)
    for sep, s2 in ((' ; ', '؛ '), (' · ', ' · ')):
        if sep in k: return suite(k.split(sep), s2)
    P = decoupe(k)
    if len(P) > 1: return suite(P, ' ')
    if k[-1] == '.' and _un(k[:-1]) is not None: return _un(k[:-1]) + '.', []
    if ' : ' in k:
        a, b = k.split(' : ', 1); x = _un(a)
        if x is not None:
            y, _ = resout(b)
            if y is None and k[-1] == '.': y, _ = resout(b[:-1]); y = y and y + '.'
            if y: return f'{x}: {y}', []
    return None, [k]
LATIN = set()          # noms propres laissés tels quels
def tr(t, note=True):
    if not AR or not isinstance(t, str): return t
    if t in LATIN: return t
    if len(t) > 3 and re.fullmatch(rf'(?:[\d \u00a0+−×÷=<>≈,/()%²]|(?<![A-Za-z])(?:{UN})(?![A-Za-z]))+\.', t): return t[:-1]          # un calcul ou un nombre seul : pas de point final
    r, z = resout(t)
    if r is not None:
        p, q = re.findall('…+', t), re.findall('…+', r)          # longueur des pointillés à remplir
        if len(p) == len(q) and p != q: i = iter(p); r = re.sub('…+', lambda _: next(i), r)
        return accord(r)
    if note:
        for k in z: m = motif(k); MANQUE.setdefault(m if m != k and '‖' not in k else k, k)
    return t
LRM, RLM = '\u200e', '\u200f'
def bidi(t):
    """Garde les calculs de gauche à droite dans un paragraphe arabe."""
    if not ARA.search(t): return t
    t = t.replace('« ', '«\u00a0').replace(' »', '\u00a0»'); S = '[ \u00a0]'; DU = rf'\dAEP|\d+:\d\d(?:-\d+:\d\d)?|\d{{4}}-\d{{4}}|\d+{S}h{S}(?:\d+|…+)(?:{S}min(?![A-Za-z]))?|\d+{S}min{S}\d+{S}s(?![A-Za-z])'          # heures et durées : 8 h 40, 1 h 30 min
    ND = rf'(?:{NB}(?:/(?:{NB}|…+))?|…+/{NB})'; A = rf'(?:{DU}|{ND}|…+|\?|{UN}(?![A-Za-z]))'
    def f(m): s = re.sub(rf'(?<=\d) (?=\d{{3}}(?!\d)|{UN}(?![A-Za-z]))|(?<=h) (?=\d)', '\u00a0', m[0]); s = s.replace(' ', '\u00a0') if len(s) <= 18 else s; return LRM + re.sub(r'([ \u00a0]?[+−×÷=<>≈:/][ \u00a0]?|(?<=\d)-(?=\d)|[ \u00a0])', LRM + r'\1' + LRM, s) + LRM if re.search(r'[^\d]', s) else s
    f0 = f; f = lambda m: RLM + f0(m) + RLM
    t = re.sub(rf'(?:{DU}|{ND}(?:[ \u00a0]?{UN}(?![A-Za-z²³]))?)(?:[ \u00a0]?[+−×÷=<>≈][ \u00a0]?{A}(?:[ \u00a0]{UN}(?![A-Za-z²³]))?)*', f, t)
    t = re.sub(rf'\b((?:MA|FR)[ \u00a0]){RLM}?(\d+){RLM}?', lambda m: RLM + LRM + m[1] + m[2] + LRM + RLM, t); t = re.sub(rf'{RLM}?(\d+){RLM}?([ABC])(?![A-Za-z])', lambda m: RLM + LRM + m[1] + m[2] + LRM + RLM, t)
    return re.sub(RLM + '+', RLM, re.sub(LRM + '+', LRM, t))
def droite(paras):
    """Vrai si le paragraphe se lit de droite à gauche."""
    return bool(ARA.search(paras))
def runs(rs):
    """Traduit un paragraphe donné en morceaux [(texte, style)]."""
    if not AR: return rs
    L = [(r, {}) if isinstance(r, str) else (r[0], r[1]) for r in rs]; T = [t for t, _ in L]
    if len(L) == 1: v = [tr(T[0])]
    else:
        v = tr('‖'.join(T)).split('‖')
        if len(v) == len(T): v = [t if re.fullmatch('…+', t.strip()) else x for t, x in zip(T, v)]
        if len(v) != len(T): raise ValueError(f'morceaux : {T} -> {v}')
        if v[-1].endswith('.') and not v[-1].endswith('..') and not any(ARA.search(x) or re.search('[A-Za-z]', x) for x in v): v[-1] = v[-1][:-1]          # un calcul seul : pas de point final
        if any(ARA.search(x) for x in v): v = [x if i == len(v) - 1 or not x or x.endswith(' ') or v[i + 1].startswith((' ', '.', '،', '؟', '!')) or T[i][-1:] != ' ' and T[i + 1][:1] != ' ' else x + ' ' for i, x in enumerate(v)]
    return [(x, o) for x, (_, o) in zip(v, L)]
def fin():
    f = os.environ.get('SOUTIEN_MANQUE')
    if f and MANQUE:
        with open(f, 'a', encoding='utf8') as h: [h.write(json.dumps([k, v], ensure_ascii=False) + '\n') for k, v in MANQUE.items()]
atexit.register(fin)
MOTS = 'صفر واحد اثنان ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة عشرة'.split(); DIZ = {2: 'عشرون', 3: 'ثلاثون', 4: 'أربعون', 5: 'خمسون', 6: 'ستون', 7: 'سبعون', 8: 'ثمانون', 9: 'تسعون'}
def en_lettres(n):
    if n >= 100: return 'مئة' + (' و' + en_lettres(n - 100) if n > 100 else '')
    if n <= 10: return MOTS[n]
    if n < 20: return {11: 'أحد عشر', 12: 'اثنا عشر'}.get(n) or MOTS[n - 10] + ' عشر'
    u = n % 10; return (MOTS[u] + ' و' if u else '') + DIZ[n // 10]
