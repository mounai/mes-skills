import sys
from moteur import *; from ecriture import *
ET=['Rituel','Objectif','Modelage','Ensemble','Seul','Je réutilise','Bilan']
for etats in (False,True):
    D=Deck('Essai',ET,etats=etats); D.entete='FR 01 · Je me prépare à bien écrire'
    for l in 'lit': D.diapo(lambda d:lettre(d,l),titre=f'J\'écris la lettre « {l} »',etape=2,consigne='Regarde bien la main, puis dis le geste avec moi.')
    def ch(d):
        c=d.carte(300,200,500,200,nom='Carte'); m=d.texte(300,230,500,120,'un lit',80,True,al='c',an='m'); b=d.etiquette(320,440,'Encore 10 s')
        d.clic('Le mot apparaît'); d.entre(m,'zoom'); f=d.chrono(1000,300,70,600,5); d.sort(m,'fondu',f)
        d.chrono(1000,520,70,0,10,ou=d.au_clic_sur(b)); d.clic('Le mot revient'); d.entre(m,'gauche')
    D.diapo(ch,titre='Chronomètre et cloche',etape=3,consigne='Regarde, puis écris.')
    D.sauver('/tmp/m5/essai%s.pptx'%('-etats' if etats else ''))
