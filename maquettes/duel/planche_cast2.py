import sys; sys.path.insert(0,'/home/depinfo/le-stagiaire-scp/outils')
import cairo, duel as D, cast2 as K
from scp_lib import hexc, text
from scp import scp002, scp035
D.FIGS['SCP-002']=(lambda c,x,y: scp002.dessiner(c,x,y,1.0),'?'); D.FIGS['SCP-035']=(lambda c,x,y: scp035.dessiner(c,x,y,1.0),'?')
for n in K.NOUVEAUX:
    fn=getattr(K,n.lower().replace('-','')); D.FIGS[n]=((lambda fn: lambda c,x,y: fn(c,x,y,1.0))(fn),'?')
# (surnom, protecteur, attaquant)
R={'SCP-173':("LA SCULPTURE","Fige ton agresseur","Bouge quand tu clignes"),
 'SCP-2521':("●●|●●●●●|●●|●","Emporte l'ennemi","Ne prononce pas son nom"),
 'SCP-049':("LE DOCTEUR PESTE","« Soigne » l'agresseur","Veut te « guérir »"),
 'SCP-096':("LE TIMIDE","Fonce sur l'agresseur","Tu as vu son visage"),
 'SCP-682':("LE REPTILE","Dévore l'ennemi","Déteste toute vie"),
 'SCP-087':("L'ESCALIER","Piège l'ennemi en bas","Tu descends sans fin"),
 'SCP-3008':("LE MAGASIN SANS FIN","Cachette infinie","Le magasin te perd"),
 'SCP-106':("LE VIEIL HOMME","Aspire l'ennemi au sol","Te tire sous le sol"),
 'SCP-999':("LA GELÉE","Chatouille la peur","Ne te lâche plus"),
 'SCP-093':("LE DISQUE ROUGE","Fuite par le miroir","T'aspire dans le miroir"),
 'SCP-5031':("LE MONSTRE CUISTOT","Cuisine pour toi","Chasse dès qu'on détourne"),
 'SCP-914':("LA MACHINE","Raffine une arme","Te règle sur « très fin »"),
 'SCP-426':("LE GRILLE-PAIN","Grille l'ennemi","Tu te crois grille-pain"),
 'SCP-4999':("CELUI QUI VEILLE","Ne te laisse pas seul","N'apparaît qu'à la fin"),
 'SCP-2006':("TROP EFFRAYANT","Fait fuir de peur","Devient ta pire peur"),
 'SCP-1048':("L'OURS BÂTISSEUR","Câlin réconfortant","Fabrique des copies"),
 'SCP-076':("ABEL","Guerrier invincible","Lames des ténèbres"),
 'SCP-990':("L'HOMME DES RÊVES","Te prévient en rêve","Hante tes rêves"),
 'SCP-085':("CASSY","Dessine une issue","Dessine ta cage"),
 'SCP-079':("LE VIEIL ORDI","Pirate les portes","Verrouille le site"),
 'SCP-1000':("LE PEUPLE OUBLIÉ","Gardien de la forêt","Le peuple se venge"),
 'SCP-1471':("MALO","Garde ton dos","Dans toutes tes photos"),
 'SCP-939':("AUX MILLE VOIX","Leurre l'ennemi","Imite un proche"),
 'SCP-035':("LE MASQUE","Possède l'ennemi","Veut que tu le portes"),
 'SCP-131':("LES YEUX-GOUTTES","Te préviennent","Te suivent partout"),
 'SCP-529':("JOSIE","Ronronne, rassure","Disparaît… et griffe"),
 'SCP-500':("LA PANACÉE","Te guérit de tout","Soigne ton ennemi"),
 'SCP-060':("LE SQUELETTE DE FEU","Brûle l'ennemi","Né des flammes"),
 'SCP-007':("LA PLANÈTE","Tempête miniature","T'attire en orbite"),
 'SCP-002':("LA CHAMBRE VIVANTE","Enferme l'ennemi","La pièce t'absorbe")}
ORDRE=['SCP-173','SCP-2521','SCP-049','SCP-096','SCP-682','SCP-087','SCP-3008','SCP-106','SCP-999','SCP-093','SCP-5031','SCP-914','SCP-426',
 'SCP-4999','SCP-2006','SCP-1048','SCP-076','SCP-990','SCP-085','SCP-079','SCP-1000','SCP-1471','SCP-939','SCP-035','SCP-131','SCP-529',
 'SCP-500','SCP-060','SCP-007','SCP-002']
NEUTRE={'fond0':hexc('120a1c'),'fond1':hexc('3a1f5e'),'acc':hexc('a98cff'),'clair':hexc('e2d4ff'),'sombre':hexc('1a1030')}
cols=6; cw,ch=250,350; px,py=315,560; W=cols*px+40
H=200+((len(ORDRE)+cols-1)//cols)*py
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(.04,.05,.08); c.paint()
text(c,"CASTING DUEL — 30 SCP · chacun peut être PROTECTEUR ou CAUCHEMAR",W/2,80,48,hexc('ffffff'),fnt='Anton')
text(c,"Top 20 des SCP les mieux notés (scp-wiki) + vos demandes + classiques",W/2,140,28,hexc('a9a9b8'),fnt='Archivo Black')
for i,n in enumerate(ORDRE):
    cx=20+px/2+(i%cols)*px; cy=210+(i//cols)*py+ch/2
    D.carte(c,cx,cy,n,NEUTRE,w=cw,h=ch,num=i+1)
    sn,p,a=R[n]; y=cy+ch/2+42
    if n=='SCP-2521':
        x=cx-118
        for g in (2,5,2,1):
            for _ in range(g): c.set_source_rgb(1,1,1); c.arc(x,y-8,8,0,6.29); c.fill(); x+=20
            c.rectangle(x-6,y-22,6,28); c.fill(); x+=12
    else: text(c,sn,cx,y,min(24,int(24*16/max(16,len(sn)))),hexc('ffffff'),fnt='Archivo Black')
    text(c,"PROTÈGE : "+p,cx,y+38,min(18,int(18*26/max(26,len(p)+10))),hexc('7fc4ff'),fnt='Archivo Black')
    text(c,"ATTAQUE : "+a,cx,y+68,min(18,int(18*26/max(26,len(a)+10))),hexc('ff6b7e'),fnt='Archivo Black')
s.write_to_png('planche_cast2.png')
