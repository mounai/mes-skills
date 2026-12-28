/* Version C : bilan final, commun aux deux groupes. Même structure et même barème que les versions A et B. */
const fr = {
 syll: [["gou",["gou","cou","jou"]],["bri",["bir","pri","bri"]],["man",["mon","man","nan"]],["chi",["chi","ci","ji"]]],
 mots: [["mouton",["bouton","mouton","menton"]],["poule",["boule","poule","pull"]],["dessin",["dessert","dessin","cousin"]],["chapeau",["château","chameau","chapeau"]]],
 intrus: [["pomme",["bras","jambe","pomme","tête"]],["mouton",["avion","mouton","train","camion"]],["été",["été","lundi","samedi","jeudi"]],["fourchette",["pantalon","chemise","robe","fourchette"]]],
 lectMots: ["lama","vélo","porte","niche","sapin","marron","tableau","champignon","orteil","voyage"],
 lectTexte: "À midi, Yassine mange chez sa tante avec sa petite sœur Aya. Il y a une bonne soupe sur la table. Près de la porte, le chat noir a très faim. Aya demande : « Tante, je peux donner du pain au chat ? » La tante sourit et dit : « Oui, mais pas trop ! » Les deux enfants regardent le chat manger. Ils rient beaucoup.",
 oralTexte: "Mercredi soir, Leïla va à la plage avec son frère. Elle ramasse des coquillages et son frère nage. Il y a du vent, alors elle met son pull. À huit heures, ils rentrent à la maison.",
 vf: [["Leïla va à la plage avec son frère.",1],["Son frère ramasse des coquillages.",0],["Il y a du vent.",1],["Ils rentrent à la maison à midi.",0]],
 titre: "Le ballon de Rachid",
 texte: ["Rachid a un ballon jaune. Ce soir, il joue dans la rue avec ses amis. Il tire très fort et le ballon monte sur le toit.","Rachid regarde le toit, puis il regarde ses amis. Il baisse la tête et il ne parle plus.","Soudain, sa grande sœur sort de la maison. Elle prend le long bâton du jardin et pousse le ballon. Il tombe ! Rachid dit : « Merci, Imane ! »"],
 comp: [["De quelle couleur est le ballon ?",["jaune","rouge","bleu"],"jaune"],["Où Rachid joue-t-il ?",["dans la cour","dans la rue","dans le jardin"],"dans la rue"],["Où est monté le ballon ?",null,"sur le toit"],["Comment s'appelle la sœur de Rachid ?",null,"Imane"],["Comment est Rachid quand le ballon est sur le toit ?",["content","triste","malade"],"triste (indice : « il baisse la tête »)"],["Pourquoi la sœur prend-elle un long bâton ?",null,"pour atteindre le ballon, parce que le toit est haut"]],
 langue: [["Il ……………… à la plage.",["va","vais","vas"],"va"],["J'……………… un frère.",["a","ai","as"],"ai"],["……………… fleurs sont belles.",["Le","La","Les"],"Les"],["Les ……………… roulent dans la rue.",["voiture","voitures"],"voitures"],["Tu ……………… en classe.",["suis","es","est"],"es"]],
 copie: "Le grand vélo est dans la cour.", dictee: ["robe","lune","sapin","étoile"],
 prod: "Écris trois phrases pour parler de ta famille ou de ton école : qui, où, ce que tu aimes.",
 oral: ["Qu'est-ce que tu aimes à l'école ?","Qu'est-ce que tu vas faire pendant les vacances ?"]
};
const ar = {
 syll: [["ذَا",["دَا","ذَا","زَا"]],["صُو",["صُو","سُو","ضُو"]],["عِي",["غِي","حِي","عِي"]],["طَا",["تَا","طَا","ظَا"]]],
 mots: [["سَيْفٌ",["صَيْفٌ","سَيْفٌ","ضَيْفٌ"]],["طِينٌ",["طِينٌ","تِينٌ","دِينٌ"]],["دَرَسَ",["دَرَّسَ","دَرْسٌ","دَرَسَ"]],["مَلْعَبٌ",["لَاعِبٌ","مَلْعَبٌ","لُعْبَةٌ"]]],
 intrus: [["سَرِيرٌ",["جَزَرٌ","بَصَلٌ","سَرِيرٌ","بَطَاطِسُ"]],["قِطَارٌ",["قِطَارٌ","أَسَدٌ","فِيلٌ","نَمِرٌ"]],["عُشٌّ",["قَمِيصٌ","سِرْوَالٌ","عُشٌّ","مِعْطَفٌ"]],["نَهْرٌ",["أَحْمَرُ","أَخْضَرُ","أَزْرَقُ","نَهْرٌ"]]],
 lectMots: ["نَارٌ","جَبَلٌ","حَلِيبٌ","قَلْبٌ","مِسْطَرَةٌ","دَرَّاجَةٌ","مِنْدِيلٌ","الطَّائِرَةُ","مُلْتَقًى","يَسْتَخْرِجُ"],
 lectTexte: "وَصَلَ سَعِيدٌ إِلَى الشَّاطِئِ ظُهْرًا وَمَعَهُ أُخْتُهُ الصُّغْرَى. قُرْبَ الصُّخُورِ، رَأَى سُلَحْفَاةً صَغِيرَةً عَالِقَةً فِي شَبَكَةٍ. قَالَ لِأُخْتِهِ: «هَلْ نُحَرِّرُهَا مِنَ الشَّبَكَةِ؟» أَجَابَتْ أُخْتُهُ مُسْرِعَةً: «نَعَمْ، سَأُسَاعِدُكَ الْآنَ!» قَطَعَ الطِّفْلَانِ الشَّبَكَةَ، وَعَادَتِ السُّلَحْفَاةُ إِلَى الْمَاءِ.",
 oralTexte: "يَوْمَ الْجُمُعَةِ، سَافَرَ كَمَالٌ إِلَى الْقَرْيَةِ مَعَ أُمِّهِ. رَكِبَا الْحَافِلَةَ وَجَلَسَا قُرْبَ النَّافِذَةِ. كَانَ الْجَوُّ حَارًّا، فَشَرِبَ كَمَالٌ الْمَاءَ. وَصَلَا إِلَى الْقَرْيَةِ عِنْدَ الْعَصْرِ.",
 vf: [["سَافَرَ كَمَالٌ إِلَى الْمَدِينَةِ.",0],["رَكِبَا الْحَافِلَةَ.",1],["كَانَ الْجَوُّ حَارًّا.",1],["وَصَلَا إِلَى الْقَرْيَةِ لَيْلًا.",0]],
 titre: "كِتَابُ هُدَى",
 texte: ["فِي عُطْلَةِ الصَّيْفِ، أَهْدَتِ الْعَمَّةُ كِتَابَ قِصَصٍ إِلَى هُدَى. وَضَعَتْ هُدَى الْكِتَابَ عَلَى كُرْسِيِّ الْحَدِيقَةِ، ثُمَّ ذَهَبَتْ لِتَلْعَبَ بِالْحَبْلِ. نَزَلَ الْمَطَرُ فَجْأَةً وَهِيَ دَاخِلَ الْبَيْتِ.","وَفِي الصَّبَاحِ، وَجَدَتِ الْأَوْرَاقَ مُبَلَّلَةً. جَفَّفَ أَخُوهَا الْأَوْرَاقَ تَحْتَ الشَّمْسِ. قَالَتْ هُدَى: «سَأَضَعُ كُتُبِي فِي الْخِزَانَةِ دَائِمًا!»"],
 comp: [["مَاذَا أَهْدَتِ الْعَمَّةُ إِلَى هُدَى؟",["حَبْلًا","كِتَابَ قِصَصٍ","كُرْسِيًّا"],"كِتَابَ قِصَصٍ"],["أَيْنَ وَضَعَتْ هُدَى الْكِتَابَ؟",["عَلَى الْكُرْسِيِّ","فِي الْخِزَانَةِ","فَوْقَ السَّرِيرِ"],"عَلَى الْكُرْسِيِّ"],["بِمَاذَا لَعِبَتْ هُدَى؟",null,"بِالْحَبْلِ"],["مَنْ جَفَّفَ الْأَوْرَاقَ؟",null,"أَخُوهَا"],["لِمَاذَا تَبَلَّلَتِ الْأَوْرَاقُ؟",["لِأَنَّ الْمَطَرَ نَزَلَ عَلَيْهَا","لِأَنَّ الْأَخَ غَسَلَهَا","لِأَنَّهَا سَقَطَتْ فِي النَّهْرِ"],"لِأَنَّ الْمَطَرَ نَزَلَ عَلَيْهَا (القرينة: «نَزَلَ الْمَطَرُ» والكتاب في الحديقة)"],["مَاذَا تَعَلَّمَتْ هُدَى مِمَّا حَدَثَ؟",null,"أَنْ تُحَافِظَ عَلَى كُتُبِهَا، أو أَنْ تَضَعَهَا فِي مَكَانِهَا"]],
 langue: [["……………… الْمُعَلِّمَةُ الدَّرْسَ.",["شَرَحَ","شَرَحَتِ","شَرَحُوا"],"شَرَحَتِ"],["هَذِهِ ……………… وَاسِعَةٌ.",["بَيْتٌ","مَلْعَبٌ","سَاحَةٌ"],"سَاحَةٌ"],["جَمْعُ كَلِمَةِ «بَابٌ» هُوَ ………………",["أَبْوَابٌ","بَابَانِ","بَوَّابُونَ"],"أَبْوَابٌ"],["هُمْ ……………… الْكُرَةَ.",["يَلْعَبُ","نَلْعَبُ","يَلْعَبُونَ"],"يَلْعَبُونَ"],["التِّلْمِيذَةُ ………………",["مُهَذَّبَةٌ","مُهَذَّبٌ","مُهَذَّبُونَ"],"مُهَذَّبَةٌ"]],
 copie: "يَزْرَعُ الْفَلَّاحُ الْأَشْجَارَ قُرْبَ النَّهْرِ.", dictee: ["دَارٌ","مَطْبَخٌ","سَيَّارَةٌ","الشَّمْسُ"],
 prod: "اُكْتُبْ ثَلَاثَ جُمَلٍ تَتَحَدَّثُ فِيهَا عَنْ أُسْرَتِكَ أَوْ مَدْرَسَتِكَ: مَنْ، وَأَيْنَ، وَمَا تُحِبُّ.",
 oral: ["مَاذَا تُحِبُّ فِي مَدْرَسَتِكَ؟","مَاذَا سَتَفْعَلُ فِي الْعُطْلَةِ؟"]
};
const ma = { dict:["608","1 035","9 021","40 500"], cmp:[["7 208","7 280","<"],["11 000","10 999",">"]], decomp:["6 000 + 200 + 5","6 205"], centaine:["3 472","4"],
 mental:[["7 + 8","15"],["4 + … = 10","6"],["le double de 35","70"],["la moitié de 80","40"],["8 × 6","48"],["52 × 10","520"],["100 − 25","75"],["59 + 6","65"]],
 as:[["4 568 + 1 674","6 242"],["3 409 + 793","4 202"],["7 604 − 3 258","4 346"],["5 000 − 637","4 363"]], md:[["439 × 6","2 634"],["37 × 46","1 702"],["91 ÷ 7","13"],["384 ÷ 6","64"]],
 f1:[5,8], f2:[4,6], fcmp:["3/9","7/9","<"], fadd:["3/8 + 2/8","5/8"], dlire:["neuf virgule quatre","تِسْعَةٌ فَاصِلَةٌ أَرْبَعَةٌ","9,4"], dcmp:["6,3","6,27",">"], dadd:["4,1 + 3,7","7,8"], dsub:["8,6 − 5,2","3,4"],
 mes:[["7 m = ………… cm","700"],["6 kg = ………… g","6 000"],["1 h 45 min = ………… min","105"]], heure:["15 h 25","16 h 00","35"], forme:["cercle","الدَّائِرَةُ","C"], droites:["perpendiculaires","الْمُتَعَامِدَانِ","2"], rect:[9,6,30,54],
 graphe:{t:"Arbres plantés par les classes",ta:"الْأَشْجَارُ الَّتِي غَرَسَتْهَا الْأَقْسَامُ",d:[["CE1",10],["CE2",20],["CM1",35],["CM2",40]],q:[["Combien d'arbres le CM1 a-t-il plantés ?","كَمْ شَجَرَةً غَرَسَ قِسْمُ CM1؟","35 arbres"],["Quelle classe a planté le moins d'arbres ?","أَيُّ قِسْمٍ غَرَسَ أَقَلَّ عَدَدٍ مِنَ الْأَشْجَارِ؟","le CE1"],["Combien d'arbres de plus au CM2 qu'au CE2 ?","بِكَمْ يَزِيدُ عَدَدُ أَشْجَارِ CM2 عَلَى أَشْجَارِ CE2؟","20 arbres"],["Combien d'arbres en tout ?","كَمْ شَجَرَةً فِي الْمَجْمُوعِ؟","105 arbres"]]},
 pb:[["Samir achète 4 bouteilles de jus. Une bouteille coûte 9 DH. Combien paie-t-il ?","اشْتَرَى سَمِيرٌ 4 قَارُورَاتِ عَصِيرٍ. ثَمَنُ الْقَارُورَةِ الْوَاحِدَةِ 9 دَرَاهِمَ. كَمْ سَيُؤَدِّي؟","4 × 9 = 36","36 DH"],["Nora a 100 DH. Elle achète un sac à 57 DH et une règle à 6 DH. Combien lui reste-t-il ?","لَدَى نُورَةَ 100 دِرْهَمٍ. اشْتَرَتْ حَقِيبَةً بِـ 57 دِرْهَمًا وَمِسْطَرَةً بِـ 6 دَرَاهِمَ. كَمْ بَقِيَ لَهَا؟","57 + 6 = 63 ; 100 − 63 = 37","37 DH"]] };
// Les classes portent les niveaux marocains, compréhensibles par les élèves.
const N={CE1:'3AEP',CE2:'4AEP',CM1:'5AEP',CM2:'6AEP'};ma.graphe=JSON.parse(JSON.stringify(ma.graphe).replace(/CE1|CE2|CM1|CM2/g,x=>N[x]).replace(/Combien d'arbres le 5AEP a-t-il/,"Combien d'arbres la classe de 5AEP a-t-elle").replace('"le 3AEP"','"la classe de 3AEP"').replace("au 6AEP qu'au 4AEP","en 6AEP qu'en 4AEP"));
module.exports = { fr, ar, ma };
