/* Contenu des tests de positionnement (référence 5AEP). Version A = groupe 1, version B = groupe 2. */
const fr = {
 A: {
  syll: [["cha",["ca","cha","ja"]],["pon",["pan","pon","bon"]],["fri",["fir","fri","vri"]],["tou",["tu","tou","dou"]]],
  mots: [["poisson",["poison","poisson","boisson"]],["gâteau",["gâteau","cadeau","bateau"]],["vent",["vont","font","vent"]],["cousin",["cousin","coussin","cuisine"]]],
  intrus: [["chaise",["pomme","banane","chaise","orange"]],["chat",["cahier","stylo","gomme","chat"]],["table",["rouge","table","vert","bleu"]],["voiture",["père","sœur","mère","voiture"]]],
  lectMots: ["midi","lune","robe","vache","jardin","bouton","cadeau","montagne","soleil","crayon"],
  lectTexte: "Le matin, Adil va à l'école avec son ami Omar. Ils marchent sur le trottoir. Devant l'école, une vieille dame porte un grand panier. Adil demande : « Madame, je peux vous aider ? » La dame sourit et dit : « Oui, merci mon petit ! » Les deux amis portent le panier jusqu'à sa maison. Ils sont contents.",
  oralTexte: "Samedi matin, Salma va au souk avec son père. Elle achète des tomates et des oranges. Il pleut, alors elle prend son parapluie. À midi, ils rentrent à la maison.",
  vf: [["Salma va au souk avec sa mère.",0],["Elle achète des oranges.",1],["Il fait chaud et il y a du soleil.",0],["Ils rentrent à la maison à midi.",1]],
  titre: "Le chat de Nadia",
  texte: ["Nadia a un petit chat gris. Il s'appelle Minou. Ce matin, Nadia ouvre la porte et Minou sort dans la rue.","Nadia cherche son chat derrière l'école, puis devant l'épicerie. Elle ne le trouve pas et elle pleure.","Soudain, elle entend « Miaou ! ». Minou est en haut d'un arbre. Le voisin prend une grande échelle et monte. Nadia dit : « Merci, monsieur ! »"],
  comp: [["De quelle couleur est le chat ?",["noir","gris","blanc"],"gris"],["Où Nadia cherche-t-elle d'abord son chat ?",["derrière l'école","devant l'épicerie","dans la maison"],"derrière l'école"],["Où est Minou ?",null,"en haut d'un arbre (accepter « dans l'arbre »)"],["Qui aide Nadia ?",null,"le voisin (accepter « le monsieur »)"],["Comment est Nadia quand elle ne trouve pas son chat ?",["contente","triste","fatiguée"],"triste (indice : « elle pleure »)"],["Pourquoi le voisin prend-il une échelle ?",null,"pour monter dans l'arbre, pour descendre ou prendre le chat"]],
  langue: [["Je ……………… à l'école.",["va","vais","vas"],"vais"],["Nous ……………… dix ans.",["avons","avez","ont"],"avons"],["……………… maison est grande.",["Le","La","Les"],"La"],["Les ……………… jouent dans la cour.",["enfant","enfants"],"enfants"],["Karim ……………… un élève.",["suis","es","est"],"est"]],
  copie: "Le petit chat dort sur la chaise.", dictee: ["moto","table","jardin","école"],
  prod: "Écris trois phrases pour te présenter : ton prénom, ton âge, ce que tu aimes.",
  oral: ["Où habites-tu ?","Qu'est-ce que tu fais le matin, avant l'école ?"]
 },
 B: {
  syll: [["cho",["co","cho","jo"]],["ban",["pan","bon","ban"]],["tra",["tar","tra","dra"]],["mou",["mu","mou","nou"]]],
  mots: [["dessert",["désert","dessert","dessin"]],["bouton",["mouton","bouton","bâton"]],["dent",["dont","dent","tant"]],["chameau",["chameau","chapeau","château"]]],
  intrus: [["cartable",["lundi","mardi","cartable","jeudi"]],["livre",["chien","livre","mouton","vache"]],["porte",["nez","main","pied","porte"]],["règle",["règle","pain","lait","fromage"]]],
  lectMots: ["moto","rose","lire","poche","matin","mouton","bateau","campagne","réveil","rayon"],
  lectTexte: "Le soir, Sara joue dans la cour avec sa cousine Hiba. Elles sautent à la corde. Près du mur, un petit oiseau ne bouge pas. Sara demande : « Hiba, tu peux venir m'aider ? » Hiba approche et dit : « Oui, il a très froid ! » Les deux filles posent l'oiseau dans une petite boîte. Elles sont fières.",
  oralTexte: "Dimanche après-midi, Karim va au jardin avec sa sœur. Il joue au ballon et sa sœur lit un livre. Il fait chaud, alors ils boivent de l'eau. À six heures, ils rentrent à la maison.",
  vf: [["Karim va au jardin avec sa sœur.",1],["Sa sœur joue au ballon.",0],["Il fait froid.",0],["Ils rentrent à la maison à six heures.",1]],
  titre: "Le cahier de Samir",
  texte: ["Samir a un cartable bleu. Ce matin, il marche vite vers l'école. Il arrive en classe et il ouvre son cartable. Il ne trouve pas son cahier !","Samir cherche sous la table, puis sous la chaise. Il regarde la maîtresse et il a peur.","Soudain, sa petite sœur arrive de la maison. Elle a le cahier dans la main. Samir dit : « Merci, Lina ! »"],
  comp: [["De quelle couleur est le cartable ?",["bleu","rouge","noir"],"bleu"],["Où Samir cherche-t-il d'abord son cahier ?",["sous la chaise","sous la table","dans la cour"],"sous la table"],["Qu'est-ce que Samir ne trouve pas ?",null,"son cahier"],["Comment s'appelle la sœur de Samir ?",null,"Lina"],["Comment est Samir quand il ne trouve pas son cahier ?",["content","fatigué","inquiet"],"inquiet (indice : « il a peur »)"],["Où était le cahier de Samir ?",null,"à la maison (indice : sa sœur arrive de la maison avec le cahier)"]],
  langue: [["Tu ……………… au marché.",["va","vais","vas"],"vas"],["Ils ……………… un ballon.",["a","avons","ont"],"ont"],["……………… stylo est bleu.",["Le","La","Les"],"Le"],["Les ……………… dorment sur le lit.",["chats","chat"],"chats"],["Je ……………… content.",["suis","es","est"],"suis"]],
  copie: "La petite fille lit dans le jardin.", dictee: ["vélo","porte","matin","élève"],
  prod: "Écris trois phrases pour présenter un ami ou une amie : son prénom, son âge, ce qu'il ou elle aime.",
  oral: ["Combien de frères et de sœurs as-tu ?","Qu'est-ce que tu fais le soir, après l'école ?"]
 }
};
const ar = {
 A: {
  syll: [["صَا",["سَا","صَا","زَا"]],["قُو",["كُو","قُو","فُو"]],["طِي",["تِي","دِي","طِي"]],["حَا",["حَا","هَا","خَا"]]],
  mots: [["سُورَةٌ",["صُورَةٌ","سُورَةٌ","ثَوْرَةٌ"]],["قَلْبٌ",["كَلْبٌ","قَلَمٌ","قَلْبٌ"]],["كَتَبَ",["كَتَبَ","كَاتَبَ","كَتَّبَ"]],["مُدَرِّسٌ",["مَدْرَسَةٌ","مُدَرِّسٌ","دَرْسٌ"]]],
  intrus: [["كُرْسِيٌّ",["تُفَّاحَةٌ","مَوْزَةٌ","كُرْسِيٌّ","بُرْتُقَالَةٌ"]],["قِطَّةٌ",["قَلَمٌ","دَفْتَرٌ","مِمْحَاةٌ","قِطَّةٌ"]],["سَيَّارَةٌ",["أَبٌ","سَيَّارَةٌ","أُخْتٌ","جَدَّةٌ"]],["مِفْتَاحٌ",["مَطَرٌ","رِيحٌ","ثَلْجٌ","مِفْتَاحٌ"]]],
  lectMots: ["بَابٌ","قَمَرٌ","كِتَابٌ","شَمْسٌ","مَدْرَسَةٌ","سَيَّارَةٌ","عُصْفُورٌ","الشَّجَرَةُ","مُسْتَشْفًى","يَسْتَيْقِظُ"],
  lectTexte: "خَرَجَتْ مَرْيَمُ مِنَ الْبَيْتِ صَبَاحًا وَمَعَهَا أَخُوهَا الصَّغِيرُ. فِي الطَّرِيقِ، رَأَتْ قِطَّةً صَغِيرَةً تَرْتَجِفُ مِنَ الْبَرْدِ. قَالَتْ لِأَخِيهَا: «هَلْ نَأْخُذُهَا إِلَى الْبَيْتِ؟» أَجَابَ أَخُوهَا فَرِحًا: «نَعَمْ، سَأُعْطِيهَا الْحَلِيبَ!» عَادَ الطِّفْلَانِ إِلَى الْبَيْتِ، وَوَضَعَا الْقِطَّةَ قُرْبَ الْمِدْفَأَةِ.",
  oralTexte: "يَوْمَ السَّبْتِ، ذَهَبَ أَحْمَدُ إِلَى السُّوقِ مَعَ أَبِيهِ. اشْتَرَى الْأَبُ السَّمَكَ وَالْخُضَرَ. كَانَ الْجَوُّ مُمْطِرًا، فَحَمَلَ أَحْمَدُ الْمِظَلَّةَ. عَادَا إِلَى الْبَيْتِ عِنْدَ الظُّهْرِ.",
  vf: [["ذَهَبَ أَحْمَدُ إِلَى السُّوقِ مَعَ أُمِّهِ.",0],["اشْتَرَى الْأَبُ السَّمَكَ.",1],["كَانَ الْجَوُّ حَارًّا.",0],["عَادَا إِلَى الْبَيْتِ عِنْدَ الظُّهْرِ.",1]],
  titre: "شُجَيْرَةُ سَلْمَى",
  texte: ["فِي يَوْمِ الشَّجَرَةِ، أَحْضَرَ الْمُعَلِّمُ شُجَيْرَاتٍ إِلَى الْمَدْرَسَةِ. اخْتَارَتْ سَلْمَى شُجَيْرَةَ زَيْتُونٍ، وَحَفَرَتْ حُفْرَةً قُرْبَ السُّورِ. غَرَسَتِ الشُّجَيْرَةَ ثُمَّ سَقَتْهَا بِالْمَاءِ.","وَبَعْدَ أُسْبُوعٍ، لَاحَظَتْ أَنَّ الْأَوْرَاقَ بَدَأَتْ تَصْفَرُّ. أَسْرَعَتْ سَلْمَى إِلَى الصُّنْبُورِ وَمَلَأَتِ الدَّلْوَ. قَالَتْ: «لَنْ أَنْسَاكِ بَعْدَ الْيَوْمِ!»"],
  comp: [["مَاذَا أَحْضَرَ الْمُعَلِّمُ إِلَى الْمَدْرَسَةِ؟",["كُتُبًا","شُجَيْرَاتٍ","أَزْهَارًا"],"شُجَيْرَاتٍ"],["أَيْنَ حَفَرَتْ سَلْمَى الْحُفْرَةَ؟",["قُرْبَ السُّورِ","قُرْبَ الْبَابِ","قُرْبَ الْقِسْمِ"],"قُرْبَ السُّورِ"],["مَا نَوْعُ الشُّجَيْرَةِ الَّتِي اخْتَارَتْهَا سَلْمَى؟",null,"شُجَيْرَةُ زَيْتُونٍ"],["مَتَى لَاحَظَتْ سَلْمَى أَنَّ الْأَوْرَاقَ تَصْفَرُّ؟",null,"بَعْدَ أُسْبُوعٍ"],["لِمَاذَا بَدَأَتِ الْأَوْرَاقُ تَصْفَرُّ؟",["لِأَنَّ الْمُعَلِّمَ قَطَعَهَا","لِأَنَّ سَلْمَى نَسِيَتْ سَقْيَهَا","لِأَنَّ السُّورَ سَقَطَ"],"لِأَنَّ سَلْمَى نَسِيَتْ سَقْيَهَا (القرينة: «لَنْ أَنْسَاكِ»)"],["كَيْفَ عَرَفْتَ أَنَّ سَلْمَى تَهْتَمُّ بِشُجَيْرَتِهَا؟",null,"أَسْرَعَتْ لِتَسْقِيَهَا، أو قَالَتْ: لَنْ أَنْسَاكِ (تقبل كل قرينة من النص)"]],
  langue: [["……………… التِّلْمِيذَةُ إِلَى الْقِسْمِ.",["دَخَلَ","دَخَلَتِ","دَخَلُوا"],"دَخَلَتِ"],["هَذِهِ ……………… جَمِيلَةٌ.",["كِتَابٌ","قَلَمٌ","صُورَةٌ"],"صُورَةٌ"],["جَمْعُ كَلِمَةِ «قَلَمٌ» هُوَ ………………",["أَقْلَامٌ","قَلَمَانِ","قَلَمُونَ"],"أَقْلَامٌ"],["نَحْنُ ……………… الدَّرْسَ.",["يَكْتُبُ","نَكْتُبُ","أَكْتُبُ"],"نَكْتُبُ"],["الْوَلَدُ ………………",["مُجْتَهِدَةٌ","مُجْتَهِدُونَ","مُجْتَهِدٌ"],"مُجْتَهِدٌ"]],
  copie: "يَلْعَبُ الْأَطْفَالُ فِي سَاحَةِ الْمَدْرَسَةِ.", dictee: ["نَارٌ","مَكْتَبٌ","سَبُّورَةٌ","الشَّارِعُ"],
  prod: "اُكْتُبْ ثَلَاثَ جُمَلٍ تُقَدِّمُ فِيهَا نَفْسَكَ: اسْمَكَ، وَسِنَّكَ، وَمَا تُحِبُّ.",
  oral: ["أَيْنَ تَسْكُنُ؟","مَاذَا تَفْعَلُ صَبَاحًا قَبْلَ الذَّهَابِ إِلَى الْمَدْرَسَةِ؟"]
 },
 B: {
  syll: [["ضَا",["دَا","ضَا","ظَا"]],["ثُو",["سُو","تُو","ثُو"]],["غِي",["غِي","عِي","خِي"]],["هَا",["حَا","هَا","خَا"]]],
  mots: [["صُورَةٌ",["سُورَةٌ","صُورَةٌ","ثَوْرَةٌ"]],["كَلْبٌ",["قَلْبٌ","كَلْبٌ","قَلَمٌ"]],["عَلِمَ",["عَلَّمَ","عَالِمٌ","عَلِمَ"]],["مُعَلِّمٌ",["مُعَلِّمٌ","مَعْلُومٌ","عِلْمٌ"]]],
  intrus: [["كِتَابٌ",["حِصَانٌ","بَقَرَةٌ","كِتَابٌ","خَرُوفٌ"]],["بَابٌ",["يَدٌ","عَيْنٌ","أَنْفٌ","بَابٌ"]],["مِسْطَرَةٌ",["خُبْزٌ","مِسْطَرَةٌ","حَلِيبٌ","جُبْنٌ"]],["شَجَرَةٌ",["طَبِيبٌ","نَجَّارٌ","مُعَلِّمٌ","شَجَرَةٌ"]]],
  lectMots: ["دَارٌ","وَلَدٌ","حِصَانٌ","بَحْرٌ","مَكْتَبَةٌ","تُفَّاحَةٌ","صُنْدُوقٌ","السَّمَكَةُ","مُسْتَوًى","يَسْتَعْمِلُ"],
  lectTexte: "ذَهَبَ يُوسُفُ إِلَى الْحَقْلِ مَسَاءً وَمَعَهُ جَدُّهُ الْعَجُوزُ. تَحْتَ الشَّجَرَةِ، وَجَدَ عُصْفُورًا صَغِيرًا سَقَطَ مِنَ الْعُشِّ. قَالَ لِجَدِّهِ: «هَلْ نُعِيدُهُ إِلَى أُمِّهِ؟» أَجَابَ جَدُّهُ مُبْتَسِمًا: «نَعَمْ، سَأُحْضِرُ السُّلَّمَ!» صَعِدَ الْجَدُّ إِلَى الشَّجَرَةِ، وَوَضَعَ الْعُصْفُورَ دَاخِلَ الْعُشِّ.",
  oralTexte: "يَوْمَ الْأَحَدِ، زَارَتْ هِنْدُ جَدَّتَهَا مَعَ أُخْتِهَا. أَعَدَّتِ الْجَدَّةُ الشَّايَ وَالْحَلْوَى. كَانَ الْجَوُّ بَارِدًا، فَجَلَسْنَ قُرْبَ الْمِدْفَأَةِ. رَجَعَتِ الْبِنْتَانِ إِلَى الْبَيْتِ مَسَاءً.",
  vf: [["زَارَتْ هِنْدُ جَدَّتَهَا مَعَ أُخْتِهَا.",1],["أَعَدَّتِ الْجَدَّةُ الْحَسَاءَ.",0],["كَانَ الْجَوُّ بَارِدًا.",1],["رَجَعَتِ الْبِنْتَانِ إِلَى الْبَيْتِ صَبَاحًا.",0]],
  titre: "دَرَّاجَةُ عُمَرَ",
  texte: ["يَوْمَ الْعِيدِ، أَهْدَى الْجَدُّ دَرَّاجَةً إِلَى عُمَرَ. رَكِبَ عُمَرُ الدَّرَّاجَةَ الْحَمْرَاءَ، وَانْطَلَقَ مُسْرِعًا نَحْوَ الْحَدِيقَةِ. لَمْ يَنْتَبِهْ إِلَى الْحَجَرِ، فَسَقَطَ عَلَى الْأَرْضِ.","وَبَعْدَ دَقَائِقَ، وَصَلَتْ أُخْتُهُ وَمَسَحَتْ دُمُوعَهُ. وَفِي الْغَدِ، وَضَعَ عُمَرُ الْخُوذَةَ عَلَى رَأْسِهِ. قَالَ: «سَأَسِيرُ بِبُطْءٍ هَذِهِ الْمَرَّةَ!»"],
  comp: [["مَاذَا أَهْدَى الْجَدُّ إِلَى عُمَرَ؟",["كُرَةً","خُوذَةً","دَرَّاجَةً"],"دَرَّاجَةً"],["إِلَى أَيْنَ انْطَلَقَ عُمَرُ؟",["نَحْوَ الْحَدِيقَةِ","نَحْوَ الْمَدْرَسَةِ","نَحْوَ السُّوقِ"],"نَحْوَ الْحَدِيقَةِ"],["مَا لَوْنُ الدَّرَّاجَةِ؟",null,"حَمْرَاءُ (يقبل: أَحْمَرُ)"],["مَنْ مَسَحَ دُمُوعَ عُمَرَ؟",null,"أُخْتُهُ"],["كَيْفَ كَانَ عُمَرُ بَعْدَ سُقُوطِهِ؟",["يَضْحَكُ","يَبْكِي","يَنَامُ"],"يَبْكِي (القرينة: «مَسَحَتْ دُمُوعَهُ»)"],["لِمَاذَا وَضَعَ عُمَرُ الْخُوذَةَ فِي الْغَدِ؟",null,"لِيَحْمِيَ رَأْسَهُ إِذَا سَقَطَ"]],
  langue: [["……………… الْبِنْتُ الْكِتَابَ.",["قَرَأَ","قَرَأَتِ","قَرَؤُوا"],"قَرَأَتِ"],["هَذَا ……………… كَبِيرٌ.",["مَدْرَسَةٌ","حَدِيقَةٌ","بَيْتٌ"],"بَيْتٌ"],["جَمْعُ كَلِمَةِ «كِتَابٌ» هُوَ ………………",["كُتُبٌ","كِتَابَانِ","كَاتِبُونَ"],"كُتُبٌ"],["أَنَا ……………… الْمَاءَ.",["نَشْرَبُ","أَشْرَبُ","تَشْرَبُ"],"أَشْرَبُ"],["الْبِنْتُ ………………",["نَشِيطٌ","نَشِيطُونَ","نَشِيطَةٌ"],"نَشِيطَةٌ"]],
  copie: "يَجْلِسُ الْأَوْلَادُ فِي حَدِيقَةِ الْمَدِينَةِ.", dictee: ["فَارٌ","مَلْعَبٌ","طَبَّاخَةٌ","السُّوقُ"],
  prod: "اُكْتُبْ ثَلَاثَ جُمَلٍ تُقَدِّمُ فِيهَا صَدِيقَكَ أَوْ صَدِيقَتَكَ: الِاسْمَ، وَالسِّنَّ، وَمَا يُحِبُّ.",
  oral: ["كَمْ أَخًا وَأُخْتًا لَكَ؟","مَاذَا تَفْعَلُ مَسَاءً بَعْدَ الْمَدْرَسَةِ؟"]
 }
};
const ma = {
 A: { dict:["305","1 042","6 018","20 700"], cmp:[["4 520","4 502",">"],["9 999","10 010","<"]], decomp:["3 000 + 400 + 7","3 407"], centaine:["5 831","8"],
  mental:[["8 + 7","15"],["6 + … = 10","4"],["le double de 15","30"],["la moitié de 40","20"],["6 × 7","42"],["25 × 10","250"],["100 − 35","65"],["39 + 9","48"]],
  as:[["2 346 + 1 587","3 933"],["4 208 + 965","5 173"],["5 403 − 1 278","4 125"],["3 000 − 846","2 154"]], md:[["347 × 6","2 082"],["58 × 24","1 392"],["96 ÷ 4","24"],["325 ÷ 5","65"]],
  f1:[3,5], f2:[3,4], fcmp:["2/7","5/7","<"], fadd:["1/5 + 3/5","4/5"], dlire:["trois virgule cinq","ثَلَاثَةٌ فَاصِلَةٌ خَمْسَةٌ","3,5"], dcmp:["4,7","4,65",">"], dadd:["2,5 + 1,3","3,8"], dsub:["6,4 − 2,1","4,3"],
  mes:[["3 m = ………… cm","300"],["2 kg = ………… g","2 000"],["1 h 30 min = ………… min","90"]], heure:["14 h 15","15 h 00","45"], forme:["rectangle","الْمُسْتَطِيلُ","B"], droites:["perpendiculaires","الْمُتَعَامِدَانِ","2"], rect:[8,5,26,40],
  graphe:{t:"Fruits vendus au souk (kg)",ta:"الْفَوَاكِهُ الْمَبِيعَةُ فِي السُّوقِ (kg)",d:[["Pommes",30],["Oranges",45],["Bananes",20],["Raisins",25]],q:[["Combien de kilogrammes d'oranges a-t-on vendus ?","كَمْ كِيلُوغْرَامًا مِنَ الْبُرْتُقَالِ بِيعَ؟","45 kg"],["Quel fruit a-t-on vendu le moins ?","مَا الْفَاكِهَةُ الْأَقَلُّ مَبِيعًا؟","les bananes"],["Combien de kilogrammes de pommes de plus que de bananes ?","بِكَمْ يَزِيدُ التُّفَّاحُ عَلَى الْمَوْزِ؟","10 kg"],["Combien de kilogrammes de fruits en tout ?","كَمْ كِيلُوغْرَامًا مِنَ الْفَوَاكِهِ فِي الْمَجْمُوعِ؟","120 kg"]]},
  pb:[["Amine achète 3 cahiers. Un cahier coûte 8 DH. Combien paie-t-il ?","اشْتَرَى أَمِينٌ 3 دَفَاتِرَ. ثَمَنُ الدَّفْتَرِ الْوَاحِدِ 8 دَرَاهِمَ. كَمْ سَيُؤَدِّي؟","3 × 8 = 24","24 DH"],["Salma a 100 DH. Elle achète un livre à 35 DH et une trousse à 28 DH. Combien lui reste-t-il ?","لَدَى سَلْمَى 100 دِرْهَمٍ. اشْتَرَتْ كِتَابًا بِـ 35 دِرْهَمًا وَمِقْلَمَةً بِـ 28 دِرْهَمًا. كَمْ بَقِيَ لَهَا؟","35 + 28 = 63 ; 100 − 63 = 37","37 DH"]] },
 B: { dict:["407","1 053","8 012","30 600"], cmp:[["6 304","6 340","<"],["10 001","9 989",">"]], decomp:["5 000 + 60 + 2","5 062"], centaine:["7 946","9"],
  mental:[["9 + 6","15"],["3 + … = 10","7"],["le double de 25","50"],["la moitié de 60","30"],["7 × 8","56"],["34 × 10","340"],["100 − 45","55"],["49 + 8","57"]],
  as:[["3 457 + 2 386","5 843"],["5 107 + 894","6 001"],["6 502 − 2 367","4 135"],["4 000 − 758","3 242"]], md:[["268 × 7","1 876"],["46 × 35","1 610"],["84 ÷ 6","14"],["432 ÷ 8","54"]],
  f1:[4,6], f2:[2,5], fcmp:["5/8","3/8",">"], fadd:["2/7 + 3/7","5/7"], dlire:["sept virgule deux","سَبْعَةٌ فَاصِلَةٌ اثْنَانِ","7,2"], dcmp:["5,38","5,4","<"], dadd:["3,2 + 2,6","5,8"], dsub:["7,9 − 4,5","3,4"],
  mes:[["5 m = ………… cm","500"],["4 kg = ………… g","4 000"],["2 h 10 min = ………… min","130"]], heure:["9 h 20","10 h 00","40"], forme:["carré","الْمُرَبَّعُ","D"], droites:["parallèles","الْمُتَوَازِيَانِ","1"], rect:[7,4,22,28],
  graphe:{t:"Livres empruntés à la bibliothèque",ta:"الْكُتُبُ الْمُعَارَةُ مِنَ الْمَكْتَبَةِ",d:[["Lundi",15],["Mardi",25],["Mercredi",10],["Jeudi",30]],q:[["Combien de livres a-t-on empruntés mardi ?","كَمْ كِتَابًا أُعِيرَ يَوْمَ الثُّلَاثَاءِ؟","25 livres"],["Quel jour a-t-on emprunté le moins de livres ?","فِي أَيِّ يَوْمٍ أُعِيرَ أَقَلُّ عَدَدٍ مِنَ الْكُتُبِ؟","mercredi"],["Combien de livres de plus jeudi que lundi ?","بِكَمْ يَزِيدُ عَدَدُ كُتُبِ الْخَمِيسِ عَلَى الِاثْنَيْنِ؟","15 livres"],["Combien de livres en tout ?","كَمْ كِتَابًا فِي الْمَجْمُوعِ؟","80 livres"]]},
  pb:[["Hind achète 5 stylos. Un stylo coûte 7 DH. Combien paie-t-elle ?","اشْتَرَتْ هِنْدٌ 5 أَقْلَامٍ. ثَمَنُ الْقَلَمِ الْوَاحِدِ 7 دَرَاهِمَ. كَمْ سَتُؤَدِّي؟","5 × 7 = 35","35 DH"],["Yassine a 100 DH. Il achète un ballon à 46 DH et une gourde à 29 DH. Combien lui reste-t-il ?","لَدَى يَاسِينَ 100 دِرْهَمٍ. اشْتَرَى كُرَةً بِـ 46 دِرْهَمًا وَقَارُورَةً بِـ 29 دِرْهَمًا. كَمْ بَقِيَ لَهُ؟","46 + 29 = 75 ; 100 − 75 = 25","25 DH"]] }
};
const C = require('./version-c.js'); fr.C = C.fr; ar.C = C.ar; ma.C = C.ma;
module.exports = { fr, ar, ma };
