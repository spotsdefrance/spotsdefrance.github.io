import sys,json; from geo import *
def lin(a):return a
def prep(nom,la,lo,ext0=900,z0=None):
    """textures pyramide + reliefs"""
    d=f'd/{nom}';os.makedirs(d,exist_ok=True);N=3072
    L=[];ms=[.2*2**k for k in range(15)]
    for k,m in enumerate(ms):
        i=img(la,lo,m,N,N,'i'); bad=(i.sum(2)==0)|(i.min(2)>252)
        if m>200 and bad.mean()>.02:
            n=img(la,lo,m,N,N,'n').astype(np.float32);n=np.clip(n*1.5+18,0,255).astype(np.uint8);bm=cv2.GaussianBlur(cv2.dilate(bad.astype(np.uint8),np.ones((9,9)))*1.,(0,0),6)[...,None];i=(i*(1-bm)+n*bm).astype(np.uint8)
        bad=(i.sum(2)==0)|(i.min(2)>250)
        if len(sys.argv)>4 and bad.mean()>.001: # mer sans image : couleur de la mer voisine
            q=cv2.dilate(cv2.morphologyEx(bad.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9))),np.ones((15,15)));sm=cv2.resize(i,(512,512),interpolation=cv2.INTER_AREA).astype(np.float32);w=1-cv2.resize(q.astype(np.float32),(512,512),interpolation=cv2.INTER_AREA);w=(w>.99)*1.;o=np.zeros_like(sm);W=np.zeros((512,512),np.float32)
            for sg in(3,10,30,90,200):
                g=cv2.GaussianBlur(w.astype(np.float32),(0,0),sg);v=cv2.GaussianBlur(sm*w[...,None].astype(np.float32),(0,0),sg)/np.maximum(g,1e-6)[...,None];u=(g>.02)&(W==0);o[u]=v[u];W[u]=1
            o=cv2.GaussianBlur(o,(0,0),3);o=cv2.resize(o,(N,N));b_=cv2.GaussianBlur(q.astype(np.float32),(0,0),9)[...,None];b_=np.maximum(b_,q[...,None]);i=np.clip(i*(1-b_)+o*b_,0,255).astype(np.uint8)
        L.append(i);print(k,round(m,1),'vide',round(float(bad.mean()),3),i.reshape(-1,3).mean(0).round(),flush=True)
    # raccord de couleurs : chaque niveau suit doucement le niveau plus fin
    for k in range(1,len(L)):
        c=N//4;a=cv2.resize(L[k-1],(N//2,N//2),interpolation=cv2.INTER_AREA).astype(np.float32);b=L[k][c:c+N//2,c:c+N//2].astype(np.float32);ma,sa=a.reshape(-1,3).mean(0),a.reshape(-1,3).std(0);mb,sb=b.reshape(-1,3).mean(0),b.reshape(-1,3).std(0)
        w=.75 if k<10 else .3;g=np.clip(1+w*(sa/np.maximum(sb,4)-1),.8,1.2);o=np.clip(w*(ma-mb),-14,14);x=L[k].astype(np.float32);L[k]=np.clip((x-mb)*g+mb+o,0,255).astype(np.uint8);print('raccord',k,(ma-mb).round())
    np.stack([l[...,::-1] for l in L]).tofile(d+'/tex.bin')
    G=[]
    for m,n in((.5,int(ext0/.5)),(6.,1500),(60.,1300)):
        s=alt(la,lo,m,n,n) if m<50 else None;g=alt(la,lo,m,n,n,'MNT') if m<50 else None
        q=alt(la,lo,m,n,n,'ELEVATION.ELEVATIONGRIDCOVERAGE.HIGHRES')
        q=np.where((q<-90)|(q>5000),0,q) if q is not None else np.zeros((n,n),np.float32)
        ok=lambda x:x is not None
        g=np.where((g<-90)|(g>5000),q,g) if ok(g) else q; s=np.where((s<-90)|(s>5000),g,s) if ok(s) else g
        
        if m>1:s=cv2.GaussianBlur(s.astype(np.float32),(0,0),1.1);g=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.1)
        G.append((m,n,s.astype(np.float32),g.astype(np.float32)));print('relief',m,n,s.min(),s.max())
    with open(d+'/alt.bin','wb') as f:
        for m,n,s,g in G:np.float32([m,n]).tofile(f);s.tofile(f);g.tofile(f)
    json.dump(dict(la=la,lo=lo,z=float(np.median(G[0][3][G[0][1]//2-20:G[0][1]//2+20,G[0][1]//2-20:G[0][1]//2+20])),ms=ms,N=N),open(d+'/info.json','w'))
if __name__=='__main__':prep(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]))
