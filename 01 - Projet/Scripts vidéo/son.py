import aud,glob,os,sys
d=sys.argv[sys.argv.index('--')+1]
for f in sorted(glob.glob(d+'/*_??.mp4')):
    x=aud.Sound(f).data(); print('SON',os.path.basename(f),'pic %.2f rms %.3f duree %.1f'%(abs(x).max(),(x**2).mean()**.5,len(x)/48000))
