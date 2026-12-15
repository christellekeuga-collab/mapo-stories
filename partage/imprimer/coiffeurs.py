import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
S=sys.argv[1]; F=S+'/font/'
pdfmetrics.registerFont(TTFont("CG",F+"CG-600.ttf")); pdfmetrics.registerFont(TTFont("CGm",F+"CG-500.ttf"))
pdfmetrics.registerFont(TTFont("D","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"));pdfmetrics.registerFont(TTFont("DB","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
from reportlab.lib.fonts import addMapping; addMapping("D",0,0,"D"); addMapping("D",1,0,"DB")
G=colors.HexColor("#58624B"); GOLD=colors.HexColor("#D9A040"); CR=colors.HexColor("#FAF1E6")
T=ParagraphStyle("t",fontName="CG",fontSize=34,textColor=G,alignment=1,leading=38)
ST=ParagraphStyle("st",fontName="CGm",fontSize=15,textColor=G,alignment=1,leading=19)
H=ParagraphStyle("h",fontName="CG",fontSize=19,leading=24,textColor=G,spaceBefore=14,spaceAfter=8)
P=ParagraphStyle("p",fontName="D",fontSize=11.5,leading=16)
B=ParagraphStyle("b",fontName="D",fontSize=10,leading=14,leftIndent=10,bulletIndent=0)
s=[Paragraph("MÂPÔ",T),Paragraph("Savons saponifiés à froid, faits main à Sussargues",ST),Spacer(1,10)]
ims=[Image(f"{S}/coif_{n}.jpg",165,165) for n in ["mini-douceur-retouche-pro","mini-eclat-retouche-pro","mini-peau-nette-retouche-pro"]]
t=Table([ims,[Paragraph(x,ParagraphStyle('c',fontName='CGm',fontSize=13,alignment=1,textColor=G)) for x in ["Douceur","Éclat","Peau nette"]]],colWidths=[175]*3); s+=[t,Spacer(1,6)]
s.append(Paragraph("Une idée cadeau à votre comptoir, pour Noël",H))
for x in ["Vos clientes cherchent un petit cadeau : elles le trouvent en payant, à côté de la caisse.",
"Mini coffret à <b>9,90 €</b> : 2 savons + 1 pochon sauve-savon + 1 petit savon offert. Coffret 3 savons à <b>13,80 €</b>.",
"Fabriqué ici, à Sussargues : vos clientes aiment acheter local.",
"Produits déclarés, liste des ingrédients sur chaque étiquette."]:
    s.append(Paragraph(x,B,bulletText="•"))
s.append(Paragraph("Le dépôt : zéro risque pour vous",H))
d=[["Vous n'achetez rien","Je dépose les coffrets et un petit présentoir."],
["Vous gagnez 30 %","Sur chaque coffret vendu : 2,97 € sur un mini, 4,14 € sur un coffret 3 savons."],
["Les invendus reviennent","Je reprends tout ce qui n'est pas vendu, sans frais."],
["Le point en fin de mois","On compte ensemble, vous me reversez 70 % des ventes."]]
t=Table([[Paragraph("<b>"+a+"</b>",P),Paragraph(b,P)] for a,b in d],colWidths=[150,375])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(0,-1),CR),("GRID",(0,0),(-1,-1),.4,colors.HexColor("#CFC3AE")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
s+=[t,Spacer(1,8)]
s.append(Paragraph("Contact : Instagram @mapocosmetics0 · Téléphone : ______________________",P))
s.append(Spacer(1,10)); s.append(Paragraph("Bon de dépôt",H))
HS=ParagraphStyle("hs",fontName="D",fontSize=7.5,leading=9)
bd=[[Paragraph(x,HS) for x in ["Date","Salon","Minis déposés","Coffrets 3 déposés","Vendus","Montant reversé (70 %)","Signatures"]],["","","","","","",""],["","","","","","",""]]
t=Table(bd,colWidths=[55,90,60,70,50,95,105],rowHeights=[28,34,34])
t.setStyle(TableStyle([("FONTNAME",(0,0),(-1,-1),"D"),("FONTSIZE",(0,0),(-1,-1),7.5),("GRID",(0,0),(-1,-1),.4,colors.grey),("BACKGROUND",(0,0),(-1,0),CR),("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
s.append(t)
SimpleDocTemplate(sys.argv[2],pagesize=A4,leftMargin=34,rightMargin=34,topMargin=28,bottomMargin=24).build(s)
