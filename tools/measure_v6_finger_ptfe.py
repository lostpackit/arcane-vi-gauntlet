#!/usr/bin/env python3
"""Reproducible, dependency-free V6 CAD evidence extraction.

Reads 3MF XML meshes and reports model bboxes/hashes. It intentionally does
not infer a finger pose or invent band-post centres: the supplied meshes are
single posed solids without a bend/joint parameter or labelled post datums.
"""
from __future__ import annotations
import argparse, hashlib, json, math, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {'m': 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}

def sha256(p: Path):
    h=hashlib.sha256(); n=0
    with p.open('rb') as f:
        while b:=f.read(1024*1024): h.update(b); n+=len(b)
    return h.hexdigest(), n

def mesh_bboxes(path: Path):
    with zipfile.ZipFile(path) as z:
        model=ET.fromstring(z.read('3D/3dmodel.model'))
        rows=[]
        for o in model.findall('.//m:object', NS):
            verts=o.findall('.//m:mesh/m:vertices/m:vertex', NS)
            source='inline'
            if not verts:
                c=o.find('m:components/m:component', NS)
                if c is not None:
                    raw=c.attrib.get('{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path','').lstrip('/')
                    if raw in z.namelist():
                        sub=ET.fromstring(z.read(raw)); verts=sub.findall('.//m:mesh/m:vertices/m:vertex', NS); source=raw
            if not verts: continue
            pts=[tuple(float(v.attrib[a]) for a in 'xyz') for v in verts]
            lo=[min(p[i] for p in pts) for i in range(3)]
            hi=[max(p[i] for p in pts) for i in range(3)]
            rows.append({'object_id':o.attrib.get('id'), 'name':o.attrib.get('name'), 'source':source,
                         'vertices':len(pts), 'min_mm':lo, 'max_mm':hi,
                         'size_mm':[hi[i]-lo[i] for i in range(3)]})
        return rows

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--original', type=Path, required=True)
    ap.add_argument('--shell', type=Path, action='append', required=True)
    ap.add_argument('--out', type=Path, required=True); a=ap.parse_args()
    allowance_radial=0.15
    files=[a.original,*a.shell]
    result={'units':'mm','assumptions':{
      'ptfe_od':4.0,'ptfe_id':2.0,'radial_clearance_allowance':allowance_radial,
      'required_clear_opening':4.0+2*allowance_radial,
      'note':'4.0 mm OD x 2.0 mm ID Bowden PTFE; allowance is 0.15 mm radial / 0.30 mm diametral.'},
      'files':[],'model_measurements':{},
      'band_posts':{'straight_center_spacing_mm':'UNKNOWN','fully_bent_center_spacing_mm':'UNKNOWN',
        'reason':'The hydrated source 3MF has static meshes only; no bend/joint parameter and no labelled band-post centre datums. A numeric pose comparison would be fabricated without owner pose/landmark input.'},
      'string_paths':{'documented_current_bore_range_mm':[3.4,3.8],
        'path':'Four finger routes are documented in the central arm corridor near X=194, 202.5, 211, 219.5, 228 mm at Y=130 mm; Z spans approximately 70–470 mm. These are reference assembly coordinates, not print-bed coordinates.',
        'thumb':'No thumb bore is identified in the existing audit; V5.5 notes a candidate 3.8 x 5.4 mm slanted bore beside the shell-13 key pocket, requiring physical wire confirmation.'},
      'physical_gates':['Band post spacing in straight and fully-bent poses: UNKNOWN until pose/landmark measurement or a parameterized CAD source exists.', 'PTFE passage printability, glue retention, friction and full tendon travel: UNKNOWN; no physical validation performed.']}
    for p in files:
        h,n=sha256(p); result['files'].append({'path':str(p),'sha256':h,'bytes':n})
        result['model_measurements'][str(p)]={'objects':mesh_bboxes(p)}
    a.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
