import sys; sys.path.insert(0,'/home/depinfo/le-stagiaire-scp/outils')
import cairo, duel as D, cast as K
from scp_lib import hexc, text, L
from scp import scp001, scp002, scp035
for n,f in [('SCP-001',lambda c,x,y: scp001.dessiner(c,x,y,1.0)),('SCP-002',lambda c,x,y: scp002.dessiner(c,x,y,1.0)),('SCP-035',lambda c,x,y: scp035.dessiner(c,x,y,1.0))]:
    D.FIGS[n]=(f,'?')
for n in K.PROTECTEURS+K.CAUCHEMARS:
    if n not in D.FIGS:
        fn=getattr(K,n.lower().replace('-',''))
        D.FIGS[n]=((lambda fn: lambda c,x,y: fn(c,x,y,1.0))(fn),'?')
SUR={'SCP-500':"LA PANACÉE",'SCP-662':"LE MAJORDOME",'SCP-529':"JOSIE LA DEMI-CHATTE",'SCP-2295':"L'OURS RAPIÉCÉ",'SCP-007':"LA PLANÈTE",
 'SCP-014':"L'HOMME DE BÉTON",'SCP-001':"LE GARDIEN",'SCP-682':"LE REPTILE",'SCP-939':"AUX MILLE VOIX",'SCP-087':"L'ESCALIER",
 'SCP-035':"LE MASQUE",'SCP-1471':"MALO",'SCP-060':"LE SQUELETTE DE FEU",'SCP-008':"LE PRION",'SCP-002':"LA CHAMBRE VIVANTE",
 'SCP-003':"LA CARTE VIVANTE",'SCP-966':"LES TUEURS DE SOMMEIL",'SCP-372':"LE PÉRIPHÉRIQUE",'SCP-513':"LA CLOCHE",'SCP-457':"L'HOMME QUI BRÛLE"}
cols=7; W=1900; cw,ch=230,330
groupes=[("PROTECTEURS",K.PROTECTEURS,D.BLEU),("CAUCHEMARS",K.CAUCHEMARS,D.ROUGE)]
H=120+sum(((len(g)+cols-1)//cols)*(ch+120)+110 for _,g,_ in groupes)
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(.04,.05,.08); c.paint()
text(c,"CASTING DUEL — %d SCP"%(len(K.PROTECTEURS)+len(K.CAUCHEMARS)),W/2,80,56,hexc('ffffff'),fnt='Anton')
y=150
for titre,g,th in groupes:
    text(c,titre,W/2,y+30,44,th['acc'],fnt='Anton'); y+=110
    for i,n in enumerate(g):
        cx=150+(i%cols)*265; cy=y+(i//cols)*(ch+120)+ch/2
        D.carte(c,cx,cy,n,th,w=cw,h=ch)
        sn=D.SURNOMS.get(n); sn=sn if isinstance(sn,str) else SUR.get(n,'')
        text(c,sn,cx,cy+ch/2+48,min(22,int(22*15/max(15,len(sn)))),hexc('dddddd'),fnt='Archivo Black')
    y+=((len(g)+cols-1)//cols)*(ch+120)
s.write_to_png('planche_cast.png')
