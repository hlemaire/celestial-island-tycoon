import bpy,sys,os
a=sys.argv[sys.argv.index('--')+1:]; nom,lang,out=a[0],a[1],a[2]; pct=int(a[3]) if len(a)>3 else 100
d=os.path.dirname(os.path.abspath(out)); src=a[4]
s=bpy.context.scene; se=s.sequence_editor_create(); S=se.strips
s.render.fps=30; s.render.resolution_x=1080; s.render.resolution_y=1920; s.render.resolution_percentage=pct
s.view_settings.view_transform='Standard'; s.view_settings.look='None'
police=bpy.data.fonts.load('C:/Windows/Fonts/seguibl.ttf')
F=30; ch=[1]
def nxt(): ch[0]+=1; return ch[0]
JAUNE=(1,.78,.12,1); BLANC=(1,1,1,1); NAVY=(.03,.03,.14,1)
def clip(f,deb,dur,pos,z=1,oy=0,ox=0,v=1,son=True,vol=1.0,punch=0):
    p=1+round(pos*F); n=round(dur*F); o=round(deb*F)
    m=S.new_movie(f,src+'/'+f+'.mp4',nxt(),p-o); m.frame_final_start=p; m.frame_final_end=p+round(n*v)
    t=m
    if v!=1:
        t=S.new_effect(name=f+'v',type='SPEED',channel=nxt(),frame_start=p,input1=m); t.speed_control='MULTIPLY'; t.speed_factor=v
    k=1080/1072*z; t.transform.scale_x=t.transform.scale_y=k; t.transform.offset_x=ox; t.transform.offset_y=oy
    if punch:
        for fr,kk in((p,k),(p+n,k*(1+punch))):
            t.transform.scale_x=t.transform.scale_y=kk; t.transform.keyframe_insert('scale_x',frame=fr); t.transform.keyframe_insert('scale_y',frame=fr)
    if son and v==1:
        q=S.new_sound(f+'s',src+'/'+f+'.mp4',nxt(),p-o); q.frame_final_start=p; q.frame_final_end=p+n
        for fr,vv in((p,0),(p+2,vol),(p+n-4,vol),(p+n-1,0)): q.volume=vv; q.keyframe_insert('volume',frame=fr)
textes=[]
def texte(t,pos,dur,y,taille,coul=BLANC,boite=None): textes.append((t,pos,dur,y,taille,coul,boite))
def poser():
    for t,pos,dur,y,taille,coul,boite in textes:
        p=1+round(pos*F); n=round(dur*F)
        x=S.new_effect(name='T',type='TEXT',channel=nxt(),frame_start=p,length=n); x.text=t; x.font=police; x.font_size=taille; x.color=coul
        x.alignment_x='CENTER'; x.anchor_x='CENTER'; x.anchor_y='CENTER'; x.location=(.5,y)
        x.use_outline=True; x.outline_color=NAVY; x.outline_width=.09; x.use_shadow=True; x.shadow_color=(0,0,0,.55); x.shadow_blur=.15; x.shadow_offset=.06
        if boite: x.use_box=True; x.box_color=boite; x.box_margin=.018; x.box_roundness=.45
        x.blend_type='ALPHA_OVER'; x.transform.origin=(.5,y)
        for fr,k in(((p,1.1),(p+7,1)) if pos==0 else ((p,.6),(p+4,1.1),(p+7,1))):
            x.transform.scale_x=x.transform.scale_y=k; x.transform.keyframe_insert('scale_x',frame=fr); x.transform.keyframe_insert('scale_y',frame=fr)
def couleur(c,pos,dur,al0,al1):
    p=1+round(pos*F); n=round(dur*F); x=S.new_effect(name='C',type='COLOR',channel=nxt(),frame_start=p,length=n); x.color=c; x.blend_type='ALPHA_OVER'
    x.blend_alpha=al0; x.keyframe_insert('blend_alpha',frame=p); x.blend_alpha=al1; x.keyframe_insert('blend_alpha',frame=p+max(1,n-1))
def fin(pos,dur,question):
    couleur((.05,.03,.2),pos,dur,.45,.45)
    p=1+round(pos*F); im=S.new_image('logo',src+'/logo.png',nxt(),p); im.frame_final_end=p+round(dur*F); im.blend_type='ALPHA_OVER'; im.transform.offset_y=70; kl=256/im.elements[0].orig_width
    for fr,k in((p,1.2),(p+5,2.35),(p+8,2.15)):
        im.transform.scale_x=im.transform.scale_y=k*kl; im.transform.keyframe_insert('scale_x',frame=fr); im.transform.keyframe_insert('scale_y',frame=fr)
    texte(question,pos,dur,.775,92,JAUNE); texte('Celestial Islands Tycoon',pos,dur,.355,62); texte({'en':'PLAY FREE ON ROBLOX','fr':'GRATUIT SUR ROBLOX'}[lang],pos,dur,.27,66,BLANC,(.07,.55,.13,1))
E=lang=='en'
if nom=='armes':
    clip('marteau',3.25,1.35,0); texte('4 WEAPONS\n4 ULTIMATES' if E else '4 ARMES\n4 ULTIMES',0,1.35,.80,124,JAUNE)
    t=1.35
    for f,deb,dur,ox,n,u in(('epee',1.55,2.6,0,('Celestial Sword',"HEAVEN'S\nJUDGMENT"),('Épée céleste','JUGEMENT\nCÉLESTE')),('dagues',.95,2.55,0,('Twin Daggers','SHADOW\nDANCE'),('Dagues jumelles','DANSE\nDES OMBRES')),('lance',1.65,2.45,0,('Star Spear','STAR\nCOMET'),('Lance stellaire','COMÈTE\nSTELLAIRE')),('marteau',1.6,2.7,0,('Thunder Hammer','THUNDER\nWRATH'),('Marteau du tonnerre','COLÈRE\nDU TONNERRE'))):
        clip(f,deb,dur,t); x=n if E else u
        tu={'epee':2.45,'dagues':1.85,'lance':2.35,'marteau':2.9}[f]-deb
        texte(x[0],t,tu,.80,88); texte(x[1],t+tu,dur-tu,.80,116,JAUNE); couleur((1,1,1),t,.17,.75,0); t+=dur
    clip('plans',4.3,2.5,t,vol=.5); fin(t,2.5,'WHICH ONE\nIS YOURS?' if E else 'LAQUELLE\nEST LA TIENNE ?'); t+=2.5
elif nom=='ile':
    clip('ile',.1,1.5,0,vol=.6); texte('YOU START\nWITH THIS' if E else 'TU COMMENCES\nAVEC ÇA',0,1.5,.83,112)
    clip('ile',1.6,4.6,1.5,v=1.9); texte('BUILD IT\nPIECE BY PIECE' if E else 'CONSTRUIS\nPIÈCE PAR PIÈCE',1.5,4.6,.83,104)
    t=6.1; clip('plans',.35,2.4,t); texte('MACHINES THAT\nEARN FOR YOU' if E else 'DES MACHINES\nQUI TE RAPPORTENT',t,2.4,.83,98 if E else 92)
    t+=2.4; clip('plans',4.5,2.5,t); texte('UNLOCK\nNEW LANDS' if E else 'DÉBLOQUE DE\nNOUVELLES TERRES',t,2.5,.83,112 if E else 94)
    t+=2.5; clip('ile',11.0,1.4,t,vol=.6,punch=.06); texte('YOU END\nWITH THIS' if E else 'TU FINIS\nAVEC ÇA',t,1.4,.83,120,JAUNE)
    t+=1.4; clip('ile',11.2,2.0,t,z=1.06,vol=.5); fin(t,2.0,'START YOUR\nISLAND' if E else 'CRÉE\nTON ÎLE'); t+=2.0
elif nom=='ciel':
    def flash(p): couleur((1,1,1),p,.15,.7,0)
    clip('meteores',28.1,1.8,0); texte('THE SKY\nIS FALLING' if E else 'LE CIEL\nTOMBE',0,1.8,.82,124,JAUNE); t=1.8
    for f,deb,dur,z,oy,txt,ta in(
        ('met2',6.9,2.6,1,0,'METEORS\nEVERYWHERE' if E else 'DES MÉTÉORES\nPARTOUT',112 if E else 104),
        ('dieu2',.3,3.2,1,0,'THEN SOMEONE\nSHOWS UP' if E else 'PUIS QUELQU\'UN\nARRIVE',.0),
        ('dieu',17.3,2.4,1,0,'BIGGER THAN\nTHE ARENA' if E else 'PLUS GRAND\nQUE L\'ARÈNE',.0),
        ('juge',12.3,2.4,1.12,0,None,0),
        ('corr',5.4,2.6,1,0,'THE WHOLE MAP\nCHANGES' if E else 'TOUTE LA MAP\nCHANGE',.0)):
        clip(f,deb,dur,t,z=z,oy=oy); flash(t)
        if txt: texte(txt,t,dur,.28 if f=='dieu2' else .84,ta or (100 if E else 98))
        t+=dur
    clip('met2',12.5,2.5,t,vol=.5); fin(t,2.5,'READY FOR\nTHE NEXT ONE?' if E else 'PRÊT POUR\nLE PROCHAIN ?'); t+=2.5
elif nom=='golem':
    def flash(p): couleur((1,1,1),p,.15,.7,0)
    clip('golemC',26.7,1.7,0); texte('CAN YOU\nBEAT THIS?' if E else 'TU PEUX LE\nBATTRE ?',0,1.7,.86,120 if E else 112,JAUNE); t=1.7
    for f,deb,dur,txt,y,ta in(
        ('golemC',7.2,2.9,'IT DROPS\nFROM THE SKY' if E else 'IL TOMBE\nDU CIEL',.28,104),
        ('golemC',13.7,2.6,'HIT HARD' if E else 'FRAPPE FORT',.86,118),
        ('golemC',20.6,3.0,'JUMP, DODGE,\nULTIMATE' if E else 'SAUTE, ESQUIVE,\nULTIME',.86,102 if E else 94),
        ('golemE',3.5,2.6,None,0,0),
        ('golemE',6.2,1.6,'YOU DID IT' if E else 'TU L\'AS EU',.84,118),
        ('golemE',14.9,3.9,'AND YOU WIN\nAN EGG' if E else 'ET TU GAGNES\nUN ŒUF',.88,108 if E else 98)):
        clip(f,deb,dur,t); flash(t)
        if txt: texte(txt,t,dur,y,ta)
        t+=dur
    clip('golemE',26.6,2.5,t,vol=.5); fin(t,2.5,'WHO ARE YOU\nBRINGING?' if E else 'TU VIENS\nAVEC QUI ?'); t+=2.5
elif nom=='loutre':
    clip('loutreA',4.4,2.0,0,vol=.8); texte("YOU CAN'T\nBUY ME" if E else "TU NE PEUX PAS\nM'ACHETER",0,2.0,.30,124 if E else 100,JAUNE); t=2.0
    clip('loutreA',6.4,1.9,t,z=1.3,oy=-270,vol=.8); texte("I'M NOT IN\nANY EGG" if E else 'JE NE SUIS DANS\nAUCUN ŒUF',t,1.9,.30,112 if E else 92); t+=1.9
    clip('loutreA',.2,2.2,t,vol=.8); texte('SO HOW DO\nYOU GET ME?' if E else 'ALORS, COMMENT\nM\'AVOIR ?',t,2.2,.30,104 if E else 94); t+=2.2
    clip('golemC',14.0,1.0,t); clip('loutreC',11.8,1.9,t+1.0,vol=.8); texte('DAY 1\nJUST PLAY' if E else 'JOUR 1\nJOUE',t,2.9,.84,116); t+=2.9
    clip('loutreC',1.2 if E else 6.6,2.4,t,z=2.05,vol=.9); couleur((1,1,1),t,.17,.8,0); texte("DAY 2\nI'M YOURS" if E else 'JOUR 2\nJE SUIS À TOI',t,2.4,.88,120 if E else 108,JAUNE); t+=2.4
    clip('loutreB',8.0,2.4,t,vol=.8); texte('I FOLLOW YOU\nEVERYWHERE' if E else 'JE TE SUIS\nPARTOUT',t,2.4,.85,102); t+=2.4
    clip('loutreB',13.3,2.5,t,vol=.5); fin(t,2.5,'SEE YOU\nTOMORROW?' if E else 'À DEMAIN ?'); t+=2.5
else:
    clip('parade',1.2,2.0,0,vol=.7); texte('36 NEW PETS' if E else '36 NOUVEAUX\nPETS',0,2.0,.82,128 if E else 116,JAUNE)
    t=2.0; clip('oeufs',1.0,3.5,t,z=1.7,oy=-535,vol=.85); texte("WHAT'S INSIDE?" if E else "QU'Y A-T-IL DEDANS ?",t,1.6,.83,104 if E else 86)
    t+=3.5; clip('parade',3.2,2.3,t,vol=.7); texte('EACH EGG HAS\nITS OWN PETS' if E else 'CHAQUE ŒUF A\nSES PROPRES PETS',t,2.3,.83,102 if E else 92)
    t+=2.3; clip('oeuf2',1.4,3.1,t,z=1.7,oy=-535,vol=.85)
    t+=3.1; clip('suivi',2.0,2.0,t,vol=.7); texte('THEY FOLLOW\nYOU EVERYWHERE' if E else 'ILS TE SUIVENT\nPARTOUT',t,2.0,.83,100)
    t+=2.0; clip('parade',5.9,2.6,t,vol=.5); fin(t,2.6,'WHICH ONE\nFIRST?' if E else 'LEQUEL\nEN PREMIER ?'); t+=2.6
poser()
s.frame_start=1; s.frame_end=round(t*F); r=s.render; r.image_settings.media_type='VIDEO'; r.ffmpeg.format='MPEG4'; r.ffmpeg.codec='H264'; r.ffmpeg.constant_rate_factor='HIGH' if pct==100 else 'LOW'; r.ffmpeg.ffmpeg_preset='GOOD' if pct==100 else 'REALTIME'
r.ffmpeg.audio_codec='AAC'; r.ffmpeg.audio_bitrate=192; r.filepath=out; r.use_file_extension=False
print('MONTAGE',nom,lang,'%.1f s'%t); bpy.ops.render.render(animation=True); print('FINI',nom,lang)
