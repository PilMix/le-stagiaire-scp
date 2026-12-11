import sys; sys.path.insert(0,'/home/depinfo/le-stagiaire-scp/outils')
import cairo, stagiaire_v2 as S2
from scp_lib import hexc
P=list(S2.POSES); s=cairo.ImageSurface(cairo.FORMAT_ARGB32, 420*len(P), 900); c=cairo.Context(s)
c.set_source_rgba(.75,.78,.82,1); c.paint()
for i,p in enumerate(P): S2.dessiner(c, 210+420*i, 860, .95, pose=p, expr='peur')
s.write_to_png('poses.png')
