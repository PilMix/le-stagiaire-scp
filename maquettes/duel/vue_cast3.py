import sys; sys.path.insert(0,'/home/depinfo/le-stagiaire-scp/outils')
import cairo, cast3 as K
from scp_lib import text, hexc
N=K.NOUVEAUX; cols=5; cw,ch=380,560
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,cols*cw,((len(N)+cols-1)//cols)*ch); c=cairo.Context(s); c.set_source_rgb(.33,.35,.4); c.paint()
for i,n in enumerate(N):
    x=(i%cols)*cw+cw/2; y=(i//cols)*ch+ch-60
    getattr(K,n.lower().replace('-',''))(c,x,y,.45)
    text(c,n,x,y+40,26,hexc('ffffff'),fnt='Archivo Black')
s.write_to_png('vue_cast3.png')
