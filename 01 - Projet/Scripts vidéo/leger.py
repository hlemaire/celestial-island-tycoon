# leger.py : réencode une vidéo en H.265 sous 10 Mo (limite d'envoi par le navigateur)
import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; src,out,mo=a[0],a[1],float(a[2])
s=bpy.context.scene; S=s.sequence_editor_create().strips; r=s.render; r.fps=30; r.resolution_x=1080; r.resolution_y=1920; r.resolution_percentage=100; s.view_settings.view_transform='Standard'
m=S.new_movie('v',src,2,1); S.new_sound('s',src,1,1); n=int(m.frame_final_duration); s.frame_start=1; s.frame_end=n
kb=int(mo*8*1e6/1000/(n/30))-200
r.image_settings.media_type='VIDEO'; f=r.ffmpeg; f.format='MPEG4'; f.codec='H265'; f.constant_rate_factor='NONE'; f.video_bitrate=kb; f.maxrate=int(kb*1.8); f.minrate=0; f.buffersize=kb*2; f.ffmpeg_preset='GOOD'; f.gopsize=60; f.audio_codec='AAC'; f.audio_bitrate=192; f.audio_mixrate=48000; r.filepath=out; r.use_file_extension=False
bpy.ops.render.render(animation=True); print('LEGER',n,kb)
