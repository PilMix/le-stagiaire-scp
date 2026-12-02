"""Miniature (couverture) d'un episode : l'image la plus tendue de l'episode + texte enorme lisible dans la grille du profil.
Usage dans un script d'episode :
    from miniature import miniature
    miniature(dessin, t_image, jour=4, scp="SCP-049", surnom="LE DOCTEUR PESTE", chemin="mini-fr.png")
Puis : bash compresser.sh video.mp4 sortie.mp4 mini-fr.png   (la miniature devient la 1re image de la video,
ce qui en fait la couverture par defaut ; a la publication, choisir la toute premiere image comme couverture)."""
import cairo, numpy as np
from scp_lib import W, H, text, rrect, hazard, image, LANGUE, BLANC, YEL, RED
from PIL import Image

def miniature(dessin, t_image, jour, scp, surnom, chemin, accroche=None, y_accroche=520):
    """dessin(c, t) = fonction de dessin de l'episode ; t_image = instant le plus tendu (sans sous-titre).
    accroche = 1 ligne courte optionnelle en haut (ex. « NE LE REGARDE PAS ») ; y_accroche si elle cache le SCP."""
    def d(c, t):
        dessin(c, t)
        g = cairo.LinearGradient(0, 0, 0, H)                      # assombrir haut et bas pour le texte
        g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(0.35, 0, 0, 0, 0.15)
        g.add_color_stop_rgba(0.6, 0, 0, 0, 0.15); g.add_color_stop_rgba(1, 0, 0, 0, 0.85)
        c.set_source(g); c.paint()
        hazard(c, 0, 0, W, 34); hazard(c, 0, H - 34, W, 34)
        c.save(); c.translate(540, 300); c.rotate(-0.04)
        c.set_source_rgba(*RED); rrect(c, -300, -95, 600, 150, 18); c.fill()
        text(c, ("JOUR " if LANGUE == "fr" else "DAY ") + str(jour), 0, 30, 120, BLANC, fnt='Anton')
        c.restore()
        if accroche:
            text(c, accroche.upper(), 540, y_accroche, 66 if len(accroche) <= 20 else 52, BLANC, fnt='Archivo Black', stroke=10)
        text(c, scp, 540, 1560, 230 if len(scp) <= 7 else 190, YEL, fnt='Anton', stroke=16)
        text(c, surnom.upper(), 540, 1720, 84 if len(surnom) <= 16 else 64, BLANC, fnt='Archivo Black', stroke=10)
    a = image(d, t_image)
    Image.fromarray(a[..., [2, 1, 0]]).save(chemin)
    return chemin
