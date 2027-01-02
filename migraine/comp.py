import sys,subprocess,cv2,numpy as np,math
src,mix,atl,lip,out=sys.argv[1:6];only=[float(x) for x in sys.argv[6:]]
J={"drum": [0, 420, 1118], "mig": [420, 478, 846], "nerve": [898, 430, 875], "chem": [1328, 430, 950], "vess": [1758, 430, 899], "knock": [2188, 416, 993], "signs": [2604, 369, 809], "s1": [2973, 416, 983], "s2": [3389, 354, 853], "s3": [3743, 438, 826], "s4": [4181, 438, 945], "zig": [4619, 416, 976], "time": [5035, 466, 782], "trig": [5501, 448, 800], "light": [5949, 358, 902], "bad": [6307, 461, 1129], "hosp": [6768, 442, 980], "have": [7210, 420, 971], "doc": [7630, 406, 1153], "lang": [8036, 438, 969], "end": [8474, 434, 941], "foot": [8908, 268, 979], "warn": [9176, 211, 230]}
A=cv2.imread(atl,-1);P={k:A[y:y+h,:w] for k,(y,h,w) in J.items()}
W,H,F,D=1080,1920,25,43.2
Y=1475;R=(905,790);L=(170,790)
Z=1400
IT=[('drum',.1,2.2,540,Y),('mig',2.4,3.8,540,Y),('nerve',4.6,6.9,540,Y),('chem',7.15,8.85,540,Y),('vess',9.1,11.2,540,Y),('knock',11.5,13.4,540,Y),
('signs',13.58,14.45,540,Y),('s1',14.62,16.95,540,Y),('s2',17.1,18.0,540,Y),('s3',18.1,19.4,540,Y),('s4',19.5,20.8,540,Y),('zig',21.0,23.2,540,Y),('time',23.4,25.65,540,Y),
('trig',25.85,26.88,540,Y),('light',27.0,28.3,540,Y),('bad',28.5,32.1,540,Y),('warn',28.5,33.7,905,1010),('hosp',32.25,33.7,540,Y),
('have',33.92,35.55,540,Z),('doc',35.75,38.1,540,Z),('lang',38.2,39.55,540,Z),('end',39.75,99,540,Z),('foot',35.0,99,540,1610)]
def back(x):
    x=max(0,min(1,x));c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def put(f,s,cx,cy,sc):
    if sc<=.03:return
    s=cv2.resize(s,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=s.shape[:2];x=int(cx-w/2);y=int(cy-h/2);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    s=s[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=s[...,3:]/255
    f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+s[...,:3]*a
cap=cv2.VideoCapture(src);fr=[]
while 1:
    o,x=cap.read()
    if not o:break
    fr.append(x)
cap=cv2.VideoCapture(lip);lf=[]
while lip!='none':
    o,x=cap.read()
    if not o:break
    lf.append(x)
SG=[(0,3.93),(13.5,14.55),(28.42,43.2)];ix=[n for n in range(int(D*F)) if any(a<=n/F+1e-6<b for a,b in SG)]
print(len(fr),len(lf),len(ix),cap.get(5))
S0=[(0,3.93,1.35,1.45,1.24,1.32),(13.5,14.55,1.4,1.4,1.32,1.32),(28.42,33.84,1.35,1.35,1.3,1.3),(33.84,39.7,1.25,1.25,1.25,1.25),(39.7,43.2,1.2,1.2,1.2,1.2)]
def aff(z):
    w,h=720/z,1280/z;x=min(max(360-w/2,0),720-w);y=min(max(.36*1280-h/2,0),1280-h);return np.array([[z,0,-x*z],[0,z,-y*z],[0,0,1]])
if lf:
    for j,n in enumerate(ix):
        t=n/F+1e-6;s=[q for q in S0 if q[0]<=t<q[1]][0];u=(t-s[0])/(s[1]-s[0])
        T=aff(s[4]+(s[5]-s[4])*u)@np.linalg.inv(aff(s[2]+(s[3]-s[2])*u));g=cv2.resize(lf[min(j,len(lf)-1)],(720,1280))
        m=np.zeros((1280,720),np.float32);m[16:-16,16:-16]=1;m=cv2.GaussianBlur(m,(0,0),5)
        g=cv2.warpAffine(g,T[:2],(720,1280),flags=cv2.INTER_CUBIC);m=cv2.warpAffine(m,T[:2],(720,1280))[...,None]
        fr[n]=(fr[n]*(1-m)+g*m).clip(0,255).astype(np.uint8)
N=int(D*F)
if not only:p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-i',mix,'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart',out],stdin=subprocess.PIPE)
N=int(D*F)
for n in range(N):
    t=n/F
    if only and not any(abs(t-o)<.019 for o in only):continue
    f=fr[min(n,len(fr)-1)]
    f=cv2.resize(f,(W,H),interpolation=cv2.INTER_LANCZOS4);f=np.clip(cv2.addWeighted(f,1.25,cv2.GaussianBlur(f,(0,0),2),-.25,0),0,255).astype(np.float32)
    for k,a,b,cx,cy in IT:
        if a<=t<b+.16:
            sc=back((t-a)/.3) if t<b else 1-(t-b)/.16
            q=P[k];m=.97 if q.shape[1]>1000 else 1.04 if q.shape[1]>850 else 1
            put(f,q,cx,cy+4*math.sin(2*t+cx),min(sc,1.1)*m)
    f=f.clip(0,255).astype(np.uint8)
    if only:cv2.imwrite(f'{out}{t:05.2f}.png',cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA))
    else:p.stdin.write(f.tobytes())
if not only:p.stdin.close();p.wait()
