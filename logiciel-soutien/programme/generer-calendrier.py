"""Calendrier de l'année (Excel). Usage : python generer-calendrier.py <sortie.xlsx>"""
import sys,json,subprocess,os,datetime as dt,openpyxl
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
ici=os.path.dirname(os.path.abspath(__file__))
D=json.loads(subprocess.check_output(["node",ici+"/calendrier.js","--json"]))
JO=["Dimanche","Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi"];NOM={"fr":"Français","ma":"Mathématiques","ar":"Arabe"};PR={"fm":"GHAZZAZ Abdelmounaim","ar":"Mohamed Elmehdaoui"}
COL={"fr":"DCE9F5","ma":"FCE9CF","ar":"DDF0E0"}
T={"fr":["Test de positionnement","Lecture individuelle et rattrapage"],"ma":["Test de positionnement","Correction expliquée"],"ar":["Test de positionnement","Lecture individuelle","Lecture individuelle","Rattrapage des absents"]}
F="Arial";t=Side(style="thin",color="AEB8C0");B=Border(left=t,right=t,top=t,bottom=t);H=PatternFill("solid",fgColor="1F4E66");Y=PatternFill("solid",fgColor="FFF9DB");G=PatternFill("solid",fgColor="E6E8EA")
def c(ws,r,k,v,fill=None,b=False,al="center",sz=10,col="000000",fmt=None):
    x=ws.cell(r,k,v);x.font=Font(name=F,size=sz,bold=b,color=col);x.border=B;x.alignment=Alignment(horizontal=al,vertical="center",wrap_text=True)
    if fill:x.fill=fill
    if fmt:x.number_format=fmt
def titre(ws,a,b):
    ws["A1"]=a;ws["A1"].font=Font(name=F,size=14,bold=True);ws["A2"]=b;ws["A2"].font=Font(name=F,size=10,italic=True)
def page(ws,n,rep,paysage=True):
    ws.page_setup.orientation="landscape" if paysage else "portrait";ws.page_setup.paperSize=9;ws.page_setup.fitToWidth=1;ws.page_setup.fitToHeight=0;ws.sheet_properties.pageSetUpPr.fitToPage=True;ws.print_title_rows=rep;ws.oddFooter.center.text="&P / &N";ws.page_margins.left=ws.page_margins.right=.4
date=lambda s:dt.date.fromisoformat(s)
S=D["seances"];X=D["sautees"];wb=openpyxl.Workbook()
# --- vue par semaine
ws=wb.active;ws.title="Par semaine";titre(ws,"Calendrier du soutien 2026-2027, par semaine","Semaine A : répartition initiale. Semaine B : groupes inversés dans les mêmes créneaux. FR = français, MA = mathématiques, AR = arabe, T = test. Le nombre est le numéro de la séance pour ce groupe.")
CR=[(0,"09:00"),(0,"10:45"),(1,"13:00"),(4,"13:00"),(6,"13:00")]
for k,h in enumerate(["Semaine du","A / B"]):c(ws,4,k+1,h,H,True,col="FFFFFF");c(ws,5,k+1,None,H);ws.merge_cells(start_row=4,end_row=5,start_column=k+1,end_column=k+1)
for i,(j,h) in enumerate(CR):
    q=3+2*i;fin={"09:00":"10:30","10:45":"12:15","13:00":"14:30"}[h]
    c(ws,4,q,f"{JO[j]} {h}-{fin}",H,True,col="FFFFFF");c(ws,4,q+1,None,H);ws.merge_cells(start_row=4,end_row=4,start_column=q,end_column=q+1);c(ws,5,q,"Groupe 1",H,True,col="FFFFFF");c(ws,5,q+1,"Groupe 2",H,True,col="FFFFFF")
sem={}
for x in S+X:
    d=date(x["date"]);sem.setdefault(d-dt.timedelta(days=x["jour"]),[]).append(x)
v0=[(date("2027-01-24"),"Vacances du 24 au 31 janvier"),(date("2027-03-21"),"Vacances du 21 au 28 mars"),(date("2027-05-09"),"Vacances du 9 au 16 mai")]
r=6;lignes=[(w,l) for w,l in sem.items()]+[(w,n) for w,n in v0]
for w,l in sorted(lignes,key=lambda z:z[0]):
    c(ws,r,1,w,fmt="DD/MM/YYYY",b=True)
    if isinstance(l,str):
        for k in range(2,13):c(ws,r,k,l if k==2 else None,G)
        ws.merge_cells(start_row=r,end_row=r,start_column=2,end_column=12);r+=1;continue
    c(ws,r,2,l[0]["semaine"],b=True)
    for k in range(3,13):c(ws,r,k,"—",G)
    for x in l:
        k=3+2*CR.index((x["jour"],x["debut"]))+x["groupe"]-1
        if "motif" in x:c(ws,r,k,"Vacances" if x["motif"]=="Vacances" else "Férié",G,sz=9)
        else:c(ws,r,k,f'{x["code"][:2]} {x["code"][2:]}',PatternFill("solid",fgColor=COL[x["disc"]]))
    r+=1
ws.column_dimensions["A"].width=13;ws.column_dimensions["B"].width=7
for k in range(3,13):ws.column_dimensions[L(k)].width=11.5
for q in range(6,r):ws.row_dimensions[q].height=18
ws.row_dimensions[4].height=20;ws.freeze_panes="C6";page(ws,r,"4:5")
# --- liste
ws=wb.create_sheet("Liste des séances");titre(ws,"Liste des séances","Colonnes jaunes à remplir après la séance : choisir Oui ou Non, puis noter une observation si besoin.")
E=["Date","Jour","Horaire","Semaine","Enseignant","Groupe","Discipline","Séance","Contenu","Réalisée","Observation"]
for k,h in enumerate(E):c(ws,4,k+1,h,H,True,col="FFFFFF")
r=5
for x in sorted(S,key=lambda x:(x["date"],x["debut"],x["groupe"])):
    f=PatternFill("solid",fgColor=COL[x["disc"]]);txt=T[x["disc"]][x["numero"]-1] if x["phase"]=="tests" else f'Séance {x["numero"]} du programme'
    for k,v in enumerate([date(x["date"]),JO[x["jour"]],f'{x["debut"]}-{x["fin"]}',x["semaine"],PR[x["prof"]],f'Groupe {x["groupe"]}',NOM[x["disc"]],x["code"],txt,None,None]):
        c(ws,r,k+1,v,Y if k>8 else f if k in(6,7) else None,al="left" if k in(4,8,10) else "center",fmt="DD/MM/YYYY" if k==0 else None)
    r+=1
der=r-1
for k,w in enumerate([12,11,13,9,24,11,15,9,32,10,34]):ws.column_dimensions[L(k+1)].width=w
v=DataValidation(type="list",formula1='"Oui,Non"',allow_blank=True);ws.add_data_validation(v);v.add(f"J5:J{der}");ws.auto_filter.ref=f"A4:K{der}";ws.freeze_panes="A5";page(ws,r,"4:4")
# --- synthèse
ws=wb.create_sheet("Synthèse");titre(ws,"Séances et heures par groupe et par enseignant","Tout se calcule à partir de la liste. Une séance dure 1 h 30.")
for k,h in enumerate(["Groupe ou enseignant","Discipline","Séances prévues","Heures prévues","Séances réalisées","Heures réalisées","Reste à faire"]):c(ws,4,k+1,h,H,True,col="FFFFFF")
c(ws,4,9,"Durée d'une séance (h)",H,True,col="FFFFFF");c(ws,5,9,1.5,Y,col="0000FF");r=5;P="'Liste des séances'!"
rg=lambda q:f"{P}${q}$5:${q}${der}"
for a,colo,ds in [("Groupe 1","F",NOM.values()),("Groupe 2","F",NOM.values()),(PR["fm"],"E",["Français","Mathématiques"]),(PR["ar"],"E",["Arabe"])]:
    r1=r
    for di in ds:
        base=f'{rg(colo)},$A{r},{rg("G")},$B{r}'
        for k,v in enumerate([a,di,f"=COUNTIFS({base})",f"=C{r}*$I$5",f'=COUNTIFS({base},{rg("J")},"Oui")',f"=E{r}*$I$5",f"=C{r}-E{r}"]):c(ws,r,k+1,v,al="left" if k<2 else "center",fmt="0.0" if k in(3,5) else None)
        r+=1
    for k,v in enumerate([a,"Total"]+[f"=SUM({q}{r1}:{q}{r-1})" for q in "CDEFG"]):c(ws,r,k+1,v,G,True,al="left" if k<2 else "center",fmt="0.0" if k in(3,5) else None)
    r+=1
for q,w in zip("ABCDEFGHI",[26,17,16,16,17,17,14,3,16]):ws.column_dimensions[q].width=w
ws.row_dimensions[4].height=32;page(ws,r,"4:4")
# --- jours sans séance
ws=wb.create_sheet("Jours sans séance");titre(ws,"Créneaux sans séance","Dates de vacances et de fêtes lues sur des sites privés qui citent le texte ministériel n° 047.26. À vérifier sur l'original.")
for k,h in enumerate(["Date","Jour","Motif"]):c(ws,4,k+1,h,H,True,col="FFFFFF")
for r,(a,j,m) in enumerate(sorted({(x["date"],x["jour"],x["motif"]) for x in X}),5):c(ws,r,1,date(a),fmt="DD/MM/YYYY");c(ws,r,2,JO[j]);c(ws,r,3,m,al="left")
for q,w in zip("ABC",[14,14,44]):ws.column_dimensions[q].width=w
page(ws,r,"4:4",False)
wb.save(sys.argv[1])
