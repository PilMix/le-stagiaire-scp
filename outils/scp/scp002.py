"""SCP-002 « La Chambre Vivante » / « The Living Room » dessine d'apres la description ecrite de l'article :
excroissance charnue et tumorale d'environ 60 m3, avec, sur un cote, une ecoutille de fer a volant (« iron valve hatch »)
qui donne sur un petit appartement modeste. Ici : masse bosselee couleur chair sombre (papier decoupe, sans aucun sang),
quelques plis plus sombres, et l'ecoutille ronde a volant. Aucune image existante n'est reprise.
Source : https://scp-wiki.wikidot.com/scp-002 (CC BY-SA 3.0, auteur inconnu)."""
import math, cairo
from scp_lib import hexc, shadowed, fillc, clamp, eout

CHAIR, CHAIR2, CLAIR, PLI = hexc('8e4a57'), hexc('743947'), hexc('b56f76'), hexc('4d2230')
FER, FER2, RIVET = hexc('5d6573'), hexc('3c424d'), hexc('8a93a3')

# bosses (x, y, rayon) relatives : base au sol en (0, 0), s = 1 -> ~620 px de large, ~460 px de haut
BOSSES = [(-230, -120, 130), (-110, -230, 170), (60, -270, 190), (210, -170, 150), (270, -70, 100),
          (-280, -50, 90), (-20, -120, 200), (150, -60, 150), (-150, -60, 140), (0, -380, 110), (-200, -260, 90)]

def dessiner(c, cx, fy, s=1.0, t=0.0, ouverture=0.0, pulse=1.0, ecoutille=True, f=1.0):
    """Base au sol en (cx, fy). ouverture : 0 -> 1 l'ecoutille pivote et laisse voir la lumiere chaude de l'interieur.
    pulse : amplitude de la lente « respiration » des bosses. f : lumiere (1 = normale)."""
    def k(col_, m=1.0): return (col_[0]*f*m, col_[1]*f*m, col_[2]*f*m, 1)
    def masse(c, sh, a):
        c.save(); c.translate(cx, fy); c.scale(s, s); c.rectangle(-1000, -2000, 2000, 2000); c.clip()
        for i, (x, y, r) in enumerate(BOSSES):
            rr = r*(1 + 0.025*pulse*math.sin(t*1.3 + i*1.7))
            c.new_sub_path(); c.arc(x, y, rr, 0, 2*math.pi)
        c.new_sub_path(); c.rectangle(-330, -60, 660, 60)
        if sh: c.set_source_rgba(0, 0, 0, a*0.8)
        else: c.set_source_rgba(*k(CHAIR))
        c.fill(); c.restore()
    shadowed(c, masse, 10, 14, 0.5)
    c.save(); c.translate(cx, fy); c.scale(s, s)
    c.save(); c.rectangle(-1000, -2000, 2000, 2000); c.clip()
    for i, (x, y, r) in enumerate(BOSSES):                     # reliefs : bas plus sombre, haut plus clair
        rr = r*(1 + 0.025*pulse*math.sin(t*1.3 + i*1.7))
        c.save(); c.translate(x, y + rr*0.35); c.scale(1, 0.55); c.arc(0, 0, rr*0.8, 0, math.pi); c.restore()
        c.set_source_rgba(*k(CHAIR2)); c.fill()
        c.save(); c.translate(x - rr*0.25, y - rr*0.4); c.rotate(-0.5); c.scale(1, 0.45); c.arc(0, 0, rr*0.42, 0, 2*math.pi); c.restore()
        c.set_source_rgba(*k(CLAIR)[:3], 0.55); c.fill()
    c.set_source_rgba(*k(PLI)[:3], 0.8); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, y0, x1, y1, x2, y2) in ((-250, -180, -200, -110, -160, -40), (40, -360, 70, -280, 20, -200),
                                     (190, -250, 240, -190, 230, -110), (-60, -250, -20, -190, -70, -140)):
        c.move_to(x0, y0); c.curve_to(x1, y1, x1, y1, x2, y2); c.stroke()
    c.set_source_rgba(0, 0, 0, 0.35); c.rectangle(-400, -14, 800, 14); c.fill()
    c.restore()
    if ecoutille:
        hx, hy, R = 120, -150, 105
        o = eout(clamp(ouverture))
        c.set_source_rgba(*k(FER2)); c.arc(hx, hy, R + 22, 0, 2*math.pi); c.fill()      # cadre
        c.set_source_rgba(*k(RIVET))
        for i in range(12):
            a = i*math.pi/6; c.arc(hx + (R + 12)*math.cos(a), hy + (R + 12)*math.sin(a), 6, 0, 2*math.pi); c.fill()
        if o > 0:                                                                          # interieur : lumiere chaude
            g = cairo.RadialGradient(hx, hy, 5, hx, hy, R)
            g.add_color_stop_rgba(0, 1, 0.9, 0.6, 1); g.add_color_stop_rgba(1, 0.85, 0.55, 0.3, 1)
            c.arc(hx, hy, R, 0, 2*math.pi); c.set_source(g); c.fill()
        c.save(); c.translate(hx - R, hy); c.scale(1 - 0.92*o, 1); c.translate(R, 0)    # battant qui pivote a gauche
        def battant(c, sh, a):
            c.arc(0, 0, R, 0, 2*math.pi); fillc(c, sh, k(FER), a); c.fill()
        shadowed(c, battant, 5, 6, 0.4)
        c.set_source_rgba(*k(FER2)); c.set_line_width(9); c.arc(0, 0, R*0.55, 0, 2*math.pi); c.stroke()
        c.set_line_width(12); c.set_source_rgba(*k(RIVET))
        for j in range(4):
            a = j*math.pi/4 + o*4
            c.move_to(-R*0.55*math.cos(a), -R*0.55*math.sin(a)); c.line_to(R*0.55*math.cos(a), R*0.55*math.sin(a)); c.stroke()
        c.arc(0, 0, 14, 0, 2*math.pi); c.fill()
        c.restore()
    c.restore()
