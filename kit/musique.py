"""musique.py : accompagnement avec de vrais instruments (FluidSynth + FluidR3_GM), écrit pour chaque épisode et calé sur ses phrases"""
import random,subprocess,os,numpy as np,soundfile as sf,mido
SF="/usr/share/sounds/sf2/FluidR3_GM.sf2"
GAM=dict(M=[0,2,4,5,7,9,11],m=[0,2,3,5,7,8,10])
STY={ # programmes General MIDI : cordes pincées 45, contrebasse 32, clarinette 71, basson 70, marimba 12, célesta 8, piano 0, flûte 73, accordéon 21, cordes 48, guitare nylon 24, glock 9
 'malin':dict(bpm=(104,116),acc=45,bas=32,mel=71,rep=70,mode='M',prog=[[0,4,5,4],[0,5,1,4],[0,3,0,4]]),
 'tendre':dict(bpm=(80,90),acc=24,bas=32,mel=73,rep=8,mode='M',prog=[[0,5,3,4],[0,2,3,4],[3,4,0,5]]),
 'tendu':dict(bpm=(96,108),acc=45,bas=43,mel=70,rep=12,mode='m',prog=[[0,5,3,4],[0,3,5,4]]),
 'joyeux':dict(bpm=(116,126),acc=12,bas=32,mel=21,rep=71,mode='M',prog=[[0,3,4,0],[0,4,5,3]])}
def jouer(ph,fin,dur,style,lecon,graine,wav):
    """ph : [[texte,début,fin]] ; lecon : n° de la phrase où commence la leçon (la musique s'y calme) ; après `fin` : reprise puis cadence finale"""
    R=random.Random(graine); S=STY[style]; bpm=R.randint(*S['bpm']); b=60/bpm; key=R.choice([55,57,58,60,53]); g=GAM[S['mode']]; prog=R.choice(S['prog']); tl=ph[lecon-1][1]
    n=lambda d,o=0:key+12*(o+d//7)+g[d%7]
    E=[]; add=lambda t,ch,p,v,l:E.append((max(0,t),max(0,t)+l,ch,int(p),int(max(1,min(120,v)))))
    mot=[(R.choice([0,.5,1,1.5]),R.choice([.5,.5,1]),R.choice([0,2,4,1,5])) for _ in range(4)]; bar=4*b; k=0; t=0.0; der=dur-2.4
    while t<der:
        c=prog[k%4]; calme=tl-.2<=t<fin-.1; retour=t>=fin-.1; v=(.62 if calme else 1)*(1+.05*(k%2))
        tri=[n(c),n(c+2),n(c+4)]
        if calme:
            for i,p in enumerate(tri): add(t+i*b*.5,4,p,46,bar); add(t+2*b+i*b*.5,4,p+12,38,b*2)
            add(t,1,n(c,-2),50,bar)
        elif k==0:
            for i in range(4): add(t+i*b,0,tri[i%3],62,b*.4)
        else:
            for i in range(4):
                if i%2==0: add(t+i*b,1,n(c if i==0 else c+4,-2),78*v,b*.8)
                else: [add(t+i*b+R.uniform(0,.012),0,p,60*v+R.randint(-5,5),b*.35) for p in tri]
            if k%2==1 or retour:
                x=0
                for o,l,dg in mot[:3+(k%4==3)]:
                    if x+o*.5<4: add(t+(x)*b,2 if k%4<2 else 3,n(c+dg,1),(66 if not retour else 78)+R.randint(-6,6),l*b*.9)
                    x+=.5+l
            if k%4==3: [add(t+(3+j*.25)*b,0,n(4+j,0),58+4*j,b*.2) for j in range(4)]
            [add(t+i*b*.5,9,42 if i%2 else 70,(26 if i%2 else 34)*v,.05) for i in range(8)]
        t+=bar; k+=1
        if tl-.2-bar*.6<t<tl-.2: t=tl-.15     # la leçon commence sur un temps calme
        if fin-.1-bar*.6<t<fin-.1 or (calme and t<fin-.1<t+bar*.5): t=fin
    t=max(t,der) if t<dur-1 else dur-1.6
    [add(t,ch,p,80,.25) for ch,p in((0,n(4)),(0,n(6)),(0,n(8)),(1,n(4,-2)))]; [add(t+b,ch,p,88,1.1) for ch,p in((0,n(0)),(0,n(2)),(0,n(4)),(1,n(0,-2)),(3,n(0,1)))]
    E=[(a,z,*r) for a,z,*r in E if a<dur-.4]
    mid=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); mid.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000))
    for ch,pr,vol,pan in((0,S['acc'],92,48),(1,S['bas'],96,64),(2,S['mel'],78,78),(3,S['rep'],78,50),(4,0,84,64),(9,0,70,64)):
        if ch!=9: tr.append(mido.Message('program_change',channel=ch,program=pr))
        tr.append(mido.Message('control_change',channel=ch,control=7,value=vol)); tr.append(mido.Message('control_change',channel=ch,control=10,value=pan)); tr.append(mido.Message('control_change',channel=ch,control=91,value=45))
    ev=sorted([(a,1,ch,p,v) for a,z,ch,p,v in E]+[(z,0,ch,p,0) for a,z,ch,p,v in E]); last=0
    for a,on,ch,p,v in ev: q=round(a*960); tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=q-last)); last=q
    mid.save(wav+".mid"); subprocess.run(["fluidsynth","-ni","-q","-r","48000","-g","0.7","-F",wav,SF,wav+".mid"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); os.remove(wav+".mid")
    x,_=sf.read(wav); return x.mean(1) if x.ndim>1 else x
