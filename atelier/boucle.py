# MP4 de 3 h dont les tables pointent plusieurs fois vers la meme boucle : meme duree lue, fichier leger
import sys,struct,subprocess,json,os
vid,aud,out,dur=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4])  # vid: mp4 h264 bf=0 ; aud: m4a (boucle x3)
AF=int(sys.argv[5]) # trames AAC par boucle
def box(d,o,e):
    while o<e:
        n,t=struct.unpack('>I4s',d[o:o+8]);h=8
        if n==1:n=struct.unpack('>Q',d[o+8:o+16])[0];h=16
        yield t.decode('latin1'),o+h,o+n;o+=n
def get(d,o,e,path):
    for p in path.split('/'):
        for t,a,b in box(d,o,e):
            if t==p:o,e=a,b;break
        else:raise KeyError(p)
    return o,e
def piste(fn,typ):
    d=open(fn,'rb').read();mo=get(d,0,len(d),'moov')
    for t,a,b in box(d,*mo):
        if t=='trak':
            h=get(d,a,b,'mdia/hdlr')
            if d[h[0]+8:h[0]+12]==typ:break
    ts=struct.unpack('>I',d[(x:=get(d,a,b,'mdia/mdhd')[0])+12:x+16])[0]
    st=get(d,a,b,'mdia/minf/stbl');T={t:d[o:e] for t,o,e in box(d,*st)}
    n=struct.unpack('>I',T['stsz'][8:12])[0];u=struct.unpack('>I',T['stsz'][4:8])[0];sz=[u]*n if u else list(struct.unpack(f'>{n}I',T['stsz'][12:12+4*n]))
    if 'co64' in T:k=struct.unpack('>I',T['co64'][4:8])[0];co=struct.unpack(f'>{k}Q',T['co64'][8:8+8*k])
    else:k=struct.unpack('>I',T['stco'][4:8])[0];co=struct.unpack(f'>{k}I',T['stco'][8:8+4*k])
    m=struct.unpack('>I',T['stsc'][4:8])[0];sc=[struct.unpack('>3I',T['stsc'][8+12*i:20+12*i]) for i in range(m)]
    S=[];i=0
    for c in range(k):
        r=[x for x in sc if x[0]<=c+1][-1][1];o=co[c]
        for _ in range(r):S.append(d[o:o+sz[i]]);o+=sz[i];i+=1
    key=None
    if 'stss' in T:
        q=struct.unpack('>I',T['stss'][4:8])[0];key=[x-1 for x in struct.unpack(f'>{q}I',T['stss'][8:8+4*q])]
    w=struct.unpack('>I',T['stts'][8+4:16])[0];assert 'ctts' not in T
    return S,key,ts,T['stsd'],w
B=lambda t,*p:struct.pack('>I4s',8+sum(map(len,p)),t)+b''.join(p)
V,VK,vts,vsd,vd=piste(vid,b'vide');A,_,ats,asd,ad=piste(aud,b'soun');A=A[AF+50:2*AF+50];assert len(A)==AF
nv=round(dur*vts/vd);na=int(dur*ats/ad)
CV,CA=30,47
def blocs(S,c):return [(i,min(c,len(S)-i)) for i in range(0,len(S),c)]
ft=B(b'ftyp',b'isom\0\0\2\0isomiso2avc1mp41')
data=b''.join(V)+b''.join(A)
def tab(S,n,c,base,sd,d,key):
    off=[];o=base
    for s in S:off.append(o);o+=len(s)
    L=len(S);siz=[len(s) for s in S];co=[];sc=[];i=0;bl=blocs(S,c)
    while i<n:
        for a,m in bl:
            if i>=n:break
            m=min(m,n-i);co.append(off[a]);
            if not sc or sc[-1][1]!=m:sc.append((len(co),m,1))
            i+=m
    z=(siz*(n//L+1))[:n]
    r=[B(b'stsd',sd),B(b'stts',struct.pack('>4I',0,1,n,d))]
    if key:
        kk=[q*L+x+1 for q in range(n//L+1) for x in key if q*L+x<n];r.append(B(b'stss',struct.pack(f'>II{len(kk)}I',0,len(kk),*kk)))
    r+=[B(b'stsc',struct.pack('>II',0,len(sc)),b''.join(struct.pack('>3I',*x) for x in sc)),B(b'stsz',struct.pack(f'>3I{n}I',0,0,n,*z)),B(b'stco',struct.pack(f'>II{len(co)}I',0,len(co),*co))]
    return B(b'stbl',*r)
MAT=struct.pack('>9I',65536,0,0,0,65536,0,0,0,0x40000000)
def trak(i,ts,n,d,hd,mh,stbl,w,h,vol):
    D=round(n*d/ts*1000)
    return B(b'trak',B(b'tkhd',struct.pack('>IIIIII',7,0,0,i,0,D),b'\0'*8,struct.pack('>HHHH',0,0 if w else 1,vol,0),MAT,struct.pack('>II',w<<16,h<<16)),
      B(b'mdia',B(b'mdhd',struct.pack('>IIIIIHH',0,0,0,ts,n*d,0x55c4,0)),B(b'hdlr',struct.pack('>II',0,0),hd,b'\0'*12,b'slow corner\0'),
      B(b'minf',mh,B(b'dinf',B(b'dref',struct.pack('>II',0,1),B(b'url ',struct.pack('>I',1)))),stbl)))
def moov(base):
    lv=sum(map(len,V))
    return B(b'moov',B(b'mvhd',struct.pack('>IIIII',0,0,0,1000,round(dur*1000)),struct.pack('>IH',65536,256),b'\0'*10,MAT,b'\0'*24,struct.pack('>I',3)),
     trak(1,vts,nv,vd,b'vide',B(b'vmhd',struct.pack('>IQ',1,0)),tab(V,nv,CV,base,vsd,vd,VK),1920,1080,0),
     trak(2,ats,na,ad,b'soun',B(b'smhd',struct.pack('>II',0,0)),tab(A,na,CA,base+lv,asd,ad,None),0,0,256))
m=moov(0);m=moov(len(ft)+len(m)+8)
open(out,'wb').write(ft+m+B(b'mdat',data));print(out,round(os.path.getsize(out)/1e6,1),'Mo',nv,'images',len(V),'dans la boucle')
