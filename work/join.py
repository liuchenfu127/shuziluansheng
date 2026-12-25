import bpy as b
from pathlib import Path
s=b.context.scene;r=s.render
s.frame_start=1;s.frame_end=150;r.fps=5;r.resolution_percentage=100;r.resolution_x=576;r.resolution_y=324
r.image_settings.media_type='VIDEO';r.image_settings.file_format='FFMPEG'
r.ffmpeg.format='MPEG4';r.ffmpeg.codec='H264'
r.filepath=str(Path('outputs/Cinematic-30s.mp4').resolve());r.use_file_extension=False
seq=s.sequence_editor or s.sequence_editor_create()
for i in range(150):
 p=Path('work/cine%03d.png'%(10+i*5)).resolve();assert p.exists(),p
 st=seq.strips.new_image('shot',str(p),1,i+1);st.frame_final_duration=1
b.ops.render.render(animation=True)
print(list(Path('outputs').glob('Tour*')))

