import json
S=json.load(open("scen.json")); o={}
for n,e in S.items():
    t=.35; P=[];M=[]
    for p in e["phrases"]:
        a=t; L=[]
        for w in p.split():
            if any(ch.isalnum() for ch in w): L.append([w.strip("«» "),round(t,2),round(t+.3,2)]); t+=.32
        P.append([p,a,t]); M.append(L); t+=.25
    o[n]={"titre":e["titre"],"phrases":P,"mots":M,"fin":t}
json.dump(o,open("faux.json","w"))
