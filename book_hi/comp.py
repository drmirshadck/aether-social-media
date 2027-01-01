import sys,subprocess,cv2,numpy as np,math
src,mix,atl,out=sys.argv[1:5];only=[float(x) for x in sys.argv[5:]]
J={"one": [0, 448, 839], "hi": [448, 448, 982], "own": [896, 448, 795], "pick": [1344, 448, 689], "pay": [1792, 448, 782], "vid": [2240, 448, 819], "med": [2688, 448, 822], "end": [3136, 460, 708], "foot": [3596, 268, 979], "bubble": [3864, 266, 300], "mic": [4130, 300, 221], "card": [4430, 300, 246], "cal": [4730, 300, 284], "tick": [5030, 300, 300], "phone": [5330, 300, 205], "house": [5630, 262, 300]}
A=cv2.imread(atl,-1);P={k:A[y:y+h,:w] for k,(y,h,w) in J.items()}
W,H,F,D=1080,1920,25,26.2
Y=1475;R=(905,790);L=(170,790)
IT=[('one',.1,4.35,540,Y),('bubble',1.5,4.35,*R),('hi',4.6,6.8,540,Y),('bubble',4.75,6.8,*R),
('own',7.05,11.1,540,Y),('bubble',7.25,9.2,*R),('mic',9.45,11.1,*R),('pick',11.35,13.65,540,Y),('card',11.45,13.65,*L),('cal',12.65,13.65,*R),
('pay',13.9,16.05,540,Y),('tick',14.9,16.05,*R),('vid',16.3,19.4,540,Y),('phone',17.1,19.4,*R),('med',19.65,22.5,540,Y),('house',20.9,22.5,*R),
('end',23.7,99,540,1410),('foot',22.8,99,540,1610)]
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
print(len(fr),cap.get(5));N=int(D*F)
if not only:p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-i',mix,'-c:v','libx264','-crf','18','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart',out],stdin=subprocess.PIPE)
for n in range(N):
    t=n/F
    if only and not any(abs(t-o)<.019 for o in only):continue
    f=fr[min(max(n,3),len(fr)-1)]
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
