"""Grilles de saisie des tests (Excel). Usage : python generer-grilles.py <dossier-listes> <dossier-sortie>"""
import sys,glob,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.pagebreak import Break
from openpyxl.worksheet.page import PageMargins
from openpyxl.formatting.rule import CellIsRule
src,out=sys.argv[1:3];ep=sys.argv[3] if len(sys.argv)>3 else ''
TF={'intermediaire':'Bilan intermédiaire','final':'Bilan final'}.get(ep,'Test de positionnement');TA={'intermediaire':'التقويم المرحلي','final':'التقويم النهائي'}.get(ep,'رائز التموضع')
def eleves(g,ar):
    """Noms en caractères arabes pour l'arabe, latins pour le français et les mathématiques."""
    ws=openpyxl.load_workbook(glob.glob(f"{src}/Correspondance*")[0]).worksheets[0]
    d={r[1]:r[2 if ar else 3] for r in ws.iter_rows(values_only=True) if len(r)>3 and str(r[0]).strip() in (str(g),f"Groupe {g}") and isinstance(r[1],int)}
    assert sorted(d)==list(range(1,17)),d
    return [d[i] for i in range(1,17)]
FR=[("Ex. 1 Sons",4),("Ex. 1 Mots",4),("Ex. 2 Vocabulaire",4),("A Mots lus",10),("B Précision",3),("B Pauses, ton",3),("Ex. 3 Oral",4),("Ex. 4 Repérer",4),("Ex. 4 Déduire",2),("Ex. 5 Langue",5),("Ex. 6 Copie",5),("Ex. 7 Dictée",4),("Ex. 8 Phrases",4),("C Expression orale",4)]
AR=[("ت1 أصوات",4),("ت1 كلمات",4),("ت2 معجم",4),("أ كلمات مقروءة",10),("ب الدقة",3),("ب الوقف والتنغيم",3),("ت3 مسموع",4),("ت4 صريح",4),("ت4 ضمني",2),("ت5 لغة",5),("ت6 خط",5),("ت7 إملاء",4),("ت8 جمل",4),("ج تعبير شفهي",4)]
CF=["Sons et mots","Vocabulaire","Lire des mots","Lire un texte","Compréhension orale","Compréhension écrite","Langue","Geste et copie","Produire","Expression orale"]
CA=["الأصوات والكلمات","المعجم","قراءة الكلمات","قراءة النص","فهم المسموع","فهم المقروء","اللغة","الخط","الإنتاج الكتابي","التعبير الشفهي"]
GL=[[0,1],[2],[3],[4,5],[6],[7,8],[9],[10],[11,12],[13]]
MA=[("Ex. 1 Dictée",4),("Ex. 2 Comparer",4),("Ex. 3 Mental",8),("Ex. 4 + et −",4),("Ex. 5 × et ÷",4),("Ex. 6 Fractions",4),("Ex. 7 Décimaux",4),("Ex. 8 Mesures",4),("Ex. 9 Géométrie",4),("Ex. 10 Données",4),("Ex. 11 Problème 1",3),("Ex. 11 Problème 2",3)]
CM=["Numération","Calcul mental","Additions, soustractions","Multiplications, divisions","Fractions","Décimaux","Mesures","Géométrie","Données","Problèmes"]
GM=[[0,1],[2],[3],[4],[5],[6],[7],[8],[9],[10,11]]
F="Arial";thin=Side(style="thin",color="B5BEC6");B=Border(left=thin,right=thin,top=thin,bottom=thin)
H=PatternFill("solid",fgColor="1F4E66");IN=PatternFill("solid",fgColor="FFF9DB");GR=PatternFill("solid",fgColor="EEF2F5")
def feuille(wb,titre,ent,cols,comp,gr,noms,codes,ar,fluence,ens):
    ws=wb.create_sheet(titre);ws.sheet_view.rightToLeft=ar;n=len(cols);T=dict(
      nom="الاسم الكامل" if ar else "Nom et prénom",pr="الحضور" if ar else "Présence",mx="النقطة القصوى" if ar else "Maximum",
      tot="المجموع %" if ar else "Total %",mcl="كلمات/دقيقة" if ar else "Mots / min",e="رمز الخطأ" if ar else "Code d'erreur",
      ok="متحكم" if ar else "Acquis",ec="في طور التحكم" if ar else "En cours",na="غير متحكم" if ar else "Non acquis",
      moy="نسبة النجاح في الفوج" if ar else "Taux du groupe",nna="عدد غير المتحكمين" if ar else "Élèves non acquis",nec="عدد في طور التحكم" if ar else "Élèves en cours",
      pres="ح,غ" if ar else "P,A")
    P=T["pres"][0]
    ws["A1"]=ent;ws["A1"].font=Font(name=F,size=14,bold=True)
    ws["A2"]=("املأ الخانات الصفراء فقط. ح = حاضر، غ = غائب. اترك خانة التمرين فارغة إذا لم ينجز بعد." if ar else "Remplir seulement les cases jaunes. P = présent, A = absent. Laisser vide un exercice non encore passé.")
    ws["A2"].font=Font(name=F,size=10,italic=True)
    if ar:
        for q in("A1","A2"):ws[q].alignment=Alignment(horizontal="right",readingOrder=2)
    hr,mr,r0=4,5,6;c0=4;ex=c0+n
    heads=["N°",T["nom"],T["pr"]]+[c[0] for c in cols]+([T["mcl"]] if fluence else [])+[T["e"]+" 1",T["e"]+" 2",T["tot"]]
    ctot=len(heads);cc=ctot+2
    for j,h in enumerate(heads,1): ws.cell(hr,j,h)
    for k,h in enumerate(comp): ws.cell(hr,cc+k,h);ws.cell(hr,cc+len(comp)+1+k,h)
    ws.cell(3,cc,"نسبة التحكم حسب الكفاية" if ar else "Taux par compétence");ws.cell(3,cc+len(comp)+1,"مستوى التحكم" if ar else "Niveau de maîtrise")
    for c in (cc,cc+len(comp)+1): ws.cell(3,c).font=Font(name=F,bold=True,size=11)
    ws.cell(mr,2,T["mx"])
    for j,(_,m) in enumerate(cols): ws.cell(mr,c0+j,m)
    last=r0+15;dv=DataValidation(type="list",formula1=f'"{T["pres"]}"',allow_blank=True);ws.add_data_validation(dv);dv.add(f"C{r0}:C{last}")
    dc=DataValidation(type="list",formula1='"'+",".join(codes)+'"',allow_blank=True);ws.add_data_validation(dc)
    ce=ex+(1 if fluence else 0);dc.add(f"{L(ce)}{r0}:{L(ce+1)}{last}")
    for j,(h,m) in enumerate(cols):
        d=DataValidation(type="whole",operator="between",formula1="0",formula2=f"{L(c0+j)}${mr}",allow_blank=True,showErrorMessage=True,errorTitle="!",error=(f"0 - {m}"));ws.add_data_validation(d);d.add(f"{L(c0+j)}{r0}:{L(c0+j)}{last}")
    for i,nm in enumerate(noms):
        r=r0+i;ws.cell(r,1,i+1);ws.cell(r,2,nm)
        a,b=L(c0),L(c0+n-1)
        ws.cell(r,ctot,f'=IF(AND($C{r}="{P}",COUNT({a}{r}:{b}{r})={n}),SUM({a}{r}:{b}{r})/SUM({a}${mr}:{b}${mr}),"")')
        for k,g in enumerate(gr):
            x,y=L(c0+g[0]),L(c0+g[-1]);t=L(cc+k)
            ws.cell(r,cc+k,f'=IF(AND($C{r}="{P}",COUNT({x}{r}:{y}{r})={len(g)}),SUM({x}{r}:{y}{r})/SUM({x}${mr}:{y}${mr}),"")')
            ws.cell(r,cc+len(comp)+1+k,f'=IF({t}{r}="","",IF({t}{r}>=0.8,"{T["ok"]}",IF({t}{r}>=0.5,"{T["ec"]}","{T["na"]}")))')
    s0=last+2
    for q,lab in enumerate([T["moy"],T["nec"],T["nna"]]):
        ws.cell(s0+q,2,lab).font=Font(name=F,bold=True,size=10)
        for k in range(len(comp)):
            t=L(cc+k);u=L(cc+len(comp)+1+k)
            ws.cell(s0+q,cc+k,[f'=IF(COUNT({t}{r0}:{t}{last})=0,"",AVERAGE({t}{r0}:{t}{last}))',f'=COUNTIF({u}{r0}:{u}{last},"{T["ec"]}")',f'=COUNTIF({u}{r0}:{u}{last},"{T["na"]}")'][q])
            ws.cell(s0+q,cc+k).number_format="0%" if q==0 else "0"
    ws.cell(s0,ctot,f'=IF(COUNT({L(ctot)}{r0}:{L(ctot)}{last})=0,"",AVERAGE({L(ctot)}{r0}:{L(ctot)}{last}))').number_format="0%"
    end=cc+2*len(comp)
    for row in ws.iter_rows(min_row=hr,max_row=s0+2,max_col=end):
        for c in row:
            j=c.column
            if j in(ctot+1,cc+len(comp)):continue
            if c.row==last+1:continue
            if c.row>last and c.value is None:continue
            c.border=B;c.alignment=Alignment(horizontal=None if j==2 else "center",vertical="center",wrap_text=c.row==hr,readingOrder=2 if ar else 0)
            if c.row==hr:c.font=Font(name=F,bold=True,color="FFFFFF",size=9);c.fill=H
            elif c.row==mr:c.font=Font(name=F,bold=True,size=10);c.fill=GR
            else:
                c.font=Font(name=F,size=11,bold=c.row>last)
                if c.row<=last and 3<=j<ctot:c.fill=IN;c.font=Font(name=F,size=11,color="0000FF")
            if c.row<=last and c.row>=r0 and (j==ctot or cc<=j<cc+len(comp)):c.number_format="0%"
    zone=f"{L(cc+len(comp)+1)}{r0}:{L(end)}{last}"
    for t,col in((T["ok"],"CDEAD3"),(T["ec"],"FFE9B8"),(T["na"],"F8CFCB")):ws.conditional_formatting.add(zone,CellIsRule(operator="equal",formula=[f'"{t}"'],fill=PatternFill("solid",bgColor=col)))
    ws.row_dimensions[hr].height=48
    for q in range(mr,s0+3):ws.row_dimensions[q].height=21
    for j in range(1,end+1):ws.column_dimensions[L(j)].width=10
    ws.column_dimensions["A"].width=5;ws.column_dimensions["B"].width=30;ws.column_dimensions[L(ctot+1)].width=3;ws.column_dimensions[L(cc+len(comp))].width=3
    for k in range(len(comp)):ws.column_dimensions[L(cc+len(comp)+1+k)].width=14
    ws.freeze_panes="D6";ws.page_setup.orientation="landscape";ws.page_setup.paperSize=9;ws.page_setup.scale=58
    ws.page_margins=PageMargins(left=.4,right=.4,top=.5,bottom=.5);ws.print_title_cols="A:B"
    ws.col_breaks.append(Break(id=ctot+1));ws.col_breaks.append(Break(id=cc+len(comp)));ws.oddFooter.center.text="&P / &N"
    ws.print_area=f"A1:{L(end)}{s0+2}"
def aide(wb,lignes,ar):
    ws=wb.active;ws.title="التعليمات" if ar else "Mode d'emploi";ws.sheet_view.rightToLeft=ar
    for i,l in enumerate(lignes,1):
        for j,c in enumerate(l,1):
            x=ws.cell(i,j,c);x.font=Font(name=F,size=14 if i==1 else 11,bold=i==1);x.alignment=Alignment(wrap_text=j==1 and len(l)==1 and i>1,vertical="top",readingOrder=2 if ar else 0)
    ws.column_dimensions["A"].width=95
wb=openpyxl.Workbook()
aide(wb,[["Grilles de saisie · "+TF],["1. Choisir l'onglet de la discipline et du groupe."],["2. Pour chaque élève, choisir P (présent) ou A (absent), puis saisir les points de chaque exercice dans les cases jaunes."],["3. Une valeur au-dessus du maximum est refusée. Les taux et les niveaux se calculent seuls."],["4. Seuils : Acquis à partir de 80 %, En cours de 50 à 79 %, Non acquis sous 50 % (choix local à faire valider par l'inspecteur)."],["5. Les codes d'erreur sont expliqués dans le dossier de l'enseignant, partie 8."],["Exemple de ligne (élève fictif) : P ; 4 ; 3 ; 4 ; 7 ; 2 ; 1 ; 3 ; 3 ; 1 ; 4 ; 3 ; 2 ; 2 ; 3 donne 42 points sur 60, soit 70 %."]],False)
for g in(1,2):feuille(wb,f"Français G{g}",f"Français · Groupe {g} · {TF} · Enseignant : GHAZZAZ Abdelmounaim",FR,CF,GL,eleves(g,False),["L1","L2","L3","C1","C2","E1","E2","O1"],False,True,"")
for g in(1,2):feuille(wb,f"Maths G{g}",f"Mathématiques · Groupe {g} · {TF} · Enseignant : GHAZZAZ Abdelmounaim",MA,CM,GM,eleves(g,False),["N1","M1","P1","P2","F1","D1","G1","R1"],False,False,"")
wb.save(out+"/Grilles de saisie - français et maths.xlsx")
wb=openpyxl.Workbook()
aide(wb,[["شبكات تفريغ النتائج · "+TA],["1. اختر ورقة الفوج."],["2. اختر لكل متعلم ح (حاضر) أو غ (غائب)، ثم أدخل نقط كل تمرين في الخانات الصفراء."],["3. لا تقبل الخانة نقطة أكبر من القصوى. تحسب النسب والمستويات تلقائيا."],["4. العتبات: متحكم ابتداء من 80 %، في طور التحكم من 50 إلى 79 %، غير متحكم أقل من 50 % (اختيار محلي يصادق عليه المفتش)."],["5. رموز الأخطاء مشروحة في دليل الأستاذ، الجزء 8."],["مثال (متعلم وهمي): ح ؛ 4 ؛ 3 ؛ 4 ؛ 7 ؛ 2 ؛ 1 ؛ 3 ؛ 3 ؛ 1 ؛ 4 ؛ 3 ؛ 2 ؛ 2 ؛ 3 يعطي 42 نقطة من 60، أي 70 %."]],True)
for g in(1,2):feuille(wb,f"الفوج {g}",f"اللغة العربية · الفوج {g} · {TA} · الأستاذ: Mohamed Elmehdaoui",AR,CA,GL,eleves(g,True),["ق1","ق2","ق3","ف1","ف2","ك1","ك2","ش1"],True,True,"")
wb.save(out+"/Grilles de saisie - arabe.xlsx")
