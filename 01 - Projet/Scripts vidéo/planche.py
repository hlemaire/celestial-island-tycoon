# planche contact : une image toutes les N images, en grille
import bpy,sys
a=sys.argv[sys.argv.index('--')+1:]; src,out,cols,n=a[0],a[1],int(a[2]),int(a[3]); t0=float(a[4]) if len(a)>4 else 0; t1=float(a[5]) if len(a)>5 else None
s=bpy.context.scene; se=s.sequence_editor_create()
m=se.strips.new_movie('m',src,1,1); e=m.elements[0]; fps=e.orig_fps; W,H=e.orig_width,e.orig_height; D=m.frame_duration
print('INFO',W,H,'fps',fps,'images',D,'duree %.2f'%(D/fps)); se.strips.remove(m)
if t1 is None: t1=D/fps
cw=1500//cols; ch=int(cw*H/W); rows=(n+cols-1)//cols; RW,RH=cw*cols,ch*rows
s.render.resolution_x=RW; s.render.resolution_y=RH; s.render.resolution_percentage=100; s.view_settings.view_transform='Standard'
for i in range(n):
    f=int((t0+(t1-t0)*(i+.5)/n)*fps); f=min(f,D-1)
    st=se.strips.new_movie('c%d'%i,src,i+1,10-f); st.frame_offset_start=0
    st.left_handle=10; st.right_handle=11
    st.transform.scale_x=st.transform.scale_y=cw/W
    st.transform.offset_x=(i%cols+.5)*cw-RW/2; st.transform.offset_y=RH/2-(i//cols+.5)*ch; st.blend_type='ALPHA_OVER'
s.frame_set(10); s.render.image_settings.media_type='IMAGE'; s.render.image_settings.file_format='JPEG'; s.render.filepath=out; bpy.ops.render.render(write_still=True)
