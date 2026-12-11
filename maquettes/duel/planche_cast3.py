import sys; sys.path.insert(0,'/home/depinfo/le-stagiaire-scp/outils')
import cairo, duel as D, cast2 as K, cast3 as K3
from scp_lib import hexc, text
from scp import scp002, scp035, scp001
D.FIGS['SCP-002']=(lambda c,x,y: scp002.dessiner(c,x,y,1.0),'?'); D.FIGS['SCP-001']=(lambda c,x,y: scp001.dessiner(c,x,y,1.0),'?'); D.FIGS['SCP-035']=(lambda c,x,y: scp035.dessiner(c,x,y,1.0),'?')
for n in K.NOUVEAUX+K3.NOUVEAUX:
    fn=getattr(K3 if n in K3.NOUVEAUX else K,n.lower().replace('-','')); D.FIGS[n]=((lambda fn: lambda c,x,y: fn(c,x,y,1.0))(fn),'?')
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
ORDRE=['SCP-173','SCP-2521','SCP-049','SCP-096','SCP-682','SCP-087','SCP-3008','SCP-106','SCP-5031','SCP-076','SCP-1471','SCP-939',
 'SCP-035','SCP-060','SCP-001','SCP-1000','SCP-1048','SCP-966','SCP-513','SCP-457','SCP-372','SCP-3000','SCP-2845','SCP-017',
 'SCP-1499','SCP-280','SCP-4666','SCP-1128','SCP-2399','SCP-008']
R.update({'SCP-966':("LES TUEURS DE SOMMEIL","Invisibles : traquent l'ennemi","T'empêchent de dormir"),
 'SCP-513':("LA CLOCHE","Hante ton agresseur","Il te suit partout"),
 'SCP-457':("L'HOMME QUI BRÛLE","Embrase l'ennemi","Grandit en brûlant tout"),
 'SCP-372':("LE PÉRIPHÉRIQUE","Surgit derrière l'ennemi","Au coin de ton œil"),
 'SCP-3000':("LA MURÈNE GÉANTE","Avale l'ennemi","Efface ta mémoire"),
 'SCP-2845':("LE CERF","Change l'ennemi en pierre","Transforme tout autour"),
 'SCP-017':("L'OMBRE","Engloutit l'ennemi","Ne lui fais pas d'ombre"),
 'SCP-1499':("LE MASQUE À GAZ","Emmène l'ennemi ailleurs","Les créatures te voient"),
 'SCP-280':("LES YEUX DANS LE NOIR","Attaque dans le noir","Éteins la lumière…"),
 'SCP-4666':("L'HOMME DE YULE","Emporte l'ennemi","Il vient à Noël"),
 'SCP-1128':("LE PRÉDATEUR","Tire l'ennemi sous l'eau","Ne pense pas à lui"),
 'SCP-2399':("LE DESTRUCTEUR","Rase l'ennemi","Vise la Terre"),
 'SCP-008':("L'INFECTÉ","Contamine l'ennemi","Une morsure suffit"),
 'SCP-5031':("LE MONSTRE INVISIBLE","Chasse ton agresseur","Chasse dès qu'on détourne"),
 'SCP-001':("LE GARDIEN DE LA PORTE","Épée de feu contre l'ennemi","Garde la porte : n'approche pas")})
NEUTRE={'fond0':hexc('120a1c'),'fond1':hexc('3a1f5e'),'acc':hexc('a98cff'),'clair':hexc('e2d4ff'),'sombre':hexc('1a1030')}
cols=6; cw,ch=250,350; px,py=315,560; W=cols*px+40
H=200+((len(ORDRE)+cols-1)//cols)*py
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); c.set_source_rgb(.04,.05,.08); c.paint()
text(c,"CASTING DUEL v3 — 30 SCP qui font peur · chacun PROTÈGE ou ATTAQUE",W/2,80,48,hexc('ffffff'),fnt='Anton')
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
s.write_to_png('planche_cast3.png')
