"""Données complètes d'une séance de français : contenus (fr-seances.js) + fr_plus.py, mises en forme pour le diaporama, les fiches et le guide."""
import json, os, re
from fr_plus import PL
ICI = os.path.dirname(os.path.abspath(__file__)); BASE = {s['n']: s for s in json.load(open(ICI + '/contenus-fr.json'))}
NOMS = {8: {'Youssef': 'Amine'}, 10: {'Adam': 'Samir', 'Sanaa': 'Salma', 'Hamza': 'Amine'}, 14: {'Ali': 'Samir', 'Fatima': 'Nora', 'Hiba': 'Lila'}, 16: {'Hiba': 'Lila'}, 17: {'Sara': 'Lila'}, 19: {'Ali': 'Samir'}, 20: {'Rayan': 'Samir', 'Ilyas': 'Amine', 'Salim': 'Amine'}, 26: {'Yassine': 'Amine'}}
ETAPES = ['Rituel', 'Objectif', 'Modelage', 'Ensemble', 'Seul', 'Je réutilise', 'Bilan']; DUREES = [10, 5, 15, 20, 20, 10, 10]
ORD = ['première', 'deuxième', 'troisième', 'quatrième', 'cinquième', 'sixième', 'septième', 'huitième', 'neuvième', 'dixième']
PAIRES = [('amine', 'lila_parle'), ('salma', 'samir_parle'), ('lila', 'samir_parle'), ('samir', 'lila_parle')]
# point observé : (explication, correction). La clé peut être « graphème » ou « numéro de séance:graphème ».
son = lambda g, s, l: (f'Le son « {s} » s\'écrit {l}.', f'J\'ai écrit {l} pour le son « {s} ».')
P = {'u': ('J\'entends « u » : r et u font « ru ».', 'J\'ai écrit u après le r.'), 'i': ('m et i font « mi ».', 'J\'ai écrit i, avec son point.'), 'ain': son(0, 'in', 'a, i, n'), 'ou': son(0, 'ou', 'o, u'), 'ch': son(0, 'ch', 'c, h'), 'on': son(0, 'on', 'o, n'), 'eau': son(0, 'o', 'e, a, u'), 'eu': son(0, 'eu', 'e, u'), 'ui': son(0, 'ui', 'u, i'), 'oi': son(0, 'oua', 'o, i'), 'gn': son(0, 'gne', 'g, n'),
 '3:c': ('Devant i, la lettre c se lit « s ».', 'J\'ai écrit c, sans cédille.'), '26:c': ('Le mot finit par c et on l\'entend : « k ».', 'J\'ai écrit c à la fin.'), 's': ('Un seul s entre deux voyelles se lit « z ».', 'J\'ai écrit un seul s.'), 'gu': ('Devant i, j\'écris gu pour garder le son « g » dur.', 'J\'ai écrit u après le g.'), 'g': ('Devant e, la lettre g se lit « j ».', 'J\'ai écrit g pour le son « j ».'),
 'è': ('Le son « è » s\'écrit ici avec un accent grave.', 'J\'ai mis l\'accent grave : è.'), 'ê': ('Le son « è » s\'écrit ici avec un accent circonflexe.', 'J\'ai mis le petit chapeau : ê.'), 'ai': son(0, 'è', 'a, i'), 'é': ('Le son « é » s\'écrit ici avec un accent aigu.', 'J\'ai mis l\'accent aigu : é.'), 'er': ('À la fin du mot, le son « é » s\'écrit e, r.', 'J\'ai écrit er à la fin.'), 'ph': son(0, 'f', 'p, h'), 'ion': ('Le mot finit par « ion » : question.', 'J\'ai écrit t, puis ion.'), 'tion': ('À la fin, j\'écris t, i, o, n et je lis « sion ».', 'J\'ai écrit tion à la fin.'),
 'an': son(0, 'an', 'a, n'), 'en': son(0, 'an', 'e, n'), 'am': ('Devant p, le son « an » s\'écrit a, m.', 'J\'ai écrit m devant le p.'), 'em': ('Devant p, le son « an » s\'écrit e, m.', 'J\'ai écrit m devant le p.'), 'om': ('Devant p, le son « on » s\'écrit o, m.', 'J\'ai écrit m devant le p.'), 'in': son(0, 'in', 'i, n'), 'ill': ('Les lettres i, l, l se lisent « ye » dans ce mot.', 'J\'ai écrit i et deux l.'), 'eil': ('À la fin, « eil » s\'écrit e, i, l.', 'J\'ai écrit un seul l à la fin.'), 'ail': ('À la fin, « ail » s\'écrit a, i, l.', 'J\'ai écrit un seul l à la fin.'),
 'M': ('« Maroc » est le nom d\'un pays : majuscule.', 'Mon M monte à deux interlignes.'), '16:M': ('La phrase commence par une majuscule.', 'J\'ai mis la majuscule M.'), 'S': ('« Samir » est un prénom : majuscule.', 'Mon S monte à deux interlignes.'), 'T': ('« Tanger » est le nom d\'une ville : majuscule.', 'Mon T monte à deux interlignes.'), 'Q': ('La question commence par une majuscule.', 'J\'ai mis la majuscule Q.'), 'B': ('La phrase commence par une majuscule.', 'J\'ai mis la majuscule B.'),
 '?': ('C\'est une question : elle finit par « ? ».', 'J\'ai mis le point d\'interrogation.'), '!': ('Je montre ma joie : la phrase finit par « ! ».', 'J\'ai mis le point d\'exclamation.'), '.': ('Je donne une information : je mets un point.', 'J\'ai mis le point.'), 'e': ('On entend à peine ce e, mais on l\'écrit.', 'J\'ai écrit le e au milieu du mot.'), 'ie': ('Le mot finit par i, e. On n\'entend pas le e.', 'J\'ai écrit ie à la fin.'), 'h': ('Le mot commence par h. On ne l\'entend pas.', 'J\'ai écrit le h muet.'), 'qu': ('Le son « k » s\'écrit ici q, u.', 'J\'ai écrit qu.'), 'rr': ('Il y a deux r au milieu.', 'J\'ai écrit deux r.'), 'ss': ('Deux s entre deux voyelles gardent le son « s ».', 'J\'ai écrit deux s.'), 'cc': ('Il y a deux c au début du mot.', 'J\'ai écrit deux c.'), 'sc': ('Le son « s » s\'écrit ici s, c.', 'J\'ai écrit s, puis c.')}
P['21:h'] = ('Après l\'apostrophe, il y a un h muet.', 'J\'ai écrit l\'apostrophe, puis le h.')
MUET = lambda l: (f'On n\'entend pas {"les lettres" if len(l) > 1 else "la lettre"} {", ".join(l)} à la fin, mais on {"les" if len(l) > 1 else "l"}{" " if len(l) > 1 else chr(39)}écrit.', f'J\'ai écrit {" et ".join(l)} à la fin.')
nu = lambda t: re.sub(r'[\[\]{}·]', '', t)
def morceaux(t):
    """« la s[ou]p{e} » : [('la s', 0, ''), ('ou', 1, 'g'), ...]"""
    return [(q[1:-1], 1, 'm' if q[0] == '{' else 'g') if q[0] in '[{' else (q, 0, '') for q in re.findall(r'\[.*?\]|\{.*?\}|[^\[\]{}]+', t)]
def item_mot(n, m, phrase, question, rep, qui):
    t = nu(m); mc = morceaux(m.replace('·', '')); at, co, ordre, segs, rang = [], [], [], [], {}
    def point(cle, rep_, e): rang[cle] = len(at); at.append((rep_, e[0])); co.append((rep_, e[1]))
    for q, k, z in mc:
        cle = z + q
        if k and cle not in rang and len(at) < 2: point(cle, q, MUET(q) if z == 'm' else P.get(f'{n}:{q}') or P[q])
        if k and cle in rang: ordre.append(rang[cle]); segs.append((q, 1))
        else: segs.append((q, 0))
    if len(at) < 2:
        a = t.split(' ')
        if len(a) > 1: at.append((a[0], f'Il y a un espace entre « {a[0]} » et « {a[1]} ».')); co.append((a[0], 'J\'ai laissé un espace entre les deux mots.'))
        elif '\'' in t: b = t.split('\''); at.append((b[0] + '\'', f'L\'apostrophe se place juste après {b[0]}.')); co.append((b[0] + '\'', 'J\'ai mis l\'apostrophe en haut.'))
        else: at.append(('1, 2', f'Je dis les syllabes : {", ".join(nu(x) for x in m.split("·"))}.')); co.append(('1, 2', 'Je relis mon mot, syllabe par syllabe.'))
    syll = [nu(x) for w in m.split(' ') for x in w.split('·') if re.search(r'\w', nu(x))]
    return dict(segs=segs, syll=syll, ordre=ordre, attention=at, correction=co, memo=5, ecrit=15 if len(t) < 13 else 20, dire=f'Je lis : {" – ".join(syll)}. {t[0].upper() + t[1:]}'.rstrip('.') + '.', phrase=phrase, consigne2=question, reemploi=rep, qui=qui[0], alt=qui[1], phr=False, mot=t)
def item_phrase(p, qui, larg):
    m, e1, e2, q, r = p; gr = [x.strip() for x in m.split(' / ')]; ent = nu(' '.join(gr)); G = m.replace(' / ', '\x01').replace('·', '')
    # coupe en deux lignes si la phrase est trop longue pour être lue de loin
    if larg(ent) > 650:
        cp = [i for i, c in enumerate(G) if c in '\x01 ']; mieux = min(cp, key=lambda i: abs(larg(nu(G[:i])) - larg(nu(G[i + 1:]))) - (60 if G[i] == '\x01' else 0)); G = G[:mieux] + '\n' + G[mieux + 1:]
    G = G.replace('\x01', ' '); segs, ordre = [], []
    if G[0] != '[' : G = '<' + G[0] + '>' + G[1:]
    else: G = '<' + G[1:G.index(']')] + '>' + G[G.index(']') + 1:]
    if G[-1] == ']': i = G.rindex('['); G = G[:i] + '<' + G[i + 1:-1] + '>'
    else: G = G[:-1] + '<' + G[-1] + '>'
    for x in re.findall(r'\[.*?\]|\{.*?\}|<.*?>|\n|[^\[\]{}<>\n]+', G):
        if x[0] in '[{<': segs.append((x[1:-1], 1)); ordre.append(0 if x[0] == '<' else 1)
        else: segs.append((x, 0))
    fin = {'?': 'un point d\'interrogation', '!': 'un point d\'exclamation'}.get(ent[-1], 'un point'); syll = [nu(g) for g in gr]
    if '\n' in G:   # un groupe peut être coupé par le retour à la ligne : un arc par morceau
        s2 = []
        for g in syll:
            reste = g
            for l in [nu(re.sub('[<>]', '', l)) for l in G.split('\n')]:
                if reste in l: s2.append(reste); reste = ''; break
                k = next((k for k in range(len(reste), 0, -1) if l.endswith(reste[:k]) and reste[k:k + 1] == ' '), 0)
                if k: s2.append(reste[:k]); reste = reste[k + 1:]
        syll = s2
    return dict(segs=segs, syll=syll, ordre=ordre, attention=[(ent[0], f'La phrase commence par une majuscule et finit par {fin}.'), ('abc', e1)], correction=[(ent[0], f'J\'ai mis la majuscule et {fin.replace("un ", "le ")}.'), ('abc', e2)], memo=10 if len(ent) < 32 else 15, ecrit=45 if len(ent) < 32 else 60, dire='Je lis : ' + ' – '.join(nu(g) for g in gr), phrase=ent, consigne2=q, reemploi=r, qui=qui[0], alt=qui[1], phr=True, mot=ent)
TROUS = {(16, 'Le marché est ouvert.'): ('J\'informe : « Le marché est ouvert', '.', ' »'), (16, 'Le marché est ouvert ?'): ('Je demande : « Le marché est ouvert ', '?', ' »'), (16, 'Le marché est ouvert !'): ('Je suis content : « Le marché est ouvert ', '!', ' »')}
def trou(p, pris):
    ms = [m for m in re.findall(r"[A-Za-zà-ÿÀ-ÝœŒ]+", p)[1:] if m not in pris and re.search(r"(?<![\w'-])" + m + r"(?![\w'-])", p)] or [m for m in re.findall(r"[A-Za-zà-ÿœ]+", p)[1:] if m not in pris]
    m = max(ms, key=len); i = re.search(r'(?<![\wà-ÿ])' + m + r'(?![\wà-ÿ])', p).start(); return p[:i], m, p[i + len(m):]
RETOURS = {21: (1, 2, 4, 5, 7, 8), 23: range(1, 9), 25: range(1, 9), 28: (1, 6, 7)}; TITRES = {21: (0, 1, 4, 7), 23: (0, 2), 25: (0,)}
DEFI = {4: 'au moins sept mots justes, avec le bon son « s », « z », « g » ou « j ».', 16: 'écrire trois phrases avec le bon signe à la fin.', 22: 'mon voisin réussit ma consigne sans aide.', 23: 'écrire trois étapes, dans l\'ordre, avec un verbe au début.', 24: 'raconter avec « d\'abord », « ensuite » et « enfin ».', 25: 'dire oui ou non, et donner une raison.', 26: 'réussir les trois critères devant le groupe.', 19: 'trouver les trois réponses sans aide.', 21: 'trouver au moins trois informations sur quatre.'}
LECT = {**{n: 'mots' for n in range(2, 13)}, 18: 'mots', 17: 'texte', 26: 'texte'}; PROD = (14, 16, 22, 23, 24, 25, 28); QUATRE = (15, 20, 21)
def seance(n):
    s = {**BASE[n]}; p = PL[n]; nm = NOMS.get(n, {})
    def r(t):
        if isinstance(t, str):
            for a, b in nm.items(): t = re.sub(r'\b' + a + r'\b', b, t)
            return t.replace('’', '\'')
        return [r(x) for x in t] if isinstance(t, list) else {k: r(v) for k, v in t.items()} if isinstance(t, dict) else t
    s = {k: r(v) for k, v in s.items()}; s['p'] = p
    if n == 17: s['phrases'] = [x.replace('Samedi matin /', 'Samedi matin, /').replace('dernière minute /', 'dernière minute, /') for x in s['phrases']]
    s['code'] = f'FR {n:02d}'; s['mots'] = [nu(m) for m in p['mm']]
    s['phr'] = [re.sub(r'\s+', ' ', x.replace(' /', '')).strip() for x in s['texte'].split('//')]; s['vf'] = [(q, bool(v), k) for (q, v), k in zip(s['vf'], p['vfp'])]
    if n == 28: s['phr'][1] = 'J' + s['phr'][1][1:]; s['texte'] = s['texte'].replace('Omar, // je', 'Omar, // Je')
    s['retours'] = set(RETOURS.get(n, ())); s['titres'] = set(TITRES.get(n, ()))
    s['groupes'] = [[g.strip() for g in x.split(' / ')] for x in s['texte'].split('//')]
    pris = set(); s['trous'] = []
    for q in s['phrases']: a, m, b = TROUS.get((n, q)) or trou(q, pris); pris.add(m); s['trous'].append((a, m, b))
    s['ml'] = [nu(d[0]) for d in p['dic']]; s['dphrase'] = nu(p['phr'][0]).replace(' / ', ' ')
    s['lig'] = s['dialogue']; s['obj1'], _, c = s['obj'].partition(', avec '); s['obj1'] = s['obj1'].rstrip('.').replace('son voisin', 'ton voisin'); c = c.rstrip('.'); s['defi'] = DEFI.get(n) or (c + '.')
    s['mesure'] = ('Pendant le travail seul et la préparation du jeu, chaque élève lit à l\'enseignant les huit mots de la fiche 1, environ 40 secondes. Résultat noté sur la fiche 7.' if LECT.get(n) == 'mots' else 'Pendant le travail seul et la préparation du jeu, chaque élève lit deux phrases du texte à l\'enseignant, environ 40 secondes. Résultat noté sur la fiche 7.' if n in LECT else 'La production de la fiche 2 mesure l\'objectif. Résultat noté sur la fiche 7.' if n in PROD else 'Les quatre questions de la fiche 2 mesurent l\'objectif. Résultat noté sur la fiche 7.' if n in QUATRE else 'La question 2 du billet de sortie mesure l\'objectif. Résultat noté sur la fiche 7.')
    s['colonne'] = 'Lecture sur 8' if LECT.get(n) == 'mots' else ('Critères sur 3' if n == 26 else 'Arrêts mal placés') if n in LECT else 'Production' if n in PROD else 'Questions sur 4' if n in QUATRE else 'Réponses sur 3'
    return s
def prec(n): return ['l\'épicerie', 0] if n < 1 else None
