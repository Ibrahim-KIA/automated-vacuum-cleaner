"""Passive pickup-gap coupons, not a vacuum manifold. FreeCAD 1.0, mm."""
import json
from pathlib import Path
import FreeCAD as App
import Part
import MeshPart

out=Path(__file__).resolve().parents[1]/'results'
out.mkdir(exist_ok=True)
V=App.Vector
def box(x,y,z,l,w,h):return Part.makeBox(l,w,h,V(x,y,z))
doc=App.newDocument('AutomatedVacuumPickupFixture')
results=[]
for gap in (2.5,3.5,4.5):
    # Interior throat matches existing 20 x 174 CAD. Two edge skids hold the shoe over the test tile.
    hood=box(-15,-97,gap,30,194,12-gap).cut(box(-10,-87,gap-1,20,174,14-gap))
    skids=[box(-15,y,0,30,6,gap+0.2) for y in (-97,91)]
    part=hood.fuse(skids).removeSplitter()
    assert part.isValid() and len(part.Solids)==1
    assert part.BoundBox.ZMin==0 and abs(part.BoundBox.ZLength-12)<1e-8
    throat=box(-10,-87,-0.01,20,174,12.02)
    approach=box(-23,-87,0,46,174,gap)
    assert part.common(throat).Volume<1e-6
    assert part.common(approach).Volume<1e-6
    probe=box(-15,-87,gap-.2,5,174,.4)
    assert part.common(probe).Volume>150 # detects intentionally too-tall obstacle at the lip
    n=f'gap_{str(gap).replace(".","p")}mm'
    f=doc.addObject('Part::Feature',n)
    f.Label=f'Slot throat 174 x 20 mm | {gap} mm above tile'
    f.Shape=part
    part.exportStep(str(out/(n+'.step')))
    step=Part.read(str(out/(n+'.step')))
    assert step.isValid() and len(step.Solids)==1 and abs(step.Volume-part.Volume)<1e-7
    mesh=MeshPart.meshFromShape(Shape=part,LinearDeflection=.05,AngularDeflection=.15,Relative=False)
    assert mesh.isSolid()
    mesh.write(str(out/(n+'.stl')))
    results.append({'part':n,'bounding_mm':[30,194,12],'throat_mm':[20,174],
                    'nominal_gap_mm':gap,'skid_width_mm':6,'solid_volume_mm3':round(part.Volume,4),
                    'free_throat_check':True,'floor_gap_check':True,'blocked_probe_positive_control':True,
                    'step_roundtrip_valid':True,'watertight_stl_at_export':True})
doc.recompute()
doc.saveAs(str(out/'Automated_Vacuum_Pickup_Fixture.FCStd'))
(out/'cad_checks.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
