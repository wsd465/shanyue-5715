"""Blender 4.5.3 · run with -- BB-0561 output_directory [render]"""
from pathlib import Path
import bpy as b,sys,math,json,csv
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:];root=Path(args[0]).resolve();out=Path(args[1]).resolve();out.mkdir(exist_ok=True,parents=True)
assert not out.is_relative_to(root)
render='render' in args
if render:
 prefs=b.context.preferences.addons['cycles'].preferences
 try:
  prefs.compute_device_type='OPTIX';devices=prefs.get_devices_for_type('OPTIX')
  for d in devices:d.use=d.type=='OPTIX'
  gpu=any(d.use for d in devices)
 except Exception:gpu=False
def exp(f,tag):
 s.frame_set(f);s.render.filepath=str(out/(tag+'.png'));b.ops.render.render(write_still=True);print('RENDERED',tag,flush=True)
def xyz(o):return tuple(round(x,7) for x in o.matrix_world.translation)
data=[];rows=[]
for j in range(1,7):
 name=f'SH0{j}0';b.ops.wm.open_mainfile(filepath=str(root/'01_project'/(name+'.blend')))
 s=b.context.scene;r=s.render;cam=s.camera;C=s.rigidbody_world.point_cache;ob=s.objects
 arm=ob['SHANYUE | Controls'];pad=ob['Turntable · slate'];key=ob['Page rocker.001'];paper=ob['Paperwhite'];strip=ob['Sweep · overhead']
 assert (s.frame_start,s.frame_end,r.fps,r.fps_base,r.resolution_x,r.resolution_y,r.resolution_percentage)==(1,240,24,1,1920,1080,100)
 assert r.engine=='CYCLES' and s.cycles.samples==20 and s.cycles.use_denoising
 assert (r.image_settings.file_format,r.image_settings.color_mode,r.image_settings.color_depth)==('PNG','RGB','16')
 assert Path(b.path.abspath(r.filepath)).resolve()==root/'04_render'/name
 assert C.is_baked and (C.frame_start,C.frame_end)==(-35,240) and not C.use_disk_cache
 assert cam.animation_data.action and len(arm.pose.bones)==3 and key.parent_bone=='Next' and paper.parent_bone=='Body'
 assert not b.data.libraries and len([x for x in b.data.images if x.packed_file])==1
 assert not list(b.utils.blend_paths(absolute=True,packed=False))
 assert not [x for x in b.data.fonts if x.filepath!='<builtin>']
 assert pad.rigid_body.type=='ACTIVE' and ob['Base'].rigid_body.type=='PASSIVE'
 assert not any(m.validate(verbose=False) for m in b.data.meshes)
 b.ops.file.report_missing_files()
 edge=1;heights=[];travel=[];coords=[];angles=[];minimum=100;gap=100;pagepos=[];drift=[];holder=ob['Button recess.001']
 for f in range(1,241):
  s.frame_set(f);heights.append(pad.matrix_world.translation.z);coords.append(tuple(x for v in cam.matrix_world for x in v))
  travel.append(arm.pose.bones['Next'].location.z);pagepos.append((ob["Front graphite bezel"].matrix_world.inverted() @ paper.matrix_world).translation.copy())
  if j==1:
   angles.append(cam.parent.rotation_euler.z)
   for a in [ob['Brushed rail'],ob['Rear shell'],ob['Front graphite bezel'],ob['Standby'],ob['USB-C reveal'],key]:
    for c in a.bound_box:
     v=world_to_camera_view(s,cam,a.matrix_world@Vector(c));edge=min(edge,v.x,v.y,1-v.x,1-v.y)
  if j==4:gap=min(gap,min((key.matrix_world@Vector(v)).z for v in key.bound_box)-max((holder.matrix_world@Vector(v)).z for v in holder.bound_box))
  if j in (5,6):
   for a in [ob['Rear shell'],ob['Front graphite bezel'],ob['Brushed rail'],key,ob['Standby']]:
    minimum=min(minimum,min((a.matrix_world@Vector(v)).z for v in a.bound_box)-heights[-1]-.119)
  if f in [1,60,105,117,120,126,143,180,192,193,240]:
   rows.append([name,f,round((j-1)*10+(f-1)/24,4),round(strip.location.x,5),round(travel[-1],6),round(arm.pose.bones['Body'].location.z,5),round(math.degrees(arm.pose.bones['Body'].rotation_euler.y),4),round(heights[-1],7)])
 print('DELTA',min(heights),max(heights),len(set(coords)),heights[:3],flush=True);assert max(heights)-min(heights)<.001 and len(set(coords))>=180
 if j==1:
  assert edge>.035 and all(a<z for a,z in zip(angles,angles[1:])) and abs(angles[-1]-angles[0]-math.tau)<.0001
  assert max(abs(a-z) for a,z in zip(coords[0],coords[-1]))<.0001
 if j==3:assert max((Vector(a)-Vector(pagepos[0])).length for a in pagepos)<.0001
 if j==4:assert min(travel)<-.0089 and abs(travel[-1])<.00001 and gap>0
 if j in (5,6):assert minimum>=0,minimum
 if j==6:assert max(max(abs(a-z) for a,z in zip(coords[-1],v)) for v in coords[-48:])<.001
 info=dict(shot=name,objects=len(ob),materials=len(b.data.materials),bones=[x.name for x in arm.pose.bones],camera=cam.name,lights=sum(x.type=='LIGHT' for x in ob),frames=240,packed_images=1,missing_paths=0,cache=[C.frame_start,C.frame_end],baked=C.is_baked,table_z=[min(heights),max(heights)],margin=edge if j==1 else None,orbit_degrees=round(math.degrees(angles[-1]-angles[0]),4) if angles else None,travel=min(travel),cap_gap=gap if j==4 else None,clearance=minimum if j in (5,6) else None)
 data.append(info);print('CHECK',info,flush=True)
 if render:
  s.cycles.device='GPU' if gpu else 'CPU';s.cycles.denoiser='OPTIX' if gpu else 'OPENIMAGEDENOISE';s.render.use_persistent_data=True
  for f in [1,120,240]:
   if not (out/f'{name}_{f:04d}.png').exists():exp(f,f'{name}_{f:04d}')
  if j==3:
   s.frame_set(120);bs=paper.data.materials[0].node_tree.nodes.get('Principled BSDF');rough=bs.inputs['Roughness'];before=rough.default_value;original=xyz(paper);x0=strip.location.x;h=pad.matrix_world.translation.z
   rough.default_value=.19;exp(120,'Roughness')
   for fc in strip.animation_data.action.fcurves:
    if fc.array_index==0:
     for k in fc.keyframe_points:k.co.y+=1.35
     fc.update()
   s.frame_set(119);exp(120,'Sweep');assert abs(strip.location.x-x0-1.35)<.0001 and xyz(paper)==original
   with b.context.temp_override(point_cache=C):b.ops.ptcache.free_bake()
   assert not C.is_baked
   s.frame_set(-35)
   with b.context.temp_override(point_cache=C):b.ops.ptcache.bake(bake=True)
   s.frame_set(240);end=pad.matrix_world.translation.z;s.frame_set(120);h1=pad.matrix_world.translation.z;assert C.is_baked and abs(h-h1)<.001 and abs(end-heights[-1])<.00001
   (out/'ControlTest.json').write_text(json.dumps(dict(frame=120,roughness=[before,rough.default_value],strip_x=[x0,strip.location.x],screen_origin=[original,xyz(paper)],plinth_z=[h,h1],settled_z_240=[heights[-1],end],rebaked=C.is_baked,original_overwritten=False),indent=2))
  s.render.use_persistent_data=False
(out/'Checks.json').write_text(json.dumps(data,indent=2))
with (out/'Motion.csv').open('w',newline='') as fp:
 writer=csv.writer(fp);writer.writerow(['shot','frame','seconds','strip_X','key_Z','body_lift','body_angle_deg','stage_Z']);writer.writerows(rows)
print('PASS 6',flush=True)

