"""Règles de mathématiques : vocabulaire, mémorisation active, vérification, remédiation. Une entrée par séance.
rappel : phrases des séances précédentes, [mot] = caché. sens : à quoi sert l'opération. regle : [mot] caché dès le 2e affichage, {mot} caché au 3e.
formule : morceaux (texte, caché ?). questions : (question, réponse). remed : autre représentation, ligne par ligne. posee : groupes de clips manim/scenes_op.py."""
U, D, C, M, V, B, R = '1F4FA3', 'C2571A', '6B3FA0', 'A3246B', '1F7A3D', '713D1C', 'B3261E'
REGLES = {
 1: dict(
  rappel=[('Dans 347, le chiffre des dizaines est', '4'), ('10 unités font 1', 'dizaine'), ('10 dizaines font 1', 'centaine')],
  sens=dict(titre='L\'addition : à quoi sert-elle ?', question='Combien en tout ?', situations=[('tomato', 5, 3, 'Je réunis : 5 tomates et 3 tomates.'), ('coin', 5, 3, 'J\'ajoute : j\'ai 5 pièces, j\'en reçois 3.')],
   expr=[('5', 'premier terme', B), ('+', 'plus', '2B211B'), ('3', 'deuxième terme', B), ('=', 'égale', '2B211B'), ('8', 'somme', V)], propriete='5 + 3 = 3 + 5 : je peux changer l\'ordre, la somme ne change pas.',
   dire=['Je réunis ou j\'ajoute des quantités.', 'Les deux nombres sont les termes.', 'Le résultat s\'appelle la somme.']),
  posee=[('347 + 285 : je place les nombres', [('Où va chaque chiffre ?', 'Unités sous unités, dizaines sous dizaines, centaines sous centaines.'), ('Comment s\'appellent ces nombres ?', 'Deux termes. On cherche la somme.')]),
   ('347 + 285 : les unités', [('Par quelle colonne commencer ?', 'Par les unités : 7 et 5.'), ('7 + 5, combien ?', '12 unités.'), ('Peut-on écrire 12 dans une seule case ?', 'Non. 12 = 1 dizaine et 2 unités : j\'écris 2, je retiens 1.')]),
   ('347 + 285 : les dizaines', [('Quels nombres faut-il ajouter ?', '4 et 8, et la retenue 1.'), ('4 + 8 + 1, combien ?', '13 dizaines.'), ('Que deviennent 13 dizaines ?', '1 centaine et 3 dizaines : j\'écris 3, je retiens 1.')]),
   ('347 + 285 : les centaines', [('Que reste-t-il à ajouter ?', '3 et 2, et la retenue 1.'), ('3 + 2 + 1, combien ?', '6 centaines.'), ('Y a-t-il une retenue ?', 'Non : 6 est plus petit que 10. J\'écris 6.')]),
   ('347 + 285 = 632 : je vérifie', [('Comment s\'appelle 632 ?', '632 est la somme de 347 et de 285.'), ('Comment être sûr du résultat ?', 'Je fais l\'inverse : 632 − 285 = 347. C\'est juste.')])],
  regle=['J\'aligne les [unités] sous les {unités}.', 'Je commence par les [unités].', 'Quand une colonne donne [10] ou plus, je {retiens} [1] dans la colonne de {gauche}.'],
  formule=[('terme', 1), ('+', 0), ('terme', 1), ('=', 0), ('somme', 1)],
  questions=[('Quelle règle utiliser ?', 'L\'addition avec retenue.'), ('Que permet-elle de trouver ?', 'La somme : combien en tout.'), ('Pourquoi retenir 1 ?', '10 unités font 1 dizaine. Elle change de colonne.'), ('Que faut-il connaître ?', 'Les deux termes, bien alignés.'), ('Quelle unité écrire ?', 'Celle de l\'histoire : des DH, des kg, des élèves…'), ('Quand l\'utiliser ?', 'Quand on réunit ou quand on ajoute.')],
  remed=dict(consigne='Je coupe chaque nombre en morceaux.', tete=['', 'centaines', 'dizaines', 'unités'], coul=[B, C, D, U], lignes=[['347', '300', '40', '7'], ['285', '200', '80', '5'], ['en tout', '500', '120', '12']], fin='500 + 120 + 12 = 632', dire=['347, c\'est combien de centaines, de dizaines, d\'unités ?', 'Et 285 ?', 'J\'ajoute colonne par colonne.', 'Je réunis les trois morceaux : 500, puis 620, puis 632.'])),
}
