#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <pthread.h>
#include <unistd.h>
#define W 1920
#define H 1080
#define HW 960
#define HH 540
typedef float F;
#define TAU 6.2831853f
static unsigned char PM[512];static F GR[256][3];static unsigned char ton[65536];
static F LOOP;
static inline F sm(F a,F b,F x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}
static inline F fade(F t){return t*t*t*(t*(t*6-15)+10);}
static inline int md(int a,int p){a%=p;return a<0?a+p:a;}
// bruit de Perlin 3D, periodique en x (px) et en z (pz)
static inline F pn(F x,F y,F z,int px,int pz){int i=floorf(x),j=floorf(y),k=floorf(z);F a=x-i,b=y-j,c=z-k;int i0=md(i,px),i1=i0+1==px?0:i0+1,k0=md(k,pz),k1=k0+1==pz?0:k0+1;j&=255;F u=fade(a),v=fade(b),w=fade(c);
 int A=PM[i0&255],B=PM[i1&255];int AA=PM[(A+j)&255],AB=PM[(A+j+1)&255],BA=PM[(B+j)&255],BB=PM[(B+j+1)&255];
#define G(h,x,y,z) ({F*g=GR[PM[(h)&255]];g[0]*(x)+g[1]*(y)+g[2]*(z);})
 F x0=G(AA+k0,a,b,c),x1=G(BA+k0,a-1,b,c),x2=G(AB+k0,a,b-1,c),x3=G(BB+k0,a-1,b-1,c),x4=G(AA+k1,a,b,c-1),x5=G(BA+k1,a-1,b,c-1),x6=G(AB+k1,a,b-1,c-1),x7=G(BB+k1,a-1,b-1,c-1);
 F p=x0+u*(x1-x0),q=x2+u*(x3-x2),r=x4+u*(x5-x4),s=x6+u*(x7-x6);p+=v*(q-p);r+=v*(s-r);return (p+w*(r-p))*1.5f;}
static unsigned sd=12345;static F ru(void){sd^=sd<<13;sd^=sd>>17;sd^=sd<<5;return (sd>>8)/16777216.f;}
static F*rd(const char*n,size_t c){char b[64];sprintf(b,"p/%s.raw",n);F*d=malloc(c*4);FILE*f=fopen(b,"rb");if(!f||fread(d,4,c,f)!=c){fprintf(stderr,"lecture %s\n",b);exit(1);}fclose(f);return d;}

// compositeur generique pilote par un fichier de reglages
static F T_;static int fr;static F*FO,*PR,*CM,*LU;static F*FB;static unsigned char*OUT;static F EXPO=1,GAIN=1,PULSE=0;static int SHAFT=0;static F SC[3];
typedef struct{F ytop,soft,unit;int px;F lit[3],omb[3],al,z0,z1,gx,gw;F g[3];int dir;F y1,base;}Cl;static Cl cl[8];static int ncl;static F*CB[8];static F*CK[8][2],*BK[6][2],*SK[2];static int kA=-1;
typedef struct{F y0,y1,unit;int p;F z0,z1,al;F c[3];int dir;F y2;}Br;static Br br[6];static int nbr;static F*BB[6];
typedef struct{F*d;int w,h,n;}Sp;static Sp sp[8];static int nsp;
typedef struct{int s;F t0,du,x0,y0,x1,y1,arc,s0,s1,cy,z,hz;F c[3];F osc,al,rk;int fl;}Ev;static Ev ev[40];static int nev;
typedef struct{int s,fl,f;F x,y,sc,rot,z,hz,al,ff;F c[3];}Dr;static Dr dr[40];static int nd_;
typedef struct{F x0,y0,x1,y1,w0,w1,v,z;F c[3];F al;int add;}Ca;static Ca ca[24];static int nca;static F CV[24];
typedef struct{int n;F x0,y0,x1,y1,vx,vy,r0,r1,wob,dur;F c[3];int tw;}Pa;static Pa pa[8];static int npa;
typedef struct{F x,y,r,c[3];}Pt;static Pt pt[4000];static int npt;static F rnd[4096];
typedef struct{F y,sp,z,hz,c[3],al;F*d;int w,h;}Nu;static Nu nu[4];static int nnu; // nappes de nuages rendues, defilement en boucle
typedef struct{int s,q;F x,y,sc,kx,sh,z,hz,c[3],ph;}He;static He he[16];static int nhe; // helices : sprite tourne dans son plan
static F*EA=0,EYH=600,EFX=1,EFY=1,EV=.5f,EB=.15f;static F*VE=0,VP=160,VS=1.5f;static F*HO[3]={0,0,0},HP[3],HF[3],HA[3];static int nho=0; /* houle : vaisseaux qui se balancent */
static F*SO=0,SP=10,SA=0; /* respiration lente */
typedef struct{int n;F x0,y0,x1,y1,vx,vy,r0,r1,c1[3],c2[3];}Fl;static Fl fl_[6];static int nfl; /* feuilles qui tombent */
 // eau qui ondule, herbes qui ploient
typedef struct{int n;F len,vy,vx,al,c[3],w;}Pl;static Pl pl[4];static int npl; // pluie
typedef struct{int n;F x0,y0,x1,y1,r,al,yh;}Ro;static Ro ro[4];static int nro; // ronds de pluie sur l'eau
typedef struct{F x,y,h,w0,w1,dr,v,z,al,c[3];}Fu;static Fu fu[24];static int nfu; // fumees de cheminee
static void ond(int x,int y,F*c);
typedef struct{F C[3],u[3],v[3],r,ph,f,yh,cz,c1[3],c2[3],hz,h[3],am;int q;}Or;static Or orb[8];static int nor;static F OP[8][7]; // planetes en orbite
static F ST_=0;static F*SKY;static F*SKYf;static F skc[3],ska=0,sku=230;
static inline F dens(const Cl*c,F x,F y,int oct,int id){F X=x/c->unit+c->dir*c->px*T_/LOOP,Y=y/c->unit*1.55f+id*17.3f,Z=T_/LOOP*8;int p=c->px,pz=8;F s=0,a=.62f;X+=.22f*pn(X,Y+40,Z,p,pz);for(int o=0;o<oct;o++){F n=pn(X,Y,Z,p,pz);s+=a*(o==0?n*1.25f:-(.62f-fabsf(n)*1.9f)*.55f+.10f);a*=.53f;X*=2;Y=Y*2+3.1f;p*=2;if(o<1){Z*=2;pz*=2;}}return s;}
static void nuage(int id,int h){Cl*c=&cl[id];int y0=(c->ytop-c->soft*1.1f)/2,y1=c->y1/2;if(y0<0)y0=0;if(y1>HH)y1=HH;for(int y=y0+((y0&1)!=h);y<y1;y+=2)for(int x=0;x<HW;x++){F px=x*2,py=y*2;F b=(py-c->ytop)/c->soft;F*o=CB[id]+(y*HW+x)*2;F d=dens(c,px,py,5,id)+b;if(d<=0){o[0]=o[1]=0;continue;}F d2=dens(c,px-c->unit*.085f,py-c->unit*.10f,4,id)+(py-c->unit*.10f-c->ytop)/c->soft;F l=.42f+(d-d2)*1.55f;l=l<0?0:l>1?1:l;l*=1-.62f*sm(.5f,2.4f,d);o[0]=l;o[1]=sm(0,.34f,d)*c->al;}}
static F fb(F X,F Y,F Z,int p,int pz,int oc){F s=0,a=.6f;for(int o=0;o<oc;o++){s+=a*pn(X,Y+o*5.1f,Z,p,pz);a*=.52f;X*=2;Y*=2;p*=2;if(o<1){Z*=2;pz*=2;}}return s;}
static void etape0(int h){for(int k=0;k<ncl;k++)nuage(k,h);
 for(int k=0;k<nbr;k++){Br*b=&br[k];int a=b->y0/2;for(int y=a+((a&1)!=h);y<HH;y+=2)for(int x=0;x<HW;x++){F yy=y*2,w=sm(b->y0,b->y1,yy)*(b->y2>0?1-sm(b->y1,b->y2,yy):1);BB[k][y*HW+x]=w<=0?0:sm(-.55f,.75f,1.1f*fb(x/(b->unit*.5f)+b->dir*b->p*T_/LOOP,y/(b->unit*.21f)+k*9,6*T_/LOOP,b->p,6,4)+w*1.25f-.62f)*w;}}
 if(ska>0)for(int y=h;y<HH;y+=2)for(int x=0;x<HW;x++)SKY[y*HW+x]=sm(0,.55f,fb(x/sku+5*T_/LOOP,y/(sku*.13f+y*.10f),5*T_/LOOP,5,5,5)+.05f)*.85f;}
static inline void bil2(const F*g,F x,F y,F*o){F gx=x*.5f,gy=y*.5f;int p=gx,q=gy;if(p>HW-2)p=HW-2;if(q>HH-2)q=HH-2;F u=gx-p,v=gy-q;g+=(q*HW+p)*2;for(int i=0;i<2;i++)o[i]=(g[i]*(1-u)+g[2+i]*u)*(1-v)+(g[HW*2+i]*(1-u)+g[HW*2+2+i]*u)*v;}
static inline F bil(const F*g,F x,F y){F gx=x*.5f,gy=y*.5f;int p=gx,q=gy;if(p>HW-2)p=HW-2;if(q>HH-2)q=HH-2;F u=gx-p,v=gy-q;g+=q*HW+p;return (g[0]*(1-u)+g[1]*u)*(1-v)+(g[HW]*(1-u)+g[HW+1]*u)*v;}
static void bande(int h){for(int y=h*H/2;y<(h+1)*H/2;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;F*o=FB+i*3;F c[3];for(int z=0;z<3;z++)c[z]=FO[i*3+z];if((EA&&EA[i]>.01f)||(VE&&VE[i]>.01f)||(SO&&SO[i]>.01f))ond(x,y,c);F Z=PR[i];if(nho){F d=0;for(int k=0;k<nho;k++)d+=HO[k][i]*HA[k];if(fabsf(d)>.01f){F Y=y+d;Y=Y<0?0:Y>H-2?H-2:Y;int J=Y;F r=Y-J;const F*o=FO+((size_t)J*W+x)*3;for(int z=0;z<3;z++)c[z]=o[z]*(1-r)+o[W*3+z]*r;Z=PR[(size_t)(int)(Y+.5f)*W+x];}}
  if(ska>0&&CM[i]>.01f){F e=bil(SKY,x,y)*CM[i]*ska;for(int z=0;z<3;z++)c[z]=c[z]*(1-e)+skc[z]*e;}
  for(int k=0;k<nnu;k++){Nu*N=&nu[k];F v=y-N->y;if(CM[i]<.01f||v<0||v>=N->h-1)continue;F u=x-N->sp*N->w*T_/LOOP;u=fmodf(u,N->w);if(u<0)u+=N->w;int I=u,J=v;if(I>=N->w)I=0;F p=u-I;int I1=I+1==N->w?0:I+1;const F*a=N->d+((size_t)J*N->w+I)*4,*b=N->d+((size_t)J*N->w+I1)*4;F al=(a[3]*(1-p)+b[3]*p)*CM[i]*N->al;for(int z=0;z<3;z++)c[z]=c[z]*(1-al)+((a[z]*(1-p)+b[z]*p)*(1-N->hz)*CM[i]*N->al+N->c[z]*N->hz*al);}
  if(LU){const F*l=LU+i*3;if(l[0]+l[1]+l[2]>.004f){F n=1+PULSE*(1.5f*pn(x/150.f,y/150.f,T_*.25f,64,(int)(.25f*LOOP))+.8f*pn(x/55.f,y/55.f,T_*.6f+9,64,(int)(.6f*LOOP)));if(n<.1f)n=.1f;for(int z=0;z<3;z++)c[z]+=l[z]*n;}}
  for(int k=0;k<nca;k++){Ca*a=&ca[k];if(Z<a->z)continue;F dy=a->y1-a->y0;F u=(y-a->y0)/dy;if(u<-.02f||u>1)continue;F uu=u<0?0:u;F cx=a->x0+(a->x1-a->x0)*uu,hw=a->w0+(a->w1-a->w0)*uu;F s=(x-cx)/hw;if(fabsf(s)>1.6f)continue;F vv=(y-a->y0);int pp=64;F fq=.045f*30/(a->w0+18);F n=pn(vv*fq/(1+.35f*uu)-CV[k]*T_,s*3.1f+k*11,0,pp,4)+.6f*pn(vv*fq*2.2f-CV[k]*2*T_,s*7.f+k*31,0,pp*2,4);F e=(1-sm(.55f+.25f*n,1.15f+.3f*n,fabsf(s)))*(.62f+.55f*n)*(1-sm(.70f,1.f,u))*sm(-.02f,.02f,u)*a->al;if(e<=0)continue;if(e>1)e=1;if(a->add){F g=.55f+.9f*n;if(g<.15f)g=.15f;for(int z=0;z<3;z++)c[z]=c[z]*(1-e)+e*a->c[z]*(z==0?.6f+.4f*g:z==1?g*g:g*g*g);}else for(int z=0;z<3;z++)c[z]=c[z]*(1-e*.8f)+e*.8f*a->c[z]*(.75f+.35f*n);}
  for(int pass=0;pass<1;pass++)for(int k=0;k<nd_;k++){Dr*w=&dr[k];if(Z<w->z)continue;Sp*S=&sp[w->s];F dx=x-w->x,dy=y-w->y,R_=(S->w+S->h)*.5f*w->sc;if(dx*dx+dy*dy>R_*R_)continue;F cs=cosf(w->rot),s=sinf(w->rot);F u=(dx*cs+dy*s)/w->sc,v=(-dx*s+dy*cs)/w->sc;if(w->fl)u=-u;u+=S->w*.5f;v+=S->h*.5f;if(u<2||v<2||u>S->w-4||v>S->h-4)continue;int n=w->sc<.28f?4:w->sc<.45f?3:w->sc<.8f?2:1;F q[4]={0};for(int A=0;A<n;A++)for(int B=0;B<n;B++){F uu=u+(A+.5f-n*.5f)/(n*w->sc)*.95f,vv=v+(B+.5f-n*.5f)/(n*w->sc)*.95f;if(uu<0||vv<0||uu>S->w-2||vv>S->h-2)continue;int I=uu,J=vv;F p=uu-I,r=vv-J;for(int t=0;t<2;t++){F kk=(t?w->ff:1-w->ff)/(n*n);if(kk<=0)continue;const F*g=S->d+((size_t)((w->f+t)%S->n)*S->h*S->w+J*S->w+I)*4;for(int z=0;z<4;z++)q[z]+=kk*((g[z]*(1-p)+g[4+z]*p)*(1-r)+(g[S->w*4+z]*(1-p)+g[S->w*4+4+z]*p)*r);}}
   if(q[3]>.002f){F al=w->al;for(int z=0;z<3;z++)c[z]=c[z]*(1-q[3]*al)+al*(q[z]*(1-w->hz)+w->c[z]*w->hz*q[3]);F qa=q[3]*al;Z=Z*(1-qa)+w->z*qa;}else if(q[0]+q[1]+q[2]>.002f)for(int z=0;z<3;z++)c[z]+=q[z]*w->al*(1-w->hz);}
  for(int k=0;k<nor;k++){Or*w=&orb[k];F*P=OP[k];if(Z<P[1]/1000)continue;F dx=(x-P[3])/P[5],dy=(y-P[4])/P[5];F d2=dx*dx+dy*dy;if(d2>1.1f)continue;F e=(1-sqrtf(d2))*P[5]+.5f;e=e<0?0:e>1?1:e;if(e<=0)continue;F nz=sqrtf(fmaxf(0,1-d2));F l=dx*P[0]-dy*P[2]-nz*P[6];l=l<0?0:l;F a=T_*TAU/LOOP*(w->q>0?6:-6);F X=dx*cosf(a)+nz*sinf(a),Zz=nz*cosf(a)-dx*sinf(a);F t=.5f+.9f*pn(X*1.6f+20,dy*4.5f+k*9+20,Zz*1.6f+4,64,16)+.4f*pn(X*4+40,dy*8+60,Zz*4+8,64,32);t=t<0?0:t>1?1:t;for(int z=0;z<3;z++){F v=(w->c1[z]*(1-t)+w->c2[z]*t)*(w->am+l*2.2f*(z==0?1.f:z==1?.72f:.42f));c[z]=c[z]*(1-e)+e*(v*(1-w->hz)+w->h[z]*w->hz);}}
  for(int k=0;k<nfu;k++){Fu*a=&fu[k];if(Z<a->z)continue;F v=(a->y-y)/a->h;if(v<0||v>1)continue;int m=(int)(LOOP*a->v/a->h*3/16+.5f);if(m<1)m=1;m*=16;F q=v*3-m*T_/LOOP;F w=a->w0+(a->w1-a->w0)*powf(v,.75f);F cx=a->x+a->dr*powf(v,1.35f)+w*1.7f*v*2*pn(q*.5f+k*3,k*5+.5f,.5f,m/2>0?m/2:1,4)+a->w1*.7f*v*pn(6*T_/LOOP,k*7+.3f,v*.8f,6,8);F s=(x-cx)/w;if(fabsf(s)>2.6f)continue;F n=pn(q*1.f+k*2,s*.9f+k*11+40,.5f,m,4)+.55f*pn(q*2.f,s*1.9f+k*17+60,.5f,m*2,4);F e=expf(-s*s*1.25f)*(.80f+.62f*n)*sm(0,.05f,v)*powf(1-v,1.3f)*a->al;if(e<=0)continue;if(e>1)e=1;for(int z=0;z<3;z++)c[z]=c[z]*(1-e)+e*a->c[z]*(.85f+.35f*n);}
  for(int k=0;k<nhe;k++){He*w=&he[k];if(Z<w->z)continue;Sp*S=&sp[w->s];F dx=(x-w->x)/w->kx,dy=y-w->y-w->sh*(x-w->x);F R_=S->w*.5f*w->sc;if(dx*dx+dy*dy>R_*R_)continue;F A_=w->ph+w->q*TAU*.25f*T_/LOOP,cs=cosf(A_),sn=sinf(A_);F u=(dx*cs+dy*sn)/w->sc+S->w*.5f,v=(-dx*sn+dy*cs)/w->sc+S->h*.5f;int n=w->sc<.25f?5:w->sc<.4f?4:w->sc<.7f?3:2;F q[4]={0};F st=.95f/(n*w->sc);for(int A=0;A<n;A++)for(int B=0;B<n;B++){F uu=u+(A-(n-1)*.5f)*st,vv=v+(B-(n-1)*.5f)*st;if(uu<0||vv<0||uu>S->w-2||vv>S->h-2)continue;int I=uu,J=vv;F p=uu-I,r=vv-J;const F*g=S->d+((size_t)J*S->w+I)*4;for(int z=0;z<4;z++)q[z]+=((g[z]*(1-p)+g[4+z]*p)*(1-r)+(g[S->w*4+z]*(1-p)+g[S->w*4+4+z]*p)*r)/(n*n);}
   if(q[3]>.002f){for(int z=0;z<3;z++)c[z]=c[z]*(1-q[3])+q[z]*(1-w->hz)+w->c[z]*w->hz*q[3];Z=Z*(1-q[3])+w->z*q[3];}}
  for(int k=0;k<ncl;k++){Cl*C=&cl[k];if(y<C->ytop-C->soft*1.1f+2||y>C->y1-3)continue;F g[2];bil2(CB[k],x,y,g);F al=g[1]*(C->z1>0?(C->base+(1-C->base)*sm(C->z0,C->z1,Z)):1);if(al>.001f){F pk=expf(-(x-C->gx)*(x-C->gx)/(C->gw*C->gw));for(int z=0;z<3;z++)c[z]=c[z]*(1-al)+al*(C->omb[z]+(C->lit[z]+C->g[z]*pk-C->omb[z])*g[0]*1.25f);}}
  for(int k=0;k<nbr;k++){Br*b=&br[k];if(y<b->y0+2)continue;F e=bil(BB[k],x,y)*sm(b->z0,b->z1,Z)*b->al;for(int z=0;z<3;z++)c[z]=c[z]*(1-e)+b->c[z]*e;}
  if(SHAFT){F t=T_/LOOP;F xx=x+(y+300)*.34f;F a=pn(xx/170.f,1.5f,t*20,64,20)+.6f*pn(xx/64.f,7.5f,t*34,64,34);F e=sm(.02f,.75f,a)*(1-sm(-100,980,y))*(.35f+.65f*sm(0,.5f,Z));for(int z=0;z<3;z++)c[z]+=SC[z]*e;}
  for(int z=0;z<3;z++)o[z]=c[z];}}
static void fin(int h){unsigned s=(fr*2+h+1)*2654435761u|1;for(int y=h*H/2;y<(h+1)*H/2;y++)for(int x=0;x<W;x++){size_t i=(size_t)y*W+x;s^=s<<13;s^=s>>17;s^=s<<5;F g=((s&1023)-511.5f)/511.5f;F q=((x-960)*(x-960)/921600.f+(y-540)*(y-540)/291600.f),vg=1-.10f*q;for(int z=0;z<3;z++){F v=FB[i*3+z]*EXPO*vg;v*=1+.007f*g;v+=.00035f*g;int t=v*8192;OUT[i*3+z]=ton[t<0?0:t>65535?65535:t];}}}
static F mixk;static F*mx0,*mx1,*mxd;static size_t mxn;
static void melange(int h){size_t a=h*(mxn/2),b=h?mxn:mxn/2;for(size_t i=a;i<b;i++)mxd[i]=mx0[i]+(mx1[i]-mx0[i])*mixk;}
typedef struct{int h,st;}Ar;static void*tr(void*q){Ar*a=q;if(a->st==0)etape0(a->h);else if(a->st==1)bande(a->h);else if(a->st==3)melange(a->h);else fin(a->h);return 0;}
static void par(int st){Ar a={0,st},b={1,st};pthread_t t;pthread_create(&t,0,tr,&b);tr(&a);pthread_join(t,0);}
static F*CBf[8],*BBf[6];
static void calc(int k,int sl){F t=T_;T_=k*6/30.f;for(int i=0;i<ncl;i++)CB[i]=CK[i][sl];for(int i=0;i<nbr;i++)BB[i]=BK[i][sl];SKY=SK[sl];par(0);T_=t;}
static void nuages(void){int k=fr/6;if(!SK[0]){for(int j=0;j<2;j++){SK[j]=calloc(HW*HH,4);for(int i=0;i<ncl;i++)CK[i][j]=calloc(HW*HH*2,4);for(int i=0;i<nbr;i++)BK[i][j]=calloc(HW*HH,4);}SKYf=calloc(HW*HH,4);for(int i=0;i<ncl;i++)CBf[i]=calloc(HW*HH*2,4);for(int i=0;i<nbr;i++)BBf[i]=calloc(HW*HH,4);}
 if(kA!=k){if(kA>=0&&kA+1==k){for(int i=0;i<ncl;i++){F*t=CK[i][0];CK[i][0]=CK[i][1];CK[i][1]=t;}for(int i=0;i<nbr;i++){F*t=BK[i][0];BK[i][0]=BK[i][1];BK[i][1]=t;}F*t=SK[0];SK[0]=SK[1];SK[1]=t;}else calc(k,0);calc(k+1,1);kA=k;}
 mixk=(fr%6)/6.f;for(int i=0;i<ncl;i++){mx0=CK[i][0];mx1=CK[i][1];mxd=CBf[i];mxn=HW*HH*2;par(3);CB[i]=CBf[i];}for(int i=0;i<nbr;i++){mx0=BK[i][0];mx1=BK[i][1];mxd=BBf[i];mxn=HW*HH;par(3);BB[i]=BBf[i];}if(ska>0){mx0=SK[0];mx1=SK[1];mxd=SKYf;mxn=HW*HH;par(3);}SKY=SKYf;}
static void ond(int x,int y,F*c){size_t i=(size_t)y*W+x;F dx=0,dy=0,g=1;F t=T_/LOOP;
 if(EA&&EA[i]>.01f){F d=100.f/(fabsf(y-EYH)+3);F X=(x-960)*d*.012f*EFX,Y=d*4.f*EFY;int p1=(int)(LOOP*EV*.30f),p2=(int)(LOOP*EV*.55f);F a=pn(X+300,Y,t*p1,256,p1),b=pn(X*2.3f+500,Y*2.6f+9,t*p2,256,p2);F n=a+.55f*b,m=EA[i];dy=m*n;dx=m*.35f*(a-.8f*b);g=1+EB*n*(m>6?1:m/6);}
 else if(VE&&VE[i]>.01f){F m=VE[i];int k=(int)(LOOP*VS/16+.5f);F a=pn(x/VP-k*16*t+800,y/(VP*.7f),t*24,16,24),b=pn(x/(VP*.23f)+400,y/(VP*.2f),t*96,64,96);dx=m*(a*1.2f+.28f*b);dy=m*.18f*a;}
 if(SO)dy+=SO[i]*SA;F X=x+dx,Y=y+dy;X=X<0?0:X>W-2?W-2:X;Y=Y<0?0:Y>H-2?H-2:Y;int I=X,J=Y;F p=X-I,r=Y-J;const F*o=FO+((size_t)J*W+I)*3;if(EA&&EA[i]>.01f&&EA[(size_t)J*W+I]<.005f)return;for(int z=0;z<3;z++)c[z]=g*((o[z]*(1-p)+o[3+z]*p)*(1-r)+(o[W*3+z]*(1-p)+o[W*3+3+z]*p)*r);}
static inline F h1(unsigned a){a^=a>>16;a*=0x7feb352d;a^=a>>15;a*=0x846ca68b;a^=a>>16;return (a>>8)/16777216.f;}
static void eauciel(void){for(int k=0;k<nro;k++){Ro*r=&ro[k];for(int i=0;i<r->n;i++){int cy=(int)(LOOP/(1.1f+.8f*h1(i*7+k*999)));F u=T_*cy/LOOP+h1(i*13+5+k*77);int g=((int)u)%cy;u-=(int)u;unsigned q=i*9176+g*131+k*7;F v=h1(q+1);F Y=r->y0+(r->y1-r->y0)*v,X=r->x0+(r->x1-r->x0)*h1(q+2);if(X<0||Y<0||X>=W||Y>=H)continue;if(EA&&EA[(size_t)Y*W+(int)X]<.01f)continue;F s=(Y-r->yh)/(H-r->yh);F R=r->r*s*(.15f+u),fl=.32f,wd=fmaxf(.7f,1.5f*s),al=r->al*(1-u)*(1-u)*sm(0,.08f,u);for(int y=Y-R*fl-3;y<=Y+R*fl+3;y++)for(int x=X-R-3;x<=X+R+3;x++)if(x>=0&&y>=0&&x<W&&y<H){size_t j=(size_t)y*W+x;if(EA&&EA[j]<.01f)continue;F e=sqrtf((x-X)*(x-X)+(y-Y)*(y-Y)/(fl*fl))-R;e=expf(-e*e/(wd*wd))*al*(y<Y?1.f:.55f);F*o=FB+j*3;for(int z=0;z<3;z++)o[z]+=e*(.10f+.8f*o[z]);}}}
 for(int k=0;k<npl;k++){Pl*p=&pl[k];F span=H+p->len*2;for(int i=0;i<p->n;i++){F sp_=.8f+.4f*h1(i*3+k*501);int cy=fmaxf(1,(int)(LOOP*p->vy*sp_/span+.5f));F u=T_*cy/LOOP+h1(i*5+1+k*31);int g=((int)u)%cy;u-=(int)u;F Y=-p->len+u*span,X=h1(i*17+g*271+k*13)*(W+500)-250+p->vx*(u-.5f)*span;F L=p->len*(.6f+.8f*h1(i*29+2));F a0=p->al*(.45f+.55f*h1(i*37+3));for(int y=fmaxf(0,Y-L);y<=Y&&y<H;y++){F f=(Y-y)/L;F xx=X-p->vx*(Y-y);int I=floorf(xx);F fr_=xx-I;F a=a0*sinf(3.1416f*f);for(int t=0;t<2;t++){int x=I+t;if(x<0||x>=W)continue;F e=a*(t?fr_:1-fr_);F*o=FB+((size_t)y*W+x)*3;for(int z=0;z<3;z++)o[z]=o[z]*(1-e*.5f)+e*p->c[z];}}}}}
static void feuil_(void){for(int k=0;k<nfl;k++){Fl*a=&fl_[k];for(int i=0;i<a->n;i++){unsigned s=i*977+k*7919;F r=a->r0+(a->r1-a->r0)*h1(s+1)*h1(s+1),pr=.55f+.45f*(r-a->r0)/(a->r1-a->r0+.01f);F sp_=(a->y1-a->y0)/(a->vy*pr);int cy=fmaxf(1,(int)(LOOP/(sp_*(1.1f+.9f*h1(s+2)))+.5f));F du=LOOP/cy,u=T_/du+h1(s+3);int g=((int)u)%cy;u-=(int)u;F t=u*du;if(t>sp_)continue;unsigned v=s+g*131;F w=.9f+.8f*h1(v+4),ph=h1(v+5)*TAU;
 F X=a->x0+(a->x1-a->x0)*h1(v+6)+a->vx*pr*t+r*6*sinf(w*t+ph),Y=a->y0+a->vy*pr*t+r*1.6f*cosf(2*w*t+2*ph);F an=.8f*cosf(w*t+ph)+h1(v+7)*TAU,asp=.22f+.60f*fabsf(sinf(w*1.3f*t+ph*2)),cs=cosf(an),sn=sinf(an),al=sm(0,.03f,t/sp_)*(1-sm(.93f,1,t/sp_)),m=h1(v+8),li=.65f+.6f*asp;
 for(int y=Y-r-2;y<=Y+r+2;y++)for(int x=X-r-2;x<=X+r+2;x++)if(x>=0&&y>=0&&x<W&&y<H){F dx=x-X,dy=y-Y,p=(dx*cs+dy*sn)/r,q=(-dx*sn+dy*cs)/(r*asp);F b=1-p*p;if(b<0)b=0;F d=sqrtf(p*p+q*q*(1.2f-.5f*p));F e=(1-d)*r*fmaxf(.4f,asp)+.5f;e=(e<0?0:e>1?1:e)*al;if(e<=0)continue;F*o=FB+((size_t)y*W+x)*3;for(int z=0;z<3;z++)o[z]=o[z]*(1-e)+e*li*(a->c1[z]*(1-m)+a->c2[z]*m);}}}}
static void lum(void){for(int k=0;k<npt;k++){Pt*p=&pt[k];F r=p->r<.75f?.75f:p->r,q=(p->r/r)*(p->r/r);int R=r*6+2;for(int y=p->y-R;y<=p->y+R;y++)for(int x=p->x-R;x<=p->x+R;x++)if(x>=0&&y>=0&&x<W&&y<H){F d=((x-p->x)*(x-p->x)+(y-p->y)*(y-p->y))/(r*r),e=(expf(-d)+.09f*expf(-d*.12f))*q;F*o=FB+((size_t)y*W+x)*3;for(int z=0;z<3;z++)o[z]+=p->c[z]*e;}}}
int main(int ac,char**av){char*dir=av[1];int NF=atoi(av[2]);LOOP=NF/30.f;int nd=ac-3;if(chdir(dir))return 3;
 for(int i=0;i<256;i++)PM[i]=i;for(int i=255;i>0;i--){int j=ru()*(i+1);unsigned char t=PM[i];PM[i]=PM[j];PM[j]=t;}for(int i=0;i<256;i++){PM[i+256]=PM[i];F z=ru()*2-1,a=ru()*TAU,r=sqrtf(1-z*z);GR[i][0]=r*cosf(a);GR[i][1]=r*sinf(a);GR[i][2]=z;}for(int i=0;i<4096;i++)rnd[i]=ru();
 for(int i=0;i<65536;i++){F x=i/8192.f;F y=(x*(2.51f*x+.03f))/(x*(2.43f*x+.59f)+.14f);if(y>1)y=1;ton[i]=255*powf(y,1/2.2f)+.5f;}
 size_t n=W*H;FO=rd("fond",n*3);PR=rd("prof",n);CM=rd("cielm",n);OUT=malloc(n*3);FB=malloc(n*12);
 FILE*f=fopen("scene.txt","r");char L[600],nm[64];while(fgets(L,600,f)){
  if(sscanf(L,"expo %f",&EXPO)==1);
  else if(sscanf(L,"lueur %f",&PULSE)==1)LU=rd("lueur",n*3);
  else if(sscanf(L,"rayons %f %f %f",SC,SC+1,SC+2)==3)SHAFT=1;
  else if(sscanf(L,"ciel %f %f %f %f %f",&ska,&sku,skc,skc+1,skc+2)==5);
  else if(!strncmp(L,"mer ",4)){Cl*c=&cl[ncl];sscanf(L+4,"%f %f %f %d %d %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f",&c->ytop,&c->soft,&c->unit,&c->px,&c->dir,&c->y1,&c->al,&c->z0,&c->z1,&c->base,c->lit,c->lit+1,c->lit+2,c->omb,c->omb+1,c->omb+2,&c->gx,&c->gw,c->g,c->g+1,c->g+2,&c->g[2]);CB[ncl++]=calloc(HW*HH*2,4);}
  else if(!strncmp(L,"brume ",6)){Br*b=&br[nbr];b->y2=0;sscanf(L+6,"%f %f %f %d %d %f %f %f %f %f %f %f",&b->y0,&b->y1,&b->unit,&b->p,&b->dir,&b->z0,&b->z1,&b->al,b->c,b->c+1,b->c+2,&b->y2);BB[nbr++]=calloc(HW*HH,4);}
  else if(!strncmp(L,"sprite ",7)){Sp*s=&sp[nsp++];sscanf(L+7,"%s %d %d %d",nm,&s->w,&s->h,&s->n);s->d=rd(nm,(size_t)s->w*s->h*s->n*4);}
  else if(sscanf(L,"eau %f %f %f %f %f",&EYH,&EFX,&EFY,&EV,&EB)==5)EA=rd("eau",n);
  else if(sscanf(L,"herbe %f %f",&VP,&VS)==2)VE=rd("herbe",n);
  else if(sscanf(L,"houle %f %f",&HP[nho],&HF[nho])==2){sprintf(nm,"houle%d",nho);HO[nho++]=rd(nm,n);}
  else if(sscanf(L,"souffle %f",&SP)==1)SO=rd("souffle",n);
  else if(!strncmp(L,"feuilles ",9)){Fl*a=&fl_[nfl++];sscanf(L+9,"%d %f %f %f %f %f %f %f %f %f %f %f %f %f %f",&a->n,&a->x0,&a->y0,&a->x1,&a->y1,&a->vx,&a->vy,&a->r0,&a->r1,a->c1,a->c1+1,a->c1+2,a->c2,a->c2+1,a->c2+2);}
  else if(!strncmp(L,"orbite ",7)){Or*w=&orb[nor++];F*q[]={w->C,w->C+1,w->C+2,w->u,w->u+1,w->u+2,w->v,w->v+1,w->v+2,&w->r,&w->ph,&w->f,&w->yh,&w->cz,w->c1,w->c1+1,w->c1+2,w->c2,w->c2+1,w->c2+2,&w->am,&w->hz,w->h,w->h+1,w->h+2};char*s=L+7,*e;w->q=strtol(s,&e,10);for(int i=0;i<25;i++){s=e;*q[i]=strtof(s,&e);}}
  else if(!strncmp(L,"nuees ",6)){Nu*N=&nu[nnu++];sscanf(L+6,"%s %d %d %f %f %f %f %f %f %f",nm,&N->w,&N->h,&N->y,&N->sp,&N->al,&N->hz,N->c,N->c+1,N->c+2);N->d=rd(nm,(size_t)N->w*N->h*4);}
  else if(!strncmp(L,"helice ",7)){He*w=&he[nhe++];sscanf(L+7,"%d %f %f %f %f %f %d %f %f %f %f %f %f",&w->s,&w->x,&w->y,&w->sc,&w->kx,&w->sh,&w->q,&w->ph,&w->z,&w->hz,w->c,w->c+1,w->c+2);}
  else if(!strncmp(L,"fumee ",6)){Fu*a=&fu[nfu++];sscanf(L+6,"%f %f %f %f %f %f %f %f %f %f %f %f",&a->x,&a->y,&a->h,&a->w0,&a->w1,&a->dr,&a->v,&a->z,&a->al,a->c,a->c+1,a->c+2);}
  else if(!strncmp(L,"pluie ",6)){Pl*p=&pl[npl++];sscanf(L+6,"%d %f %f %f %f %f %f %f",&p->n,&p->len,&p->vy,&p->vx,&p->al,p->c,p->c+1,p->c+2);}
  else if(!strncmp(L,"ronds ",6)){Ro*r=&ro[nro++];sscanf(L+6,"%d %f %f %f %f %f %f %f",&r->n,&r->x0,&r->y0,&r->x1,&r->y1,&r->r,&r->al,&r->yh);}
  else if(!strncmp(L,"vol ",4)){Ev*e=&ev[nev++];e->osc=4;e->al=1;e->rk=.7f;sscanf(L+4,"%d %f %f %f %f %f %f %f %f %f %d %f %f %f %f %f %f %f %f %f",&e->s,&e->t0,&e->du,&e->x0,&e->y0,&e->x1,&e->y1,&e->arc,&e->s0,&e->s1,&e->fl,&e->cy,&e->z,&e->hz,e->c,e->c+1,e->c+2,&e->osc,&e->al,&e->rk);}
  else if(!strncmp(L,"chute ",6)){Ca*c=&ca[nca];sscanf(L+6,"%f %f %f %f %f %f %f %f %f %f %f %f %d",&c->x0,&c->y0,&c->x1,&c->y1,&c->w0,&c->w1,&c->v,&c->z,c->c,c->c+1,c->c+2,&c->al,&c->add);CV[nca]=64*fmaxf(1,(int)(LOOP*c->v/64+.5f))/LOOP;nca++;}
  else if(!strncmp(L,"poudre ",7)){Pa*p=&pa[npa++];sscanf(L+7,"%d %f %f %f %f %f %f %f %f %f %f %f %f %f %d",&p->n,&p->x0,&p->y0,&p->x1,&p->y1,&p->vx,&p->vy,&p->r0,&p->r1,&p->wob,&p->dur,p->c,p->c+1,p->c+2,&p->tw);}
 }fclose(f);
 for(int q=0;q<(nd>0?nd:NF);q++){fr=nd>0?atoi(av[3+q])%NF:q;T_=fr/30.f;for(int k=0;k<nho;k++){int c=LOOP/HP[k]+.5f;HA[k]=sinf(TAU*c*T_/LOOP+HF[k])*(.75f+.25f*sinf(TAU*(c/5)*T_/LOOP+k));}{F c=LOOP/fmaxf(1,(int)(LOOP/SP+.5f)),p=fmodf(T_/c,1);SA=p<.42f?sm(0,.42f,p):1-sm(.42f,.97f,p);}nuages();nd_=0;
  for(int k=0;k<nev;k++){Ev*e=&ev[k];F t=T_-e->t0;if(e->du>=LOOP-.5f)t=T_;else if(t<0)t+=LOOP;if(t>e->du)continue;F u=t/e->du;Dr*d=&dr[nd_++];int st=e->du>=LOOP-.5f;Sp*S=&sp[e->s];F cy=st?LOOP/fmaxf(1,(int)(LOOP/e->cy+.5f)):e->cy;
   if(st){d->x=e->x0;d->y=e->y0+e->osc*sinf(TAU*(int)(LOOP/9)*T_/LOOP+k);d->sc=e->s0;d->rot=e->arc;}
   else{d->x=e->x0+(e->x1-e->x0)*u;F w=T_*TAU/(e->cy*2.3f);d->y=e->y0+(e->y1-e->y0)*u-e->arc*sinf(u*3.14159f)+e->osc*sinf(w);d->sc=e->s0+(e->s1-e->s0)*u;F sl=((e->y1-e->y0)-e->arc*3.14159f*cosf(u*3.14159f)+e->osc*cosf(w)*TAU/(e->cy*2.3f)*e->du)/(e->x1-e->x0);d->rot=atanf(sl)*e->rk;}
   F ph=fmodf(T_/cy+k*.37f,1)*S->n;d->f=(int)ph%S->n;d->ff=ph-(int)ph;d->s=e->s;d->fl=e->fl;d->z=e->z;d->hz=e->hz;d->al=e->al*(st?1:sm(0,.04f,u)*(1-sm(.96f,1,u)));for(int z=0;z<3;z++)d->c[z]=e->c[z];}
  for(int k=0;k<nor;k++){Or*w=&orb[k];F a=w->ph+TAU*w->q*T_/LOOP,P[3];for(int z=0;z<3;z++)P[z]=w->u[z]*cosf(a)+w->v[z]*sinf(a);F n=sqrtf(P[0]*P[0]+P[1]*P[1]+P[2]*P[2]);F X=w->C[0]+P[0],Y=w->C[1]+P[1],Zz=w->C[2]+P[2]-w->cz;OP[k][0]=-P[0]/n;OP[k][1]=Y;OP[k][2]=-P[2]/n;OP[k][6]=-P[1]/n;OP[k][3]=960+w->f*X/Y;OP[k][4]=w->yh-w->f*Zz/Y;OP[k][5]=w->f*w->r/Y;}
  par(1);npt=0;int ri=0;for(int k=0;k<npa;k++){Pa*p=&pa[k];for(int i=0;i<p->n&&npt<4000;i++){F*r=rnd+(ri*8)%4080;ri++;int cy=fmaxf(1,(int)(LOOP/(p->dur*(.7f+.6f*r[0]))+.5f));F u=fmodf(T_*cy/LOOP+r[1],1);F du=LOOP/cy,t=u*du;int gen=(int)(T_*cy/LOOP+r[1])%cy;F*r2=rnd+((ri*8+gen*56)%4080);F b=sm(0,.18f,u)*(1-sm(.7f,1,u));if(p->tw)b*=.25f+.75f*fabsf(sinf(t*1.7f*(.6f+r[2])+r[3]*6));Pt*o=&pt[npt++];o->x=p->x0+(p->x1-p->x0)*r2[4]+p->vx*(.5f+r[5])*t+p->wob*sinf(t*.9f+r[3]*6);o->y=p->y0+(p->y1-p->y0)*r2[5]+p->vy*(.5f+r[6])*t+.5f*p->wob*sinf(t*.7f+r[2]*6);o->r=p->r0+(p->r1-p->r0)*r[7]*r[7];for(int z=0;z<3;z++)o->c[z]=p->c[z]*b;}}
  eauciel();feuil_();lum();par(2);fwrite(OUT,1,n*3,stdout);}
 return 0;}
