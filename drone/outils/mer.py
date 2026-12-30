# mer.py nom [seuil, 1.9 conseillé] : enfonce sous la mer recréée (env MER) tout relief laser plus bas que le seuil : sinon la surface de l'eau mesurée perce en éclats sombres
import sys,numpy as np,cv2
n=sys.argv[1];S=float(sys.argv[2]) if len(sys.argv)>2 else .75;p=f'd/{n}/alt.bin';f=open(p,'rb');G=[]
while 1:
    h=np.fromfile(f,np.float32,2)
    if len(h)<2:break
    N=int(h[1]);G.append((h,np.fromfile(f,np.float32,N*N).reshape(N,N).copy(),np.fromfile(f,np.float32,N*N).reshape(N,N).copy()))
with open(p,'wb') as f:
    for h,s,g in G:
        w=(s<(S if h[0]<1 else S*1.6)) # au loin, seuil plus haut
        if h[0]<1: # garde l'eau ouverte, enlève aussi les petites taches (bateaux, bouées)
            c,l,st,_=cv2.connectedComponentsWithStats((~w).astype(np.uint8));k=np.array([0]+[i for i in range(1,c) if st[i,4]<600]);w|=np.isin(l,k)
        else: # au loin : grandes nappes d'eau mal mesurées, isolées et basses
            c,l,st,_=cv2.connectedComponentsWithStats((~w).astype(np.uint8));k=[i for i in range(1,c) if st[i,4]<6000 and s[l==i].max()<8] if c<3000 else [];w|=np.isin(l,k)
        s[w]=np.minimum(s[w],-5);g[w]=np.minimum(g[w],-5);h.tofile(f);s.tofile(f);g.tofile(f);print(h,round(w.mean(),3))
