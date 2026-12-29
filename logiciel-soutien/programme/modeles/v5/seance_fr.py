"""PowerPoint d'une séance de français, S2 à S28 hors bilans. Usage : python3 seance_fr.py numéro dossier [e]
Principe des exercices : une diapositive avec chronomètre et sonnerie, puis une correction animée (question repérée, zoom sur la preuve, réponse, relecture)."""
import sys, unicodedata
from commun_ppt import *; from ecriture import *; from dictee import dictee; from fr_data import *; from fr01 import suivi, lignes
MODELE = {14: 'Tanger', 15: 'Amine', 16: 'Dakhla', 17: 'Fès', 18: 'Rabat', 19: 'Safi', 20: 'Zagora', 25: 'Kénitra', 28: 'Berkane'}
VIEUX = [('lila', 'amine'), ('salma', 'samir'), ('amine', 'salma'), ('samir', 'lila')]
sans = lambda t: re.sub(r' \((réponse|avis)[^)]*\)', '', t)
nrm = lambda m: re.sub(r'[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', m.lower().replace('œ', 'oe')) if not unicodedata.combining(c)))
VIDES = set('le la les un une des de du et est a au aux il elle ils elles que qui ne pas se sa son ses ce en dans par pour avec sur je tu nous vous lui leur parce quil quelle cest on y si plus tres fait'.split())
def mots_cles(txt, rep):
    """Découpe txt en (morceau, 1 si le mot se retrouve dans la réponse)."""
    R = {nrm(x) for x in re.split(r"[\s'’-]+", rep)} - VIDES - {''}; ok = lambda m: nrm(m) in R or (len(nrm(m)) > 4 and any(len(r) > 4 and r[:5] == nrm(m)[:5] for r in R)); return [(m, 1 if re.search(r'\w', m) and ok(m) else 0) for m in re.findall(r"[\wà-ÿœŒ]+|[^\wà-ÿœŒ]+", txt)]
def runs(mc, coul):
    out = []
    for m, k in mc:
        if out and k == out[-1][2]: out[-1][0] += m
        else: out.append([m, None, k])
    return [(m, {'gras': True, 'coul': coul, 'sou': True} if k else {}) for m, _, k in out]
CLES = [(r'Quel indice', 'un indice dans le texte'), (r'quelles sont les deux actions', 'deux verbes'), (r'^Écris le personnage', 'trois informations : qui, où, quand'), (r'^Pendant combien', 'une durée'), (r'^À quoi', 'une chose'), (r'^À qui|^Avec qui|^Devant qui|^Qui\b', 'une personne'), (r'^Pourquoi', 'une raison'), (r'^Où|^Dans quelle ville|^Dans quelle région', 'un lieu'), (r'^Quand\b|^Quel jour( et à quelle heure)?', 'un moment'), (r'^Combien de temps', 'une durée'), (r'^Combien', 'un nombre'), (r'^Comment s\'appelle', 'un nom'), (r'^Comment', 'une manière ou une description'), (r'^Contre quelle école|^Pour quelle fête|^Avec quel animal|^Avec quelle partie', 'un nom'), (r'^Quel temps fait-il', 'un indice dans le texte'), (r'^Avec quoi|^De quoi|^Par quoi|^Dans quoi', 'une chose'), (r'^Que veut dire', 'le sens d\'une phrase'), (r'^Qu\'est-ce que|^Qu\'est-ce qui|^Qu\'|^Que\b', 'une action ou une chose'), (r'^Quels|^Quelles?|^Quel', 'une information précise'), (r'^Cite \w+|^Donne \w+', 'plusieurs informations'), (r'^Recopie', 'une phrase entre « »'), (r'^Raconte|^Résume', 'le début, le milieu, la fin'), (r'^Écris|^Explique', 'une phrase avec mes mots'), (r'est-elle|est-il|sont-elles|Est-ce que', 'oui ou non, puis une preuve')]
def cle(q):
    for r, t in CLES:
        m = re.search(r, q)
        if m: return m.start(), m.end(), t
    return 0, len(q.split(' ')[0]), 'une information du texte'
def texte_lu(d, s, x, y, w, h, coul='FFE9A8', grand=26):
    T_ = [('\n' if i in s['retours'] else '') + typo(p) for i, p in enumerate(s['phr'])]; pt = grand
    while pt > 14:
        n = len(lignes(T_, pt, w - 40, s['titres'])); inter = min(62, (h - 24) / n)
        if inter >= pt / .75 * 1.32: break
        pt -= .5
    return suivi(d, T_, x + 20, y + 12 + max(0, (h - 24 - n * inter) / 2), w - 40, pt, inter, coul, s['titres'])[0]
def bloc(d, y, i, titre, t, coul, fond_, h=112, x=764, w=468):
    return [d.forme(F.ROUNDED_RECTANGLE, x, y, w, h, fond_, coul, ray=14, nom=f'Étape {i}'), d.pastille(x + 12, y + 10, i, 14, coul, pt=13), d.texte(x + 50, y + 8, w - 60, 32, titre, 17, True, coul, an='m', nom=f'Étape {i} : titre'), d.texte(x + 20, y + 42, w - 40, h - 50, t, ajuste(t, w - 50, h - 54, 23), True, an='m', nom=f'Étape {i} : texte')]
FAUX = {(1, 2): ['vite'], (6, 1): ['matin'], (9, 2): ['jette'], (10, 2): ['mathématiques'], (12, 2): ['école'], (18, 2): ['mamans'], (20, 3): ['pluie'], (22, 2): ['trois'], (23, 2): ['heure'], (25, 2): ['commence']}
REP = {(8, 3): 'Vrai. Le texte dit : « Depuis, Amine préfère jouer dehors ».', (12, 3): 'Vrai. Ils « partagent le thé à la menthe ».', (15, 2): 'Vrai. Le texte dit : « Mehdi pose mille questions ».', (18, 1): 'Vrai. Le texte dit : « samedi, à trois heures ».', (18, 2): 'Faux. Ce sont les enfants qui écrivent.', (19, 1): 'Vrai. Le texte dit : « le petit berger Omar ».', (20, 3): 'Faux. On le devine : ses cheveux sont mouillés.', (23, 1): 'Vrai. Le texte dit : « 2 œufs ».', (26, 2): 'Faux. Elle lui donne un conseil.', (25, 2): 'Faux. Elle commence à 10 h et finit à 13 h.'}
def preuve(D, s, num, q, idx, rep, titre, etape, activite, mn=None, vf=None):
    """Correction animée : la question, le zoom sur la phrase du texte, la réponse, puis la relecture. vf : True ou False pour « Vrai ou faux »."""
    def f(d):
        X, Y, W, HH = 48, 250, 700, 380; pr = ' '.join(s['phr'][i] for i in idx); rep_ = sans(rep)
        d.carte(48, 160, 1184, 78, nom='Question'); d.pastille(62, 182, num); pq = ajuste(q, 1080, 62, 27)
        if vf is None:
            a, b, ch = cle(q); q0 = d.texte(112, 162, 1106, 74, q, pq, True, an='m', nom='Question'); q1 = d.texte(112, 162, 1106, 74, [[(q[:a], {}), (q[a:b], {'coul': ORANGE, 'sou': True}), (q[b:], {})]], pq, True, an='m', nom='Question, mot important'); e1 = bloc(d, Y, 1, 'Je repère la question', f'{q[a:b]} : je cherche {ch}.' if ch[:3] != 'oui' else 'Je réponds oui ou non, puis je donne une preuve.', ORANGE, ORANGEC)
        else:
            tout = {nrm(x) for x in re.split(r"[\s'’-]+", ' '.join(s['phr']))}; faux = [m for m in re.findall(r'[\wà-ÿ]+', q) if len(m) > 3 and nrm(m) not in tout] if not vf else []; faux = FAUX.get((s['n'], num), faux) if not vf else []
            q0 = d.texte(112, 162, 1106, 74, q, pq, True, an='m', nom='Phrase'); q1 = d.texte(112, 162, 1106, 74, [[(z, {'coul': VERT if vf else ROUGE, 'sou': z in faux}) for z in re.split(r"([\wà-ÿ]+)", q) if z]], pq, True, an='m', nom='Phrase corrigée'); e1 = bloc(d, Y, 1, 'Je relis la phrase', 'Est-ce que le texte dit la même chose ?', ORANGE, ORANGEC)
        c0 = d.carte(X, Y, W, HH, nom='Texte'); sur = texte_lu(d, s, X, Y, W, HH, 'FFE08A', 24)
        for i, z in sur.items():
            if i not in idx: [o._element.getparent().remove(o._element) for o in z]
        z0 = [d.forme(F.ROUNDED_RECTANGLE, X, Y, W, HH, BLANC, ORF, ep=5, ray=22, nom='Zoom'), d.image('p-loupe', X + 18, Y + 16, 40, 40, 'Loupe'), d.texte(X + 70, Y + 14, 600, 44, 'Je zoome sur la preuve', 20, True, BRUN, an='m', nom='Zoom : titre')]
        pz = ajuste(pr, W - 80, HH - 100, 36, 17); mc = mots_cles(pr, rep_ if vf is None else (q if vf else '')); z1 = d.texte(X + 30, Y + 66, W - 60, HH - 80, pr, pz, True, an='m', nom='Preuve'); z2 = d.texte(X + 30, Y + 66, W - 60, HH - 80, [runs(mc, VERT)], pz, True, an='m', nom='Preuve, mots importants') if any(k for _, k in mc) else None
        nph = ' et '.join(str(i + 1) for i in idx) if len(idx) < 3 else f'{idx[0] + 1} à {idx[-1] + 1}' if idx[-1] - idx[0] == len(idx) - 1 else ', '.join(str(i + 1) for i in idx)
        e2 = bloc(d, Y + 122, 2, 'Je trouve la preuve', f'Phrase{"s" if len(idx) > 1 else ""} {nph} du texte.', '8A6400', 'FFF3C4', 90); final = rep_ if vf is None else REP[(s['n'], num)] if (s['n'], num) in REP else ('Vrai. ' if vf else 'Faux. ') + ('Le texte dit : « ' + pr.replace('« ', '“').replace(' »', '”') + ' »' if len(pr) < 90 else 'Le texte le dit.' if vf else 'Le texte dit autre chose.'); e3 = bloc(d, Y + 222, 3, 'J\'écris la réponse' if vf is None else 'Je réponds', final, VERT, VERTC, 158)
        d.clics[0].update(fais='La question et le texte sont affichés. Un élève lit la question.', dis=q)
        d.clic('Le mot important de la question se colore.' if vf is None else 'Les élèves relisent la phrase.', 'Que demande la question ?' if vf is None else 'Vrai ou faux ? Où est-ce écrit ?', f'{q[a:b]} : {ch}.' if vf is None else '')
        if vf is None: d.sort(q0, 'net'); d.entre(q1, 'net'); d.insiste(q1, 50, 500, 1, 102)
        d.entre(e1, 'fondu')
        d.clic('La preuve se surligne, puis la loupe l\'agrandit.', 'Quelle phrase du texte nous aide ?', f'« {pr} »'); t = 0
        for i in idx: t = d.entre(sur[i], 'gauche', t, 500) + 60
        d.entre(z0 + [z1], 'zoom', t + 500, 600); d.entre(e2, 'fondu', t + 500)
        d.clic('Les mots importants se colorent, la réponse apparaît. Les élèves corrigent en vert.', 'Quels mots donnent la réponse ?', rep if vf is None else final)
        if any(k for _, k in mc): d.sort(z1, 'net'); d.entre(z2, 'fondu', 0, 400)
        if vf is not None: d.sort(q0, 'net'); d.entre(q1, 'net')
        d.entre(e3, 'fondu', 500)
        d.clic('La loupe se referme. Le groupe relit la question et la réponse.', 'On relit ensemble.', final); d.sort(z0 + [z1, z2] if any(k for _, k in mc) else z0 + [z1], 'fondu', 0, 400); d.insiste(e3[3], 300, 700, 1, 105)
    D.diapo(f, titre=titre, etape=etape, minutes=mn, activite=activite, consigne='Cherche la preuve, puis dis ta réponse.')

def corriger_trous(D, TR, ordre):
    def trous(d):
        pt = min([26] + [ajuste(a + 'mm' + m + b, 1060, 42, 28, gras=False) for a, m, b in TR]); ws = [max(largeur(m, pt, True) + 36, 84) for _, m, _ in TR]; x = (L - sum(ws) - 30 * 3) / 2; pos = {}; d.forme(F.ROUNDED_RECTANGLE, x - 30, 160, sum(ws) + 150, 74, OR, BRUN, ray=16, nom='Boîte à mots')
        for j in ordre: pos[j] = x; x += ws[j] + 30
        L_ = []
        for i, (a, m, b) in enumerate(TR):
            y = 250 + i * 96; d.carte(48, y, 1184, 84, nom=f'Phrase {i + 1}'); d.pastille(62, y + 25, i + 1); xa = 116; la = largeur(typo(a), pt); lm = largeur(m, pt, True); lt = max(lm + 8, 46); d.texte(xa, y, largeur(typo(a.rstrip()), pt) + 1, 84, a.rstrip(), pt, an='m', nom=f'Début {i + 1}', plie=False) if a.strip() else 0; tr = d.forme(F.ROUNDED_RECTANGLE, xa + la, y + 18, lt, 48, 'FCF6EC', ORF, tirets=True, ray=8, nom=f'Trou {i + 1}'); d.texte(xa + la + lt + (0 if b[:1] in '.,' else 2), y, largeur(typo(b), pt) + 1, 84, b if b[:1] != ' ' else '\u00a0' + b[1:], pt, an='m', nom=f'Fin {i + 1}', plie=False); L_.append((xa + la, y, lt, lm, tr))
        for i, (a, m, b) in enumerate(TR):
            xt, y, lt, lm, tr = L_[i]; x0 = pos[i] + 18; o = d.texte(x0, 160, lm + 4, 74, m, pt, True, BRUN, 'c', 'm', nom=f'Mot : {m}', plie=False); v = d.texte(xt + (lt - lm) / 2 - 2, y, lm + 4, 84, m, pt, True, VERT, 'c', 'm', nom=f'Mot trouvé : {m}', plie=False)
            d.clic(f'Le mot de la phrase {i + 1} sort de la boîte et prend sa place.', a.replace('/', '').strip() + '… Quel mot ? Pourquoi ?', (a + m + b)); d.insiste(o, 0, 500, 1, 125); d.chemin(o, [(x0, 160), (xt + (lt - lm) / 2 - 2, y + 5)], 600, 1000, (x0, 160)); d.sort([o, tr], 'net', 1650); d.entre(v, 'net', 1650); d.insiste(v, 1700, 500, 1, 118)
    D.diapo(trous, titre='Je corrige les phrases', etape=4, minutes=2, activite='Correction de la fiche 2', consigne='Dis le mot, puis relis toute la phrase.')

def construire(n, etats=False):
    s = seance(n); p = s['p']; k = n % 4; qui = [PAIRES[(i + n) % 4] for i in range(4)]; quiA = {'amine': 'Amine regarde le modèle', 'lila': 'Lila regarde le modèle', 'salma': 'Salma regarde le modèle', 'samir': 'Samir regarde le modèle'}
    D = Deck(f'{s["code"]} - {s["t"]}', ETAPES, f'Français, séance {n}', etats); D.entete = f'{s["code"]} · {s["t"]}'; s['jeux'] = s['jeu']
    annonce = s['obj1'][0].lower() + s['obj1'][1:].replace('ton voisin', 'son voisin')
    couverture(D, 'Français', n, s['t'], annonce + '.', p['couv'], 'Que voyez-vous ? De quoi allons-nous parler ?', 'Réponses libres. Le titre de la séance : ' + s['t'])
    page_guide(D, ['huit mots, quatre phrases', 'objectif, deux mots à l\'ardoise', 'leçon, tri, lettres ' + ', '.join(s['le']), 'entraînement, dictée, texte', 'fiche 2, corrections, production', 'dialogue, jeu à deux', 'je retiens, billet de sortie'], DUREES, 'ardoises, cahiers, stylo vert, fiches 1 à 7.', ['Un clic ou la flèche droite : l\'élément suivant apparaît.', 'Flèche gauche : l\'élément précédent revient.', '« Revoir » : la main refait le geste. « Encore 10 s » : du temps en plus.', 'Un clic avant la fin du chronomètre passe à la correction.', 'Corrections : faire chercher la preuve AVANT de cliquer. La loupe l\'agrandit.', 'Les chronomètres se lancent après le clic et finissent par la sonnerie.', 'Les paroles et les réponses attendues sont dans les notes de chaque diapositive.'], groupes='2A avec aide, 2B commun, 2C défi. Le niveau vient du test.')
    # ---------- 1 Rituel
    def vite(d):
        c = []
        for i, (m, im) in enumerate(zip(p['mm'], p['im'])):
            x, y = 48 + (i % 4) * 300, 168 + (i // 4) * 232; d.carte(x, y, 284, 216, nom=f'Carte {i + 1}'); d.pastille(x + 10, y + 10, i + 1, 14, pt=13); t = nu(m); pt = ajuste(t, 262, 60, 34)
            g = d.image(om(im), x + 82, y + 14, 120, 112, t, f'Image : {t}') if im else d.texte(x + 60, y + 40, 164, 66, '…', 40, True, 'CDBBAE', 'c', 'm', nom='Mot-outil'); a = d.texte(x + 6, y + 134, 272, 70, t, pt, True, al='c', an='m', nom=f'Mot : {t}'); b = d.texte(x + 6, y + 134, 272, 70, [[(q, {'coul': ORANGE} if z == 'g' else {'coul': '9A8F86'} if z == 'm' else {}) for q, _, z in morceaux(m.replace('·', ''))]], pt, True, al='c', an='m', nom=f'Mot, lettres à voir : {t}'); c.append((g, a, b, t))
        for i, (g, a, b, t) in enumerate(c): d.clic(f'Le mot {i + 1} apparaît seul, l\'image vient une seconde après.', 'Lisez dans votre tête, puis tous ensemble.' if i == 0 else '', t); d.entre(a, 'net'); d.entre(g, 'fondu', 1300)
        d.clic('Les images s\'effacent, les lettres à observer se colorent. Un élève relit tout, puis le groupe.', 'Sans les images maintenant !', ', '.join(s['mots']) + '.'); d.sort([g for g, *_ in c], 'fondu'); [(d.sort(a, 'net', 300), d.entre(b, 'net', 300)) for _, a, b, _ in c]
    D.diapo(vite, titre='Je lis vite et bien', etape=0, minutes=5, activite='Lecture éclair', consigne='Lis chaque mot dans ta tête, puis à voix haute.')
    def phr(d):
        V = [('lila_parle', 'Lila'), ('amine', 'Amine'), ('samir_parle', 'Samir'), ('salma', 'Salma')]; V = V[k:] + V[:k]
        for i, (q, (im, nm)) in enumerate(zip(s['phrases'], V)):
            y = 166 + i * 118; a = d.image(im, 60, y, 104, 104, nm, nm); b = d.bulle(200, y + 8, 940, 88, q, (166, y + 54), ajuste(q, 890, 66, 32, gras=False), TEAL if i % 2 else BRUN); mt = d.pastille(1160, y + 36, i + 1); d.clic(f'La phrase {i + 1} apparaît.', ['Je lis d\'abord, vous répétez.', 'À vous : lisez tous ensemble.', 'Lecture à deux, à voix basse.', 'Qui lit seul ?'][i], q); d.entre([a, mt], 'fondu'); d.entre(b, 'gauche', 200, 900)
    D.diapo(phr, titre='Je lis des phrases', etape=0, minutes=5, activite='Lecture de phrases', consigne='Lis sans t\'arrêter entre les mots d\'un même groupe.')
    # ---------- 2 Objectif
    objectif(D, 'Aujourd\'hui, tu vas ' + s['obj1'][0].lower() + s['obj1'][1:] + '.', [('p-oeil', p['lecon'][0]), ('p-stylo', f'J\'écris {"les lettres" if len(s["le"]) > 1 else "la lettre"} {", ".join(s["le"])} et des mots.'), ('p-bulle', f'Je parle : {s["acte"][0].lower() + s["acte"][1:]}.')], s['defi'])
    if n == 2: AR = [('un lit', 'On n\'entend pas le t à la fin.', [('un li', 0), ('t', 1)]), ('le dos', 'On n\'entend pas le s à la fin.', [('le do', 0), ('s', 1)])]
    else: v = {14: 12, 28: 26}.get(n, n - 1); AR = [(it['mot'], it['attention'][0][1], it['segs']) for it in (item_mot(v, *z, PAIRES[0]) for z in seance(v)['p']['dic'][:2])]
    def ardoise(d):
        for i, (m, r, sg) in enumerate(AR):
            x = 48 + i * 440; pt = ajuste(m, 390, 100, 60); d.forme(F.ROUNDED_RECTANGLE, x, 176, 420, 300, '2F4A3E', '8A5A33', None, ep=8, ray=18, nom=f'Ardoise {i + 1}'); q = d.texte(x, 176, 420, 300, '…', 60, True, 'A9C2B5', 'c', 'm', nom='Mot caché'); w = d.texte(x, 176, 420, 300, m, pt, True, BLANC, 'c', 'm', nom=f'Mot : {m}'); w2 = d.texte(x, 176, 420, 300, [[(a, {'coul': 'FFC94D', 'sou': True} if b else {}) for a, b in sg]], pt, True, BLANC, 'c', 'm', nom=f'Mot expliqué : {m}'); e = d.forme(F.ROUNDED_RECTANGLE, x + 10, 496, 400, 96, VERTC, VERT, r, ajuste(r, 370, 84, 21), True, VERT, ray=14, nom='Explication')
            d.clic(f'L\'enseignant dit « {m} » deux fois. Les élèves écrivent pendant 20 secondes, la sonnerie arrête.', f'Écrivez sur l\'ardoise : {m}.'); d.chrono(1080, 320, 92, 0, 20, 1, etiq='J\'écris'); cr = d.dernier_chrono
            d.clic('Levez les ardoises, puis le mot s\'affiche.', 'Ardoises levées !', m); d.sort(cr, 'net'); d.sort(q, 'net'); d.entre(w, 'zoom', 0, 600)
            d.clic('Les lettres à vérifier se colorent.', 'Qu\'est-ce qu\'il faut vérifier ?', r); d.sort(w, 'net'); d.entre(w2, 'net'); d.insiste(w2, 50, 700, 1, 112); d.entre(e, 'fondu', 300)
    D.diapo(ardoise, titre='Je vérifie ce que je sais', etape=1, minutes=3, activite='Prérequis à l\'ardoise', consigne='Écoute le mot, écris-le, puis lève ton ardoise.')
    # ---------- 3 Modelage
    def lecon(d):
        C = p['lecon'][1]; hh = (462 - 14 * (len(C) - 1)) / len(C); im = d.image('maitre_parle', 48, 230, 200, 220, 'Le maître explique')
        for i, (a, b) in enumerate(C):
            y = 168 + i * (hh + 14); co, fo = [(TEAL, TEALC), (ORANGE, ORANGEC), (BLEU, BLEUC)][i % 3]; g = [d.carte(270, y, 962, hh, nom=f'Carte {i + 1}'), d.forme(F.ROUNDED_RECTANGLE, 284, y + 14, 250, hh - 28, fo, co, a, ajuste(a, 226, hh - 44, 34), True, co, ray=16, nom=f'Mot-clé {i + 1}')]; t = d.texte(556, y + 8, 656, hh - 16, [riche(b, co)], ajuste(b.replace('**', ''), 640, hh - 24, 28), an='m', nom=f'Explication {i + 1}')
            d.clic(f'La carte {i + 1} apparaît, puis l\'explication.', f'Que remarquez-vous pour « {a} » ?', b.replace('**', '')); d.entre(g, 'zoom', 0, 500); d.entre(t, 'gauche', 1200, 900)
        d.clics[0].update(fais='Laisser chercher avant chaque clic.', dis=p['lecon'][0])
    D.diapo(lecon, titre='Je découvre', etape=2, minutes=3, activite='Leçon', consigne=p['lecon'][0])
    Q, COL, ET_ = p['tri']; nc = len(COL)
    def tri(d, corr):
        larg = 1184 if corr else 860; cw = (larg - 14 * (nc - 1)) / nc; hy = 334; cc = [(TEAL, TEALC), (ORANGE, ORANGEC), (BLEU, BLEUC), (VERT, VERTC)]
        for j, c in enumerate(COL): x = 48 + j * (cw + 14); d.forme(F.ROUNDED_RECTANGLE, x, hy, cw, 298, BLANC, cc[j][0], ep=2, ray=16, nom=f'Colonne {j + 1}'); d.forme(F.ROUNDED_RECTANGLE, x, hy, cw, 52, cc[j][0], None, c, ajuste(c, cw - 24, 44, 21), True, BLANC, ray=16, nom=f'Titre de la colonne {j + 1}')
        ew = min(larg / 3 - 14, cw - 24) if corr else larg / 3 - 14; pt = min(ajuste(e.replace('**', ''), ew - 30, 52, 24) for e, _ in ET_); obj = []; nb = [0] * nc
        for i, (e, j) in enumerate(ET_): x, y = 48 + (i % 3) * (larg / 3 + 2) + (larg / 3 - 14 - ew) / 2, 168 + (i // 3) * 78; obj.append((d.forme(F.ROUNDED_RECTANGLE, x, y, ew, 62, OR, BRUN, [riche(e, ORANGE)], pt, False, ENCRE, ray=14, nom=f'Étiquette {i + 1}'), x, y, e.replace('**', ''), j))
        if not corr: d.clic('Le chronomètre part : 45 secondes. Les élèves écrivent le numéro de la colonne sur l\'ardoise, ou répondent à deux.', Q, ' ; '.join(f'{e} : {COL[j]}' for _, _, _, e, j in obj)); d.chrono(1080, 330, 110, 0, 45, 5, etiq='Je cherche'); d.clics[0].update(fais='Lire la question et les étiquettes.', dis=Q); return
        for i, (o, x, y, e, j) in enumerate(obj):
            X, Y = 48 + j * (cw + 14) + (cw - ew) / 2, hy + 64 + nb[j] * 76; nb[j] += 1; d.clic(f'L\'étiquette {i + 1} rejoint sa colonne.', f'« {e} » : où va l\'étiquette ? Pourquoi ?', COL[j]); d.insiste(o, 0, 500, 1, 112)
            d.chemin(o, [(x, y), (X, Y)], 550, 900, (x, y)); f_ = {14: e.capitalize() if j == 0 else e, 16: e + ['.', '\u00a0?', '\u00a0!'][j if n == 16 else 0]}.get(n, e)
            if f_ != e: o2 = d.forme(F.ROUNDED_RECTANGLE, X, Y, ew, 62, VERTC, VERT, f_, pt, True, VERT, ray=14, nom=f'Étiquette {i + 1} corrigée'); d.sort(o, 'net', 1500); d.entre(o2, 'zoom', 1500, 400)
        d.clics[0].update(fais='Correction : la classe décide avant chaque clic.', dis=Q)
    D.diapo(lambda d: tri(d, 0), titre='Je classe', etape=2, minutes=3, activite='Tri', consigne=Q); 
    D.diapo(lambda d: tri(d, 1), titre='Je classe : la correction', etape=2, activite='Tri', consigne=Q)
    for i, l in enumerate(s['le']): D.diapo(lambda d: lettre(d, l), titre=f'J\'écris la lettre « {l} »', etape=2, minutes=6 // len(s['le']), activite='Écriture', consigne='Regarde bien la main, puis dis le geste avec moi.')
    MM = MODELE.get(n) or max((m for m in s['mots'] if len(m) < 11 and all(c in T or c == ' ' for c in m)), key=lambda m: (sum(l in m for l in s['le']), m not in s['ml'], -len(m))); s['modele'] = MM
    def mot(d):
        u = 72
        while fin_x(composer(MM, 0, 0, u, espace=.55)) > 620: u -= 1
        c = Cahier(d, 48, 168, 790, 456, u, 316, 56); co = composer(MM, c.m + 40, c.ligne(), u, espace=.55); g = Geste(d, co, 10 if u > 55 else 8, vitesse=130, taille=330 if u > 50 else 280); b = c.ligne(); ec = []
        for i in range(len(co) - 1):
            e_ = co[i + 1][1] - co[i][1] - co[i][2]
            if e_ > 2: ec.append(d.forme(F.RECTANGLE, co[i][1] + co[i][2] + 1, b - 1.02 * u, max(3, e_ - 2), 1.02 * u, 'BFE5C8' if e_ < u else 'FCE1C4', None, nom=f'Espace {i + 1}', transp=25))
        g.poser_main(); bt = d.forme(F.ROUNDED_RECTANGLE, 700, 178, 128, 34, TEAL, None, 'Revoir', 14, True, BLANC, 'd', ray=.5, nom='Bouton : revoir le geste', marge=(18, 0)); d.image('p-revoir', 714, 186, 18, 18, 'Revoir')
        T_ = ['La majuscule monte à deux interlignes.' if MM[0].isupper() else 'Les lettres sont proches, mais elles ne se touchent pas.', 'L\'espace est le même entre les lettres.' + (' Il est plus grand entre les mots.' if ' ' in MM else ''), 'Toutes les lettres sont posées sur la ligne.']; K = [[d.carte(862, 176 + i * 140, 370, 124), d.pastille(876, 221 + i * 140, i + 1), d.texte(924, 184 + i * 140, 298, 108, t, ajuste(t, 290, 104, 20, gras=False), an='m')] for i, t in enumerate(T_)]; sept_etapes(d, [2, 3]); base = d.trace([(co[0][1] - 20, b), (co[-1][1] + co[-1][2] + 20, b)], ORANGE, 6, 'Ligne suivie')
        d.clic('La main écrit le mot entier et lève le stylo entre les lettres.', 'Regardez : quand la main lève-t-elle le stylo ?', 'Entre les lettres, et avant les points, les barres et les accents.'); g.jouer(0); r = d.au_clic_sur(bt); g.effacer(0, r); g.jouer(150, ou=r)
        d.clic('Première règle.', T_[0]); d.entre(K[0], 'fondu'); d.clic('Les espaces se colorent.', T_[1]); d.entre(ec, 'fondu'); d.entre(K[1], 'fondu', 200); d.clic('La ligne se colore en orange.', T_[2]); d.entre(base, 'gauche', 0, 700); d.entre(K[2], 'fondu', 300)
    D.diapo(mot, titre=f'J\'écris : « {MM} »', etape=2, minutes=3, activite='Écriture', consigne='Observe l\'espace entre les lettres.')
    # ---------- 4 Ensemble
    def entrainer(d):
        u = 40
        while fin_x(composer(MM, 0, 0, u, espace=.7, mot=1.35)) > 640: u -= 1
        c = Cahier(d, 48, 168, 800, 456, u, 124, 70); r = 5
        while True:
            t1 = ' '.join(l for l in s['le'] for _ in range(r))
            if fin_x(composer(t1, 0, 0, u, espace=.7, mot=1.35)) < 660 or r == 1: break
            r -= 1
        t2 = MM
        while fin_x(composer(t2 + ' ' + MM, 0, 0, u, espace=.7, mot=2)) < 660: t2 += ' ' + MM
        for li, t in enumerate([t1, t2]):
            q = composer(t, c.m + 36, c.ligne(li), u, espace=.7, mot=1.35); poser(d, q, '9A8F86', 5 if u > 30 else 4, True, 'À repasser')
            for ch, x, l, tr in q if li == 0 else []: z = tr[0][1][0]; d.forme(F.OVAL, z[0] - 6, z[1] - 6, 12, 12, VERT, BLANC, ep=.75, nom=f'Départ {ch}')
        d.forme(F.ROUNDED_RECTANGLE, c.m + 36, min(c.ligne(2) - 58, 560), 600, 44, BLANC, 'BFCFCF', f'Ligne 3 : « {MM} », sans pointillés.', 19, True, GRIS, ray=12, nom='Consigne de la ligne 3')
        air = [d.carte(872, 172, 360, 200), d.image('p-main', 1016, 186, 72, 72, 'Une main'), d.texte(888, 262, 328, 100, 'D\'abord, je trace avec le doigt, en l\'air. Je dis le geste.', 21, True, al='c', an='m')]; fic = [d.carte(872, 172, 360, 200), d.image('p-stylo', 1016, 186, 72, 72, 'Un crayon'), d.texte(888, 262, 328, 100, 'Sur la fiche 3, je repasse, puis j\'écris la ligne 3.', 21, True, al='c', an='m')]; sept_etapes(d, [4, 5])
        d.clic('Les élèves tracent les lettres avec le doigt, en l\'air, deux fois chacune.', GESTES[s['le'][0]]['dit'][0]); d.entre(air, 'fondu')
        d.clic('Entraînement sur la fiche 3, exercice 1, pendant deux minutes. La sonnerie arrête.', 'Partez du point vert. Prenez votre temps.', 'Les tracés partent du bon point et les lettres sont sur la ligne.'); d.sort(air, 'net'); d.entre(fic, 'fondu'); d.chrono(1052, 492, 84, 600, 120, 5, mode='ms', etiq='Fiche 3, exercice 1')
    D.diapo(entrainer, titre='Je m\'entraîne avec les repères', etape=3, minutes=3, activite='Écriture guidée', consigne='Pars du point vert et suis les pointillés.')
    IT = [item_mot(n, *z, (qui[i][0], quiA[qui[i][0]])) for i, z in enumerate(p['dic'])] + [item_phrase(p['phr'], (qui[3][0], quiA[qui[3][0]]), lambda t: largeur(t, 36, True))]
    for i, it in enumerate(IT): D.diapo(lambda d: dictee(d, {**it, 'phrase': [z for z in riche(it['phrase'])] if not it['phr'] else it['phrase']}), titre=f'Dictée {i + 1} sur 4 : {"une phrase" if it["phr"] else "un mot"}', etape=3, minutes=3 if it['phr'] else 2, activite='Dictée visuelle', consigne='Regarde, mémorise, écris, puis corrige.')
    def texte(d):
        d.carte(48, 166, 860, 464, nom='Texte'); sur = texte_lu(d, s, 48, 166, 860, 464); d.forme(F.OVAL, 942, 200, 280, 280, OR, None, nom='Fond de l\'image'); d.image(om(p['ti']), 982, 240, 200, 200, s['t'])
        d.clic('Lecture par l\'enseignant. La première phrase se surligne.', 'Je lis, vous écoutez.', s['phr'][0]); d.entre(sur[0], 'gauche', 0, 800)
        for i in range(1, len(s['phr'])): d.clic(f'La phrase {i + 1} se surligne. Un groupe d\'élèves la lit.', '' if i > 1 else 'À vous, phrase par phrase.', s['phr'][i]); d.sort(sur[i - 1], 'fondu', 0, 200); d.entre(sur[i], 'gauche', 100, 900)
        d.clic('Le texte entier. Lecture suivie, puis un élève dit de quoi parle le texte.', 'De quoi parle ce texte ?', s['t']); d.sort(sur[len(s['phr']) - 1], 'fondu')
    D.diapo(texte, titre=s['t'], etape=3, minutes=5, activite='Lecture du texte', consigne='Suis la phrase en couleur et lis-la.')
    def vf(d):
        for i, (q, v, _) in enumerate(s['vf']): y = 176 + i * 148; d.carte(48, y, 860, 132, nom=f'Phrase {i + 1}'); d.pastille(64, y + 48, i + 1, 18); d.texte(120, y + 6, 500, 120, q, ajuste(q, 490, 108, 28), True, an='m', nom=f'Phrase {i + 1}'); [d.forme(F.ROUNDED_RECTANGLE, 640 + j * 130, y + 38, 116, 56, BLEUC, BLEU, t, 21, True, BLEU, ray=14, nom=f'{t} {i + 1}') for j, t in enumerate(('Vrai', 'Faux'))]
        d.clic('Le chronomètre part : une minute. Les élèves cherchent dans le texte de la fiche 1.', 'Vrai ou faux ? Trouvez la preuve dans le texte.', ' '.join(f'{i + 1}. {"Vrai" if v else "Faux"}.' for i, (_, v, _) in enumerate(s['vf']))); d.chrono(1080, 330, 110, 0, 60, 5, etiq='Je cherche'); d.clics[0].update(fais='Lire les trois phrases à voix haute.', dis='Lisez les trois phrases.')
    D.diapo(vf, titre='Vrai ou faux ?', etape=3, minutes=3, activite='Compréhension guidée', consigne='Lis, cherche dans le texte, puis lève la carte V ou F.')
    for i, (q, v, kk) in enumerate(s['vf']): preuve(D, s, i + 1, q, [kk], '', f'Vrai ou faux : phrase {i + 1}', 3, 'Compréhension guidée', vf=v)
    # ---------- 5 Seul
    seul(D, [('2A', 'Avec aide', 'Je complète avec la boîte à mots, puis je coche vrai ou faux.', 'lila', TEAL), ('2B', 'Commun', 'Je complète les phrases, puis je réponds à trois questions.', 'amine', BRUN), ('2C', 'Défi', 'Je remets les mots en ordre et je prouve mes réponses.', 'salma', ORANGE)] if n not in QUATRE else [('2A', 'Avec aide', 'Je complète avec la boîte à mots, puis je réponds aux questions.', 'lila', TEAL), ('2B', 'Commun', 'Je complète les phrases, puis je réponds aux quatre questions.', 'amine', BRUN), ('2C', 'Défi', 'Je remets les mots en ordre et je prouve mes réponses.', 'salma', ORANGE)], 'Quand j\'ai fini : je relis mes réponses et je vérifie avec le texte.', 9)
    TR = s['trous']; ordre = [(i * 3 + 2) % 4 for i in range(4)]
    corriger_trous(D, TR, ordre)
    for i, q in enumerate(s['questions']): preuve(D, s, i + 1, q['q'], p['qp'][i], q['r'], f'Je corrige la question {i + 1}', 4, 'Correction de la fiche 2', mn=1)
    am, mc_, ml_ = p['pm']
    def produire(d):
        d.image(qui[1][0], 60, 176, 190, 210, 'Un élève écrit'); d.bulle(280, 168, 640, 150, s['prod'], (250, 280), ajuste(s['prod'], 590, 126, 28), BRUN); d.carte(280, 336, 640, 92, 'FFF9EE', ORF, nom='Début'); d.texte(300, 336, 600, 92, [[('Je peux commencer par : ', {'coul': GRIS, 'gras': False}), (am + ' …', {'coul': TEAL})]], ajuste('Je peux commencer par : ' + am + ' …', 590, 76, 25), True, an='m', nom='Début de la phrase')
        for i, t in enumerate(['Une majuscule au début', 'Un point à la fin', 'Un espace entre les mots']): d.forme(F.ROUNDED_RECTANGLE, 60 + i * 290, 460, 276, 74, VERTC, VERT, t, 18, True, VERT, ray=14, nom=f'Critère {i + 1}', marge=(40, 4)); d.forme(F.RECTANGLE, 76 + i * 290, 486, 22, 22, BLANC, VERT, nom='Case')
        t_ = 'Fiche 2A : le début est donné. Fiche 2B : toute la consigne. Fiche 2C : toute la consigne et une phrase de plus.'; d.texte(60, 552, 850, 72, t_, 19, coul=GRIS, an='m', nom='Selon la fiche')
        d.clic('Le chronomètre de trois minutes et demie part. L\'enseignant aide le groupe 2A.', 'Pensez d\'abord dans votre tête, puis écrivez.', ' '.join(ml_)); d.chrono(1080, 330, 120, 0, 210, 10, mode='ms', etiq='J\'écris')
    D.diapo(produire, titre='J\'écris mes phrases', etape=4, minutes=4, activite='Production', consigne='Écris tes phrases sur la fiche 2.')
    def relire(d):
        d.carte(48, 166, 760, 460, nom='Modèle'); d.etiquette(72, 180, 'Un exemple', BRUN); pt = min(ajuste(t, 700, 46, 28, gras=False) for t in ml_); h = 380 / len(ml_); T0 = []; maj = []; pts = []
        for i, t in enumerate(ml_):
            y = 226 + i * h; q = typo(t); w = largeur(q, pt); T0.append(d.texte(72, y, w + 1, h, t, pt, an='m', nom=f'Phrase {i + 1}', plie=False)); a = next(j for j, c in enumerate(q) if c.isalpha()); x = 72 + largeur(q[:a], pt); lw = largeur(q[a], pt)
            if q[a].isupper(): maj.append(d.forme(F.OVAL, x + lw / 2 - 19, y + h / 2 - 21, 38, 42, None, ORANGE, ep=3, nom=f'Majuscule {i + 1}'))
            z = q[-1]; lz = largeur(z, pt); pts.append(d.forme(F.OVAL, 72 + w - lz / 2 - 15, y + h / 2 - 14, 30, 36, None, BLEU, ep=3, nom=f'Fin {i + 1}'))
        R = [('Je vérifie la majuscule.', ORANGE, ORANGEC), ('Je vérifie la fin : . ? ! ou ,' if any(t[-1] in ',?!' for t in ml_) else 'Je vérifie le point.', BLEU, BLEUC), ('Je relis et je corrige en vert.', VERT, VERTC)]; K = [[d.forme(F.ROUNDED_RECTANGLE, 832, 170 + i * 154, 400, 140, f, c, t, 25, True, c, 'g', ray=16, nom=f'Vérification {i + 1}', marge=(66, 6)), d.pastille(846, 223 + i * 154, i + 1, 17, c)] for i, (t, c, f) in enumerate(R)]
        d.clic('L\'exemple s\'écrit phrase par phrase.', 'Voici un exemple. Vos phrases peuvent être différentes.', ' '.join(ml_)); [d.entre(t, 'gauche', i * 700, 600) for i, t in enumerate(T0)]
        d.clic('Les majuscules sont entourées.', 'Où sont les majuscules ? Regardez votre fiche.'); d.entre(maj + K[0], 'zoom', 0, 500)
        d.clic('La fin des phrases est entourée.', 'Et la fin de chaque phrase ?'); d.entre(pts + K[1], 'zoom', 0, 500); d.clic('Chaque élève corrige sa production en vert.', 'Relisez avec votre doigt et corrigez.'); d.entre(K[2], 'fondu')
    D.diapo(relire, titre='Je relis mes phrases', etape=4, minutes=1, activite='Relecture', consigne='Compare avec l\'exemple, puis corrige ta fiche.')
    # ---------- 6 Je réutilise
    A_, B_ = VIEUX[k]; NM = {'lila': 'Lila', 'amine': 'Amine', 'salma': 'Salma', 'samir': 'Samir'}
    def dialogue(d):
        d.image(A_, 56, 200, 170, 180, NM[A_]); d.etiquette(100, 384, NM[A_], TEAL); d.image(B_, 1054, 200, 170, 180, NM[B_]); d.etiquette(1098, 384, NM[B_], ORANGE); G = s['lig']; h = min(100, (330 - 8 * (len(G) - 1)) / len(G)); cl = [e for _, e in p['formules']]
        for i, t in enumerate(G):
            t = re.sub(r'^— ', '', t); y = 164 + i * (h + 8); g = i % 2 == 0; x = 260 if g else 380; pt = ajuste(t, 590, h - 14, 24, 13, gras=False); b = d.bulle(x, y, 640, h, t, (x - 24, y + h / 2 + 6) if g else (x + 664, y + h / 2 + 6), pt, TEAL if g else ORANGE); d.clic(f'La réplique {i + 1} apparaît.', f'Que dit {NM[A_ if g else B_]} ?', t); d.entre(b, 'gauche' if g else 'droite', 0, 700)
        pol = [[d.carte(48 + i * 398, 510, 388, 118, BLANC), d.etiquette(64 + i * 398, 520, t, [TEAL, ORANGE, VERT][i], pt=15), d.texte(66 + i * 398, 552, 354, 72, e, ajuste(e, 344, 66, 22), True, an='m', nom=f'Formule {i + 1}')] for i, (t, e) in enumerate(p['formules'])]
        d.clic('Les trois formules utiles restent affichées. Les élèves jouent à deux, puis échangent les rôles.', 'Répétez, puis jouez le dialogue à deux.', ' '.join(cl)); [d.entre(g, 'fondu', 300 * i) for i, g in enumerate(pol)]
    D.diapo(dialogue, titre='Je parle : ' + s['acte'][0].lower() + s['acte'][1:] if largeur('Je parle : ' + s['acte'], 30, True, True) < 1180 else 'Je parle', etape=5, minutes=4, activite='Dialogue', consigne='Écoute, répète, puis joue avec ton voisin.')
    def jeu(d):
        d.forme(F.OVAL, 70, 170, 380, 380, OR, None, nom='Fond'); d.image(om(p['couv'][0]), 190, 180, 140, 140, s['t']); d.image(A_, 80, 320, 180, 190, NM[A_]); d.image(B_, 260, 320, 180, 190, NM[B_]); d.carte(490, 168, 480, 190, nom='Situation'); d.texte(512, 176, 436, 174, s['jeu'], ajuste(s['jeu'], 430, 160, 27), True, an='m', nom='Situation'); K = p['jeu']
        g = [[d.forme(F.ROUNDED_RECTANGLE, 490, 376 + i * 82, 480, 72, BLANC, VERT, t, ajuste(t, 400, 62, 20, gras=False), al='g', ray=12, nom=f'Critère {i + 1}', marge=(52, 2)), d.forme(F.RECTANGLE, 506, 400 + i * 82, 24, 24, BLANC, VERT, nom='Case')] for i, t in enumerate(K)]; d.clics[0].update(fais='Lire la situation.', dis=s['jeu'])
        d.clic('Les critères de réussite apparaissent.', 'Pour réussir, pensez à trois choses.', ' '.join(K)); [d.entre(z, 'fondu', 300 * i) for i, z in enumerate(g)]
        d.clic('Préparation à deux pendant trois minutes. La sonnerie annonce le passage devant la classe.', 'Préparez la scène, puis changez de rôle.', 'Exemple : ' + p['jex']); d.chrono(1106, 310, 100, 0, 180, 10, mode='ms', etiq='Préparation à deux')
        c = [d.image('p-coche', 508, 402 + i * 82, 20, 20, 'Critère réussi') for i in range(3)]; d.clic('Après chaque passage, les élèves cochent les critères.', 'Qu\'est-ce qui était réussi ?', 'Les trois critères sont respectés.'); [d.entre(z, 'zoom', 400 * i) for i, z in enumerate(c)]
    D.diapo(jeu, titre='À toi de jouer !', etape=5, minutes=6, activite='Jeu à deux', consigne='Prépare la scène avec ton voisin, puis joue-la.')
    # ---------- 7 Bilan
    retiens(D, [a for a, _ in p['retenir']], [b for _, b in p['retenir']])
    def corriges():
        def mots(d):
            u = 34
            while max(fin_x(composer(m, 0, 0, u)) for m in s['ml']) > 640: u -= 1
            c = Cahier(d, 48, 168, 800, 456, u, 114, 70); sept = []
            for i, (m, z) in enumerate(zip(s['ml'], p['dic'])):
                it = IT[i]; cp = composer(m, c.m + 40, c.ligne(i), u); e = poser(d, cp, BLEU, 5, nom=f'Mot {i + 1}'); o = []; j = -1
                for t, kk in it['segs']:
                    q = [x for x in t if x not in ' \n']; a = j + 1; j += len(q)
                    if kk: o += poser(d, cp[a:j + 1], ORANGE, 6, nom='Lettre à vérifier')
                y = 172 + i * 152; t = it['correction'][0][1]; g = [d.forme(F.ROUNDED_RECTANGLE, 872, y, 360, 138, VERTC, VERT, t, ajuste(t, 270, 120, 22), True, VERT, 'g', ray=14, nom=f'Point {i + 1}', marge=(62, 6)), d.pastille(886, y + 52, i + 1, 17, VERT)]
                d.clic(f'Le mot {i + 1} s\'écrit sur les lignes.', 'Comparez avec votre fiche, lettre par lettre.', m); d.entre(e, 'gauche', 0, 900); d.clic('Les lettres à vérifier se colorent.', 'Que faut-il vérifier ?', t); o and d.entre(o, 'fondu'); d.entre(g, 'fondu', 200)
        D.diapo(mots, titre='Correction du billet : les mots', etape=6, activite='Évaluation', consigne='Compare chaque mot et corrige en vert.')
        q, r, rl, i = p['b2']; preuve(D, {**s, 'phr': ['Lis le mot, puis colorie l\'image.'], 'retours': set(), 'titres': set()} if n == 22 else s, 2, q, [0 if n == 22 else i], r, 'Correction du billet : la question', 6, 'Évaluation')
    s['b2r'] = p['b2'][2]
    billet(D, [('Écris les trois mots dictés.', ('   ' if n == 16 else ', ').join(s['ml'])), (p['b2'][0], p['b2'][2])], 'Objectif atteint : les deux réponses sont justes.', 'C\'est votre billet de sortie. Travaillez seuls.', avant=' L\'enseignant dicte les trois mots au début, deux fois chacun.', corriges=corriges)
    bravo(D, 'À la maison : lis la fiche 1 à quelqu\'un de ta famille.')
    controler(D, DUREES); D.s = s; D.ar = AR; D.it = IT; return D
if __name__ == '__main__':
    n, out = int(sys.argv[1]), sys.argv[2]; os.makedirs(out, exist_ok=True); D = construire(n); D.sauver(f'{out}/FR {n:02d}.pptx')
    for d in D.diapos:
        if d.alertes: print(f'  ! diapo {d.num} « {d.titre} » :', *d.alertes[:4], sep='\n      ')
    print('FR', n, 'diapositives', len(D.diapos), 'clics', sum(len(d.clics) - 1 for d in D.diapos))
    if len(sys.argv) > 3: construire(n, True).sauver(f'{out}/etats.pptx'); i = 0; fin = [(i := i + len(d.clics)) for d in D.diapos if not d.cachee]; open(f'{out}/fin.txt', 'w').write(' '.join(map(str, fin)))
