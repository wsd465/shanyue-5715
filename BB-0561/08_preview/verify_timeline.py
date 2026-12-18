"""Run with Blender 4.5.3 --factory-startup -b -P verify_timeline.py -- BB-0561 report_directory."""
import bpy as b,sys,json
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:];root=Path(args[0]).resolve();dest=Path(args[1]).resolve()
assert not dest.is_relative_to(root);dest.mkdir(exist_ok=True,parents=True)
results=[]
for kind in ['Scenes','PNG']:
 if kind=='PNG' and 'linkonly' in args:continue
 p=root/'05_edit'/f'Shanyue_{kind}.blend'
 b.ops.wm.open_mainfile(filepath=str(p));s=b.context.scene;r=s.render
 assert (s.frame_start,s.frame_end,r.fps,r.resolution_x,r.resolution_y,r.resolution_percentage)==(1,1440,24,1920,1080,100)
 assert len(s.sequence_editor.strips)==8
 tracks=[];files=[]
 for st in s.sequence_editor.strips:
  if st.type=='SOUND':
   assert st.frame_final_start==1 and st.frame_final_duration==1440 and st.volume==1 and not st.mute
   paths=[st.sound.filepath]
  else:
   j=int(st.name[2:5])//10;assert st.frame_final_start==(j-1)*240+1 and st.frame_final_duration==240 and not st.mute
   if kind=='Scenes':
    assert st.type=='SCENE' and st.scene.camera and st.scene.rigidbody_world.point_cache.is_baked and st.scene.name.startswith(f'SH0{j}0')
    paths=[st.scene.library.filepath]
   else:
    assert st.type=='IMAGE' and [el.filename for el in st.elements]==[f'{i:04d}.png' for i in range(1,241)]
    paths=[st.directory+x.filename for x in st.elements]
  for path in paths:
   f=Path(b.path.abspath(path)).resolve()
   assert path.startswith('//') and f.is_relative_to(root) and f.is_file(),(path,f)
   files.append(f.relative_to(root).as_posix())
  tracks.append([st.name,st.type,st.channel,st.frame_final_start,st.frame_final_end-1])
 b.ops.file.report_missing_files()
 assert len(set(files))==(8 if kind=='Scenes' else 1442)
 results.append(dict(file=p.name,frames=1440,tracks=tracks,verified_paths=len(files),missing_files=0))
 if kind=='PNG' and 'sample' in args:
  r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
  for j in range(6):
   for f in [1,120,240]:
    frame=240*j+f;s.frame_set(frame);r.filepath=str(dest/f'{frame:04d}.png');b.ops.render.render(write_still=True)
(dest/'Timeline.json').write_text(json.dumps(results,indent=2),'utf8')
print('VERIFIED',len(results),flush=True)
