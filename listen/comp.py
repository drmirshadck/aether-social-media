import sys,subprocess,cv2,numpy as np,math,json
src,mix,atl,lip,out=sys.argv[1:6];C=json.loads(open(sys.argv[6]).read());only=[float(x) for x in sys.argv[7:]]
J,IT,ix,D=C['J'],C['IT'],C['ix'],C['D'];A=cv2.imread(atl,-1);P={k:A[y:y+h,:w] for k,(y,h,w) in J.items()};W,H,F=1080,1920,25
def back(x):
    x=max(0,min(1,x));c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
def put(f,s,cx,cy,sc):
    if sc<=.03:return
    s=cv2.resize(s,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    h,w=s.shape[:2];x=int(cx-w/2);y=int(cy-h/2);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    s=s[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=s[...,3:]/255;f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+s[...,:3]*a
def load(p):
    c=cv2.VideoCapture(p);r=[]
    while 1:
        o,x=c.read()
        if not o:return r
        r.append(x)
fr=load(src);lf=[] if lip=='none' else load(lip);print(len(fr),len(lf),len(ix))
for j,n in enumerate(ix):
    if j<len(lf):fr[n]=cv2.resize(lf[j],(720,1280))
WL=cv2.imread('wall.png')
def draw(n):
    t=n/F;wa,wb=C['wall']
    if wa<=t<wb:
        z=1+.012*(t-wa)/(wb-wa)+.05*max(0,1-(t-wa)/.25)**2;f=cv2.warpAffine(WL,np.float32([[z,0,540*(1-z)],[0,z,900*(1-z)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    else:f=cv2.resize(fr[n],(W,H),interpolation=cv2.INTER_LANCZOS4);f=np.clip(cv2.addWeighted(f,1.25,cv2.GaussianBlur(f,(0,0),2),-.25,0),0,255).astype(np.float32)
    for k,a,b,cx,cy in IT:
        if a<=t<b+.16:
            sc=back((t-a)/.3) if t<b else 1-(t-b)/.16
            q=P[k];m=min(1.04,1120/q.shape[1]) if k!='warn' else 1
            put(f,q,cx,cy+4*math.sin(2*t+cx),min(sc,1.1)*m)
    return f.clip(0,255).astype(np.uint8)
if only:
    for t in only:cv2.imwrite(f'{out}{t:05.2f}.png',cv2.resize(draw(int(t*F)),(270,480),interpolation=cv2.INTER_AREA))
    sys.exit()
cv2.setNumThreads(1)
from multiprocessing import get_context
def b(n):return draw(n).tobytes()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-','-i',mix,'-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(D),'-movflags','+faststart',out],stdin=subprocess.PIPE)
with get_context('fork').Pool(6) as pool:
    for x in pool.imap(b,range(len(fr)),chunksize=4):p.stdin.write(x)
p.stdin.close();p.wait()
