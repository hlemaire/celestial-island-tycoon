# image2.py nom langue sortie.mp4 pourcentage dossier_prises dossier_sons
import bpy,sys,os,math,random,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plan import P,total
a=sys.argv[sys.argv.index('--')+1:]; nom,lang,out,pct,src,sons=a[0],a[1],a[2],int(a[3]),a[4],a[5]
EN=lang=='en'; F=30; pl=P[nom]; f0=lambda t:1+int(round(t*F)); q=pct/100; random.seed(3)
s=bpy.context.scene; S=s.sequence_editor_create().strips; r=s.render; r.fps=F; W,H=(1920,1080) if pl.get("large") else (1080,1920); r.resolution_x=W; r.resolution_y=H; r.resolution_percentage=pct; s.view_settings.view_transform='Standard'; s.view_settings.look='None'
police=bpy.data.fonts.load('C:/Windows/Fonts/seguibl.ttf'); JAUNE=(1,.76,.08,1); BLANC=(1,1,1,1); NAVY=(.03,.02,.14,1); ch=[1]
def nxt(): ch[0]+=1; return ch[0]
def png(n,w,h,fn):
    y,x=np.mgrid[0:h,0:w]; px=np.zeros((h,w,4),np.float32); px[...]=np.stack(np.broadcast_arrays(*fn((x+.5)/w*2-1,(y+.5)/h*2-1)),-1); im=bpy.data.images.new(n,w,h,alpha=True); im.pixels.foreach_set(px.ravel()); p=os.path.join(sons,'%s_%s_%s.png'%(n,nom,lang)); im.filepath_raw=p; im.file_format='PNG'; im.save(); return p
vign=png("vign",W//2,H//2,lambda x,y:(.03,.0,.10,np.clip((np.sqrt(x*x*.75+y*y*.8)-.72)/.6,0,1)**1.6*.62))
rayons=png('rayons',1200,1200,lambda x,y:(1,.80,.35,np.clip(np.cos(np.arctan2(y,x)*12)*4,0,1)*np.clip(1-np.hypot(x,y),0,1)**1.3*.5))
halo=png('halo',800,800,lambda x,y:(.62,.42,1,np.clip(1-np.hypot(x,y),0,1)**1.8*.9))
def cles(o,props,fr):
    for n,v in props.items():
        setattr(o,n,v); o.keyframe_insert(n,frame=fr)
def image(p,c,fr,n): im=S.new_image('i',p,c,fr); im.frame_final_end=fr+n; im.blend_type='ALPHA_OVER'; return im
cuts=[0]
for p in pl['plans']: cuts.append(cuts[-1]+p[2])
fin=pl['fin']; tous=[dict(f=p[0],deb=p[1][0 if EN else 1] if isinstance(p[1],tuple) else p[1],d=p[2],z=p[3],oy=p[4],tr=p[5],ch=p[6]) for p in pl['plans']]+[dict(f=fin[0],deb=fin[1],d=fin[2],z=1,oy=0,tr='flash',ch=[])]
M=4 # images de recouvrement d'un fouet
lisse=lambda u:u*u*u*(u*(6*u-15)+10)
for i,c in enumerate(tous):
    d=f0(cuts[i]); e=f0(cuts[i]+c['d']); sui=tous[i+1]['tr'] if i+1<len(tous) else ''
    av=M if c['tr']=='fouet' else 0; ap=M if sui=='fouet' else 0; o=int(round(c['deb']*F))
    m=S.new_movie(c['f'],src+'/'+c['f']+'.mp4',2+i%2,d-o); m.frame_final_start=d-av; m.frame_final_end=e+ap; m.color_saturation=1.1; m.blend_type='ALPHA_OVER'
    md=m.modifiers.new('contraste','BRIGHT_CONTRAST'); lu=pl.get("lum",{}).get(i); md.contrast=lu[1] if lu else 6 if nom!="loutre" else 4; md.bright=lu[0] if lu else -2 if nom!="loutre" else 0
    el=m.elements[0]; k0=max(W/el.orig_width,H/el.orig_height)*c["z"]; fixe="suite" in(c["tr"],sui); sens=1 if i%2 else -1
    for fr in range(d-av,e+ap):
        u=(fr-d)/max(1,e-d); k=k0*(1.012+(0 if fixe else .035*max(0,min(1,u)))); ox,oy=0,c['oy']
        if av and fr<=d+M: ox+=sens*W*(1-lisse((fr-d+M)/(2*M)))
        if ap and fr>=e-M: ox+=(1 if (i+1)%2 else -1)*-W*lisse((fr-e+M)/(2*M))
        if c['tr']=='zoom' and fr<d+8: k*=1+.42*(1-(fr-d)/8)**3
        if c['tr']=='flash' and fr<d+10: k*=1+.16*(1-(fr-d)/10)**2
        if sui=='zoom' and fr>=e-6: k*=1+.55*((fr-e+7)/7)**3
        for t in c['ch']+([0] if c['tr'] in('flash','zoom') and nom!='loutre' else []):
            v=fr-d-round(t*F)
            if 0<=v<12: g=(1-v/12)**2; k*=1+.045*g; ox+=22*g*math.sin(v*2.9); oy+=24*g*math.cos(v*2.3)
        cles(m.transform,dict(scale_x=k,scale_y=k,offset_x=ox,offset_y=oy),fr)
ch[0]=3
def flou(d,n,fn):
    ad=S.new_effect(name='adj',type='ADJUSTMENT',channel=nxt(),frame_start=d,length=n); b=S.new_effect(name='flou',type='GAUSSIAN_BLUR',channel=nxt(),frame_start=d,input1=ad)
    for v in range(n): x,y=fn(v); cles(b,dict(size_x=x*q,size_y=y*q),d+v)
def couleur(col,d,n,fn,mode='ALPHA_OVER'):
    x=S.new_effect(name='C',type='COLOR',channel=nxt(),frame_start=d,length=n); x.color=col; x.blend_type=mode
    for v in range(n): cles(x,dict(blend_alpha=fn(v)),d+v)
base=ch[0]
for i,c in enumerate(tous):
    d=f0(cuts[i]); ch[0]=base
    if c['tr']=='fouet': flou(d-M,2*M,lambda v:(170*math.sin(math.pi*(v+.5)/(2*M))**1.5,2))
    if c['tr']=='zoom': flou(d-5,11,lambda v:((30*(v/5)**2,)*2 if v<5 else (34*(1-(v-5)/6)**2,)*2))
    ch[0]=base+2
    if c['tr']=='zoom': couleur((1,.93,.80),d-2,7,lambda v:(.12,.3,.42,.28,.16,.07,.02)[v],'ADD')
    if c['tr']=='flash': couleur((1,.97,.92),d-2,12,lambda v:(.2,.55,.78,.66,.52,.4,.32,.22,.14,.08,.04,.01)[v])
    for t in c['ch']:
        if t>.2: couleur((1,.95,.88),d+round(t*F),5,lambda v:(.30,.2,.12,.06,.02)[v],'ADD')
ch[0]=base+4; T=f0(total(nom)); df=f0(cuts[-1]); nf=T-df
vi=image(vign,nxt(),1,T-1); vi.transform.scale_x=vi.transform.scale_y=2
flou(df,nf,lambda v:(min(1,v/6)*26,)*2); couleur((.05,.02,.22),df,nf,lambda v:min(1,v/5)*.58)
# --- textes : une ligne = un bandeau, arrivée décalée, sortie courte
def ligne(t,d,n,y,taille,coul,ret=0,accroche=False,boite=None,pulse=0,cx=.5):
    x=S.new_effect(name='T',type='TEXT',channel=nxt(),frame_start=d+ret,length=n-ret); x.text=t; x.font=police; x.font_size=taille; x.color=coul; x.alignment_x='CENTER'; x.anchor_x='CENTER'; x.anchor_y='CENTER'; x.location=(cx,y)
    x.use_outline=True; x.outline_color=NAVY; x.outline_width=.11; x.use_shadow=True; x.shadow_color=(.02,0,.1,.7); x.shadow_blur=.12; x.shadow_offset=.07
    if boite: x.use_box=True; x.box_color=boite; x.box_margin=.018; x.box_roundness=.45
    x.blend_type='ALPHA_OVER'; L=n-ret
    for v in range(L):
        if accroche: k=1+.12*max(0,1-v/7)**2
        else: k=(.35,.78,1.10,1.17,1.10,1.03,1)[min(v,6)]
        al=1 if accroche else (.4,.9,1)[min(v,2)]
        if v>9: k*=1+.018*(v-9)/max(1,L-9)
        if pulse and v>9: k*=1+.05*max(0,math.cos((v-10)/F*2*math.pi/pulse))**3
        if not pulse and not boite and coul!=None and L-v<=3 and d+n<T: k*=(.62,.84,.95)[L-v-1]; al*=(.25,.6,.9)[L-v-1]
        cles(x.transform,dict(scale_x=k,scale_y=k,offset_y=(1-k)*(y-.5)*H,offset_x=(1-k)*(cx-.5)*W),d+ret+v); cles(x,dict(blend_alpha=al),d+ret+v)
bt=ch[0]
for i,p in enumerate(pl['plans']):
    L=p[7] if EN else p[8]
    if not L: continue
    ch[0]=bt+2*(i%2); d=f0(cuts[i-1] if nom=='loutre' and i==4 else cuts[i]); n=f0(cuts[i+pl.get("txt",{}).get(i,1)])-d; ta=p[10] if EN else p[11]; h=ta*1.04/H
    for j,t in enumerate(L): ligne(t,d,n,p[9]+((len(L)-1)/2-j)*h,ta,JAUNE if j==len(L)-1 else BLANC,0 if i==0 else 3*j,i==0)
ch[0]=bt+4
ra=image(rayons,nxt(),df,nf); LX,LY=(-520,10) if pl.get('large') else (0,70); ra.transform.offset_y=LY; ra.transform.offset_x=LX; ha=image(halo,nxt(),df,nf); ha.transform.offset_y=LY; ha.transform.offset_x=LX; lo=image(src+'/logo.png',nxt(),df,nf); kl=(270 if pl.get('large') else 256)/lo.elements[0].orig_width
for v in range(nf):
    e=min(1,v/8); cles(ra.transform,dict(rotation=v*.012,scale_x=1.15*e,scale_y=1.15*e),df+v); cles(ra,dict(blend_alpha=e*.9),df+v)
    g=e*(1.25+.06*math.sin(v*.2)); cles(ha.transform,dict(scale_x=g,scale_y=g),df+v)
    k=(.6,1.3,1.95,2.45,2.55,2.4,2.22,2.12,2.15)[min(v,8)]*kl*(1+.012*math.sin(v*.16)); cles(lo.transform,dict(scale_x=k,scale_y=k,offset_x=LX,offset_y=LY+9*math.sin(v*.13),rotation=.10*max(0,1-v/9)),df+v)
Q=fin[3] if EN else fin[4]
if pl.get('large'):
    for j,t in enumerate(Q): ligne(t,df,nf,.745+((len(Q)-1)/2-j)*.115,112,JAUNE if j==len(Q)-1 else BLANC,2+3*j,cx=.655)
    ligne('Celestial Islands Tycoon',df,nf,.47,70,BLANC,6,cx=.655); ligne('PLAY FREE ON ROBLOX' if EN else 'GRATUIT SUR ROBLOX',df,nf,.315,74,BLANC,9,False,(.07,.55,.13,1),2*60/pl['bpm'],cx=.655)
else:
    for j,t in enumerate(Q): ligne(t,df,nf,.785+((len(Q)-1)/2-j)*.052,96,JAUNE if j==len(Q)-1 else BLANC,2+3*j)
    ligne('Celestial Islands Tycoon',df,nf,.355,62,BLANC,6); ligne('PLAY FREE ON ROBLOX' if EN else 'GRATUIT SUR ROBLOX',df,nf,.27,66,BLANC,9,False,(.07,.55,.13,1),2*60/pl['bpm'])
S.new_sound('son',sons+'/'+nom+'.wav',nxt(),1)
s.frame_start=1; s.frame_end=T-1
if len(a)>7: n0,nb=int(a[6]),int(a[7]); s.frame_start=1+(T-1)*n0//nb; s.frame_end=(T-1)*(n0+1)//nb   # morceau n0 sur nb, pour rendre en parallèle
r.image_settings.media_type='VIDEO'; r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='HIGH' if pct==100 else 'MEDIUM'; r.ffmpeg.ffmpeg_preset='GOOD' if pct==100 else 'REALTIME'; r.ffmpeg.audio_codec='AAC'; r.ffmpeg.audio_bitrate=256; r.ffmpeg.audio_mixrate=48000; r.filepath=out; r.use_file_extension=False
print('MONTAGE',nom,lang,'canaux',ch[0]); bpy.ops.render.render(animation=True); print('FINI',nom,lang)
