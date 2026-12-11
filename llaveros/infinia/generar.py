"""Regenera los STL y el paquete Infinia a partir de las máscaras originales."""
from pathlib import Path
import base64,zlib
import numpy as np
from skimage.measure import find_contours
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union
from shapely import constrained_delaunay_triangles
from shapely.geometry.polygon import orient
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch
from zipfile import ZipFile, ZIP_DEFLATED
D=Path(__file__).resolve().parent
encoded='eNrt3NtWxCAMBdAk///RuvTFqZBLOZRAcx51hMhudQhVotdHfgMe7mNEwPjACkt3VPbviIAJwFdg6Q7jXnUFMHBpLdOVtq6U7gG6YulK6W6rK1L37vm6M2hwuvyd3YCGasbqRtyf1eWP7AM7VjJUN/qp8cFv2W4gzJiKMbq5fzFyP3uVW7oh3GzE6FKP12VfzqzzdF2OZIci8S7mazANixlvqjmazFdfuEDTpd09Buq6JvB3UWRw8R4knl9c87yu1UhsLZ4o6cMHJtCvHXPuu+s3n/ihulRdY+0AusYEmq44ZufRJIONFqXpmrfGqK45gaIrYvMyJplkYwUpum65u7r2F/d1RRy8DEwSWJSudqNCdLVrxdK17vOfjzM6CWBBuur94riDnLpENlpvCOvYgqdksWyoBlXXvbNUtjMKjXeC/hD6t8Tzsg4Wohs7z7up6+xMdGvUeyM8PQtcYbpq+wCh653A2JP3huBzM65LaXWldCfpEk7XPUHpwnVpsa7/B3HvN3fpJtSl27qXPVnpLtQljG5/x126W+savchVq1y647pKl0zmb3jXNjNO11X7n3N1EzQiD9f1nQev7jHnPUVIrevrp1EC2DnC79C1NsxZznbRxEfrutshqZ7LwAnTG3Stnkbip+ZK96Yu5tkbeiALn4lMrOs6YrqvS09mcn1n3buf3Yzw8tGazKvxqHdV8l+XkstGiek1utI7OQw+sU5ZAi91a91eLzLw9yaULshqN+9VtZ+zvb5+F1h4wSf0mTtP0SvrRTsEcDGedEZ0fXfVXi3aKmM1G3+A2f2K5lbE9/rwBK7zXWc1lX1S/4OuUqlUtsoXvHwtYA=='
mask=np.frombuffer(zlib.decompress(base64.b64decode(encoded)),dtype=np.uint8).reshape(51,478)
H,W=mask.shape; scale=69/W
def trace(mask):
    g=Polygon()
    for c in find_contours(np.pad(mask.astype(float),1),.5):
        xy=np.c_[(c[:,1]-1+.5)*scale+15,(H-(c[:,0]-1+.5))*scale+9-H*scale/2]
        p=Polygon(xy).simplify(.035,preserve_topology=True)
        if p.is_valid and p.area>.012: g=g.symmetric_difference(p)
    return g
red=trace(mask==1); white=trace(mask==2)
logo=unary_union([red,white])
base=box(3,3,85,15).buffer(3,quad_segs=12).difference(Point(7,9).buffer(2.6,quad_segs=24))
class Builder:
    def __init__(self): self.v=[]; self.f=[]; self.idx={}
    def face(self,coords):
        ids=[]
        for p in coords:
            p=tuple(round(float(a),9) for a in p)
            if p not in self.idx: self.idx[p]=len(self.v); self.v.append(p)
            ids.append(self.idx[p])
        if len(set(ids))==3: self.f.append(ids)
    def polys(self,g): return [g] if g.geom_type=='Polygon' else list(g.geoms)
    def cap(self,g,z,up):
        for p in self.polys(g):
            for t in constrained_delaunay_triangles(p).geoms:
                xy=list(orient(t,sign=1 if up else -1).exterior.coords)[:3]
                self.face([(x,y,z) for x,y in xy])
    def wall(self,g,z0,z1):
        for p in self.polys(g):
            p=orient(p,sign=1)
            for r in [p.exterior,*p.interiors]:
                coords=list(r.coords)
                for (x,y),(a,b) in zip(coords,coords[1:]):
                    self.face([(x,y,z0),(a,b,z0),(a,b,z1)])
                    self.face([(x,y,z0),(a,b,z1),(x,y,z1)])
    def mesh(self):
        m=trimesh.Trimesh(vertices=self.v,faces=self.f,process=False)
        assert m.is_watertight and m.is_winding_consistent and m.volume>0
        return m
    def extrude(self,g,z0,z1): self.cap(g,z0,False);self.wall(g,z0,z1);self.cap(g,z1,True);return self.mesh()
b=Builder();b.cap(base,0,False);b.wall(base,0,3.2);b.cap(base.difference(logo),3.2,True);b.wall(logo,3.2,4);b.cap(logo,4,True)
m=b.mesh();assert m.body_count==1 and np.allclose(m.extents,[88,18,4])
main=D/'Infinia_llavero_88mm.stl';m.export(main)
parts=[]
for g,z0,z1,name in [(base,0,3.2,'01_base_negra'),(red,3.2,4,'02_simbolo_rojo'),(white,3.2,4,'03_letras_blancas')]:
    p=D/f'Infinia_{name}.stl';Builder().extrude(g,z0,z1).export(p);parts.append(p)
def patch(g,color):
    for p in ([g] if g.geom_type=='Polygon' else g.geoms):
        p=orient(p,sign=1); verts=[]; codes=[]
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords);verts.extend(c);codes.extend([MPath.MOVETO]+[MPath.LINETO]*(len(c)-2)+[MPath.CLOSEPOLY])
        yield PathPatch(MPath(verts,codes),facecolor=color,edgecolor='none')
fig,ax=plt.subplots(figsize=(11,3.3),dpi=170);fig.patch.set_facecolor('#f4f4f2');ax.set_facecolor('#f4f4f2')
for g,color in [(base,'#22252a'),(red,'#ff4245'),(white,'#ffffff')]:
    for p in patch(g,color): ax.add_patch(p)
ax.set_aspect('equal');ax.set_xlim(-4,92);ax.set_ylim(-8,24);ax.axis('off')
ax.annotate('',xy=(0,-3),xytext=(88,-3),arrowprops=dict(arrowstyle='<->',color='#62666a',lw=1));ax.text(44,-5.7,'88 mm',ha='center',va='center',color='#45484c',fontsize=11)
ax.annotate('',xy=(90,0),xytext=(90,18),arrowprops=dict(arrowstyle='<->',color='#62666a',lw=1));ax.text(91,9,'18 mm',rotation=90,ha='left',va='center',color='#45484c',fontsize=9)
ax.text(0,21,'INFINIA  /  Vista superior del modelo',fontsize=11,weight='medium',color='#45484c');fig.subplots_adjust(left=.035,right=.955,bottom=.03,top=.97)
preview=D/'Infinia_vista_previa.png';fig.savefig(preview,bbox_inches='tight',pad_inches=.15);plt.close(fig)
svg=D/'Infinia_vector.svg'
shapes=''.join(g.svg(fill_color=c).replace('opacity="0.6"','opacity="1"') for g,c in [(base,'#22252a'),(red,'#ff4245'),(white,'#ffffff')])
svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="88mm" height="18mm" viewBox="0 0 88 18"><g transform="translate(0 18) scale(1 -1)">{shapes}</g></svg>')
with ZipFile(D/'Infinia_llavero_archivos.zip','w',ZIP_DEFLATED) as z:
    for p in [main,*parts,preview,svg,D/'README.md']: z.write(p,p.name)
print('STL validado',m.extents,m.volume,m.body_count)
