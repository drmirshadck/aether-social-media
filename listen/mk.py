import re,sys,json,subprocess,numpy as np
L=sys.argv[1]
C=dict(hi=dict(tempo=1.1,font='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',gap=1.36,
 a=dict(w=4.13,m=6.19,m2=7.06,h=7.95,n=11.01,ho=12.51,r=13.72,s=16.14,f=18.29,wo=19.85,l=21.65,t=23.57,nw=24.64,md=26.04,dd=26.04,w6=27.45,hi=29.98,e=33.76,fin=35.1),
 T=dict(hook=['किसी डॉक्टर ने','आपकी बात सच में','कब सुनी थी?'],h1=['1 घंटा','इंतज़ार'],m2=['सिर्फ़ 2 मिनट'],half=['आधे सवाल','मन में ही रह गए'],now=['अब ज़रा','यह सोचिए'],home=['आप घर पर हैं'],reg=['रजिस्टर्ड','होम्योपैथिक डॉक्टर'],sl=['आपकी नींद'],fd=['आपका खाना'],wo=['आपकी चिंताएँ'],lang=['आपकी अपनी','भाषा में'],nt=['कोई सफ़र नहीं'],nw=['कोई वेटिंग रूम नहीं'],med=['-'],dd=['आज फ़ैसला','मत कीजिए'],w60=['60 रजिस्टर्ड','होम्योपैथिक डॉक्टर'],end=['हीलिंग का','नया पता'],wa=['वॉट्सऐप पर Hi भेजिए','+91 79715 45555'])),
 ml=dict(tempo=1.1,font='/home/claude/fonts/NotoMalayalam-Bold.ttf',gap=1.3,
 a=dict(w=4.71,m=6.68,m2=7.5,h=8.93,n=11.70,ho=13.19,r=14.43,s=16.44,f=18.47,wo=19.71,l=21.11,t=22.99,nw=23.95,md=25.25,dd=28.02,w6=29.65,hi=31.90,e=35.82,fin=38.05),
 T=dict(hook=['ഒരു ഡോക്ടർ','അവസാനമായി നിങ്ങളെ','ശരിക്കും കേട്ടത്','എന്നാണ്?'],h1=['1 മണിക്കൂർ','കാത്തിരിപ്പ്'],m2=['2 മിനിറ്റ് മാത്രം'],half=['പകുതി സംശയങ്ങൾ','ബാക്കി'],now=['ഇനി ഇതൊന്ന്','ഓർത്തുനോക്കൂ'],home=['നിങ്ങൾ വീട്ടിലാണ്'],reg=['രജിസ്റ്റേർഡ്','ഹോമിയോപ്പതി ഡോക്ടർ'],sl=['ഉറക്കം'],fd=['ഭക്ഷണം'],wo=['ആകുലതകൾ'],lang=['നിങ്ങളുടെ','സ്വന്തം ഭാഷയിൽ'],nt=['യാത്ര വേണ്ട'],nw=['വെയിറ്റിംഗ് റൂം വേണ്ട'],med=['പതിവ് മരുന്നുകൾ','തുടരുക'],dd=['ഇന്ന് തന്നെ','തീരുമാനിക്കേണ്ട'],w60=['60 രജിസ്റ്റേർഡ്','ഹോമിയോപ്പതി ഡോക്ടർമാർ'],end=['സൗഖ്യത്തിന്','പുതിയൊരു മേൽവിലാസം'],wa=['വാട്സാപ്പിൽ ഹായ് അയക്കൂ','+91 79715 45555'])))[L]
t={k:round(v/C['tempo']+.1,3) for k,v in C['a'].items()};D=round((t['fin']+1.6)*25)/25
c={k:round(v-.07,3) for k,v in t.items()} # picture cuts
src=open('b.py').read()
S=f"""S=[(0,{c['w']},'li',0,{c['w']},1.28,1.5,.5,.34),({c['w']},{c['m']},'wt',.2,4.9,1,1.18,.5,.42),({c['m']},{c['h']},'ak',0,2.2,1,1.06,.45,.5),({c['h']},{c['n']},'ak',3.0,7.2,1,1,.5,.5),
({c['n']},{c['ho']},'c3',5.5,{5.5+c['ho']-c['n']},1.34,1.42,.5,.36),({c['ho']},{c['r']},'hm',.2,{.2+c['r']-c['ho']},1.0,1.06,.5,.5),({c['r']},{c['s']},'hm',2.3,{2.3+c['s']-c['r']},1.3,1.42,.52,.36),
({c['s']},{c['f']},'fo',.1,1.3,1.75,1.85,.27,.16),({c['f']},{c['wo']},'fo',1.6,2.9,1,1.05,.5,.5),({c['wo']},{c['l']},'fo',.1,1.2,1.9,2.0,.75,.47),({c['l']},{c['t']},'hm',5.2,{5.2+c['t']-c['l']},1.45,1.55,.48,.36),
({c['t']},{c['nw']},'hm',6.6,7.5,1.0,1.03,.5,.5),({c['nw']},{c['md']},'wt',5.0,7.0,1.05,1.05,.5,.45),({c['md']},{c['dd']},'c1',1.9,{1.9+c['dd']-c['md']},1.3,1.36,.5,.36),({c['dd']},{c['w6']},'ds',.3,{.3+c['w6']-c['dd']},1.28,1.34,.5,.36),
({c['w6']},{c['e']},'WALL',0,0,1,1,.5,.5),({c['e']},D+.1,'pt',{7.95-(D+.1-c['e'])},7.95,1.22,1.24,.5,.36)]
LIP="""
src=src[:src.index('S=[(0,')]+S+src[src.index("LIP=")+4:]
src=src.replace('D=33.4','D=%s'%D).replace("'wall.png'","'wall_%s.png'"%L).replace('t<8.2',"t<%s"%c['n']).replace("'base.mp4'","'%s_base.mp4'"%L).replace("'doc.mp4'","'%s_doc.mp4'"%L).replace("'atlas.png'","'%s_atlas.png'"%L).replace("'cfg.json'","'%s_cfg.json'"%L).replace('wall=[24.45,30.2]',f"wall=[{c['w6']},{c['e']}]")
src=src.replace("t>18:","t>%s:"%(c['nw']-.5))
n={'hook':(-1,t['w']-.25),'h1':(t['w']+.1,t['m']-.17),'m2':(t['m2'],t['h']-.17),'half':(t['h']+.1,t['n']-.17),'now':(t['n']+.1,t['ho']-.17),'home':(t['ho']+.1,t['r']-.17),'reg':(t['r']+.1,t['s']-.17),'sl':(t['s']+.05,t['f']-.17),'fd':(t['f']+.05,t['wo']-.17),'wo':(t['wo']+.05,t['l']-.17),'lang':(t['l']+.1,t['t']-.17),'nt':(t['t']+.05,t['nw']-.17),'nw':(t['nw']+.05,t['md']-.17),'med':(t['md']+.1,t['dd']-.17),'dd':(t['dd']+.1,t['w6']-.17),'w60':(t['w6']+.03,t['e']-.15),'end':(t['e']+.1,99)}
i=src.index('P={};IT=[]');j=src.index("P['foot']")
new=f"""import lib
from PIL import ImageFont
lib.FONTFILE={C['font']!r};lib.text_mask.__defaults__=({C['gap']},)
X={C['T']!r};NN={n!r}
def fit(l,s,mx):
    while max(ImageFont.truetype(lib.FONTFILE,s).getlength(q) for q in l)>mx:s-=2
    return s
P={{}};IT=[]
for k,l,s,cc,a,b,y in T:
    l=X[k];s=fit(l,58 if k=='w60' else 92,800);P[k]=lib.plate(l,s,cc,CREAM);NN[k][0]<NN[k][1] and IT.append([k,NN[k][0],NN[k][1],540,y])
P['wa']=lib.plate(X['wa'],fit(X['wa'],70,850),(255,255,255),(14,104,62),padx=50,pady=34);P['wa']=P['wa'][0] if isinstance(P['wa'],tuple) else P['wa'];IT.append(['wa',{t['hi']},{t['e']-.15},540,1668])
"""
src=src[:i]+new+src[j:]
src=src.replace("IT.append(['foot',30.6","IT.append(['foot',%s"%(t['e']+.4)).replace("IT.append(['x',19.15,20.0","IT.append(['x',%s,%s"%(t['nw']+.35,t['md']-.17))
open(f'{L}_b.py','w').write(src)
x=open('sfx.py').read().replace('D=33.4',f'D={D}').replace("'cfg.json'",f"'{L}_cfg.json'").replace("'sfx.wav'",f"'{L}_sfx.wav'")
x=x.replace('np.arange(2.9,4.6,.14)',f"np.arange({t['w']},{t['m']-.1},.14)").replace('add(4.58',f"add({t['m2']-.02}").replace('add(19.13',f"add({t['nw']+.33}").replace('add(8.0,',f"add({t['n']-.26},").replace('add(8.22',f"add({t['n']-.04}").replace('add(24.15',f"add({t['w6']-.35}").replace('add(24.46',f"add({t['w6']-.04}").replace('add(30.25',f"add({t['e']-.03}")
open(f'{L}_sfx.py','w').write(x)
json.dump(dict(t=t,D=D,tempo=C['tempo']),open(f'{L}_t.json','w'))
r=lambda q:subprocess.run(q,shell=True,check=True)
r(f'python3 {L}_b.py');r(f'python3 {L}_sfx.py')
r(f"ffmpeg -v error -y -i {L}_raw.mp3 -af 'atempo={C['tempo']},adelay=100:all=1,loudnorm=I=-15:TP=-1.5' -ar 48000 -ac 1 {L}_voice.wav")
import soundfile as sf
a,sr=sf.read(f'{L}_voice.wav');a=np.concatenate([a,np.zeros(5*sr)]);h=sr//25;ix=json.load(open(f'{L}_cfg.json'))['ix'];pad=16+(-len(ix))%16
sf.write(f'{L}_doc.wav',np.concatenate([a[k*h:(k+1)*h] for k in ix]+[np.zeros(pad*h)]),sr)
print(t,D)
