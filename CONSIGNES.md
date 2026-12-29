# SLOW CORNER : à lire en premier
Chaîne YouTube d'ambiances de 3 h, @SlowCornerAmbience, id UCyceQuXbA7ahTiZ7mLeErIA. Eliott veut 3 sorties par jour (28/12/2026), en autonomie totale.

## Ce qu'il aime
- L'écran = ce qu'on voit À TRAVERS une fenêtre : jamais de cadre, de rebord ni d'objets devant. Un lieu fou, impossible, où on a envie de rester. Référence : village (s8), pics aux dragons (s1), jungle aux singes.
- Calme : peu d'animations, lentes. Au plus un animal qui passe de temps en temps. Lumière soignée, premier plan sombre ou proche + plan moyen + lointains dans la brume.
- Chaque vidéo = un VRAI nouveau monde (lieu, formes, lumière, couleurs, cadrage, sons). Interdit : recolorer ou réutiliser un décor existant. YouTube retire la monétisation de toute la chaîne si les vidéos se ressemblent ou semblent faites à la chaîne. Mieux vaut 1 bonne vidéo que 3 moyennes.
- Aucun personnage, lieu ou titre d'une œuvre connue. Rien de violent.

## file.json : le calendrier
`slug`, `dossier`, `titre` (100 caractères maximum), `description`, `sortie` "AAAA-MM-JJ HH:MM" (heure de Paris), `statut` (en fabrication → à publier → programmée → publiée), `parts`, `sha`, `lien`, `envoi` (heure d'envoi). Créneaux : 12:00, 18:00, 21:00. Un seul par créneau, 3 par jour.

## Fabriquer (tout est dans atelier/, à copier dans /home/claude/m5, chemins en dur)
Installer : pip install --break-system-packages bpy openexr opencv-python-headless numpy scipy ; ffmpeg ; gcc -O3 -march=native -ffast-math -o monde2 monde.c -lm -lpthread
2 cœurs, 8 Go : un seul rendu ou film à la fois.
1. sN.py = décor Blender. lib.src (roche, roc_mat, feuil, couronne, tube, soleil, point, rendre) et lib2.src (pic, arche, sol, cristal, rayon). Unités : mètres, caméra vers +y. Exemples récents : s6 glace, s7 désert, s8 village.
2. Brouillon : `python3 sN.py .4 16 nuit,prof` (1 min), pN.py (ciel, brume, prep.py), sN/scene.txt (animations, moteur monde.c), puis `./monde2 sN 7200 900 | ffmpeg -f rawvideo -pix_fmt rgb24 -s 1920x1080 -i - -frames:v 1 t.jpg`. REGARDER l'image, corriger, recommencer jusqu'à ce que ce soit beau.
3. nN.py = son de synthèse (sonlib.py), boucle de 7 min, cible -24 LUFS. Adapté au lieu, doux, sans son agressif.
4. `sh serie.sh sN` : rendu final + son (6 à 20 min). Revoir l'image finale.
5. `sh film.sh sN` : boucle de 4 min (6 à 25 min). `sh livre.sh sN "nom" slug seconde` : 3 h, extrait, miniature, morceaux, et la ligne PRET (parts, sha) à reporter dans file.json avec le statut « à publier ».
6. `sh pousse.sh` : envoie /home/claude/depot sur la branche slowcorner-depot, refaite à chaque fois. N'y laisser que les vidéos pas encore envoyées à YouTube : avant, y remettre celles encore « à publier » faites par un autre passage (les récupérer de la branche).
Sauver chaque nouveau sN.py, pN.py, nN.py, scene.txt dans atelier/, commit et push sur slowcorner.
Ajouts du 29/12 : lib3.src (boite, tourne, barre, groupe = fusionner pour instancier, crete, grille) ; `sh br.sh sN [image] [échelle] [spp]` = brouillon complet vers t_sN.jpg ; `sh raccord.sh sN` À LANCER AVANT LE FILM (raccord doit être proche de pas, sinon la boucle saute). scene.txt accepte aussi : `eau` (reflets qui ondulent, masque p/eau.raw), `herbe` (fleurs qui ploient), `nuees` (cumulus qui défilent), `helice` (quarts de tour : multiple de 4), `orbite` (planètes), `pluie` et `ronds` ; exemples dans p9.py, p10.py, p11.py. Film : 15 à 25 min, 3 200 kbit/s maximum (environ 90 Mo, envoi raisonnable).
Scènes 1 à 5 : p2, s1, s3, s5 utilisent des sprites (pose.py, meduse.py, phenix.py, tortue.py) à recalculer si besoin.

## Envoyer : poster.js (mode d'emploi en tête du fichier)
`clic` est dans le repère de la page (`fenetre`) : multiplier par largeur de capture / largeur de fenetre (1032/826 le 28/12), et vérifier sur la capture. Après un push, laisser jusqu'à 5 minutes à raw.githubusercontent.com.
Après un `sh livre.sh`, `python3 pret.py journal.log` reporte parts et sha dans file.json.
Limite YouTube : environ 9 envois par 24 h glissantes. « Limite quotidienne atteinte » : attendre, ne jamais cliquer sur « Valider », ne pas contourner.
Avertissement, validation d'identité, réclamation ou blocage : tout arrêter et le dire.

## Mondes déjà faits (ne pas refaire)
Monde magique au château flottant, ville la nuit, donjon aux dragons, cité engloutie, jungle aux singes, pics aux dragons, champignons géants, volcan, tortues du ciel, village dans les arbres, canyon de glace sous l'aurore, désert à la planète à anneaux, vallée des moulins géants au printemps (s9), bibliothèque ronde sans fin à la sphère armillaire (s10), ville aux ponts habités sous la pluie (s11).
## Idées
village de pêcheurs sur pilotis sous une lune géante ; gare spatiale avec vue sur une nébuleuse ; cascades géantes et temple au lever du soleil ; ville de papier et lanternes sur l'eau ; port de vaisseaux volants dans les nuages ; grotte aux vers luisants avec rivière souterraine ; cité dans une oasis ; phare dans la tempête ; jardin de cerisiers sur des îles en terrasses ; ville sous une cloche au fond d'un cratère lunaire ; forêt d'automne avec un géant de pierre endormi ; champ de fleurs lumineuses sous deux lunes ; canyon aux ponts suspendus et montgolfières ; ruines d'une horloge géante envahies par la végétation. Île-serre géante aux palmiers sous une verrière et la tempête dehors ; salines roses en miroir avec des flamants au lever du jour ; mine de cristaux aux wagonnets et roues à eau ; plage de sable noir aux bioluminescences et aux aiguilles de basalte ; monastère suspendu dans une mer de nuages dorée ; marais brumeux aux saules et lanternes flottantes ; intérieur d'un dirigeable géant avec jardin ; gorge aux cent cascades et roues de bois ; observatoire sur un pic, voie lactée et coupole ouverte ; champ de lavande et ruines romaines sous l'orage lointain ; ville de sel blanche au bord d'un cratère turquoise ; intérieur d'un coquillage nacré géant au bord de l'eau.
