# pret.py : reporte les lignes PRET d'un journal dans file.json ; usage : python3 pret.py films2.log
import json,re,sys
p='/home/claude/envoi/file.json';L=json.load(open(p))
for s,n,h in re.findall(r'PRET slug=(\S+) parts=(\d+) sha=(\w+)',open(sys.argv[1]).read()):
    for x in L:
        if x['slug']==s and x['statut']=='en fabrication':x.update(statut='à publier',parts=int(n),sha=h);print(s,'à publier')
json.dump(L,open(p,'w'),ensure_ascii=False,indent=1)
