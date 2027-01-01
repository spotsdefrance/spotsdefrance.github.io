# deux vaisseaux de s17 vus de profil (images detourees) pour les passages lents au loin
t=open('s17.py').read();a=t.index('# ---------- fenetres, portes');b=t.index('CQ=[bruite');e=t.index("print('vaisseaux'")
import sys,os
sys.argv=['x','1','32','nuit'];exec(t[:a]+t[b:e])
for o in list(sc.collection.objects):
    if o.type=='MESH':bpy.data.objects.remove(o)
cam.type='ORTHO';R.resolution_x=720;R.resolution_y=440;cam.shift_y=0;cam.clip_end=2000
soleil((.62,-.74,-.17),5.2,(1,.50,.34),.03)
for n,k in((0,3),(1,1)):
    L_=(38,30,26,34)[k];cam.ortho_scale=L_*1.5;co.location=(0,-300,L_*.13);o=put(VX[k][0],(0,0,0),(0,0,.18))
    for l in range(2):point((L_*.3*(1-2*l),-6,2),260,(1,.55,.22),1)
    R.filepath=f'/home/claude/m5/s17/b/nef{n}.exr';bpy.ops.render.render(write_still=True)
    for q in list(sc.collection.objects):
        if q.type=='MESH' or q.name.startswith('p'):bpy.data.objects.remove(q)
