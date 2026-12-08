"""Genera una cama 3MF de 8 goblins, escala original, sin alterar triángulos.
Uso: python preparar.py /ruta/con/STL [salida.3mf]
Dependencias: python -m pip install trimesh numpy lxml
"""
import sys, pathlib, io, zipfile, re
import numpy as np
import trimesh
from trimesh.exchange.threemf import export_3MF
src=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('.')
out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path('Goblins_A10Pro_02.3mf')
files=sorted(src.glob('GoblinSword*.stl'))
assert len(files)==8, f'Se esperaban 8 STL, hay {len(files)}'
scene=trimesh.Scene(); bounds=[]
for i,p in enumerate(files):
    m=trimesh.load(p, force='mesh', process=False)
    center=m.bounds.mean(axis=0)
    x=35+50*(i%4); y=80+60*(i//4)
    m.apply_translation([x-center[0], y-center[1], -m.bounds[0,2]])
    scene.add_geometry(m, node_name=p.stem, geom_name=p.stem)
    bounds.append(m.bounds.copy())
    print(p.stem, np.round(m.bounds,3))
for i,a in enumerate(bounds):
    assert np.all(a[0,:2]>=8) and np.all(a[1,:2]<=212) and abs(a[0,2])<1e-5
    for b in bounds[i+1:]:
        assert np.any(np.maximum(b[0,:2]-a[1,:2], a[0,:2]-b[1,:2])>=8)
# Merge coincident STL vertices only, to reduce 3MF size without changing triangles.
for m in scene.geometry.values(): m.merge_vertices(digits_vertex=7)
raw=export_3MF(scene)
config=pathlib.Path(__file__).with_name('perfil_A10Pro_02_PLA.ini').read_bytes()
with zipfile.ZipFile(io.BytesIO(raw)) as zin, zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as zout:
    for member in zin.infolist(): zout.writestr(member.filename,zin.read(member.filename))
    zout.writestr('Metadata/Slic3r_PE.config',config)
print('Cama 3MF:',out)
