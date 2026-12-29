# SLOW CORNER : à lire en premier
Chaîne YouTube d'ambiances de 3 h, @SlowCornerAmbience, id UCyceQuXbA7ahTiZ7mLeErIA. Eliott veut 2 nouveaux mondes par nuit, plus travaillés (29/12/2026 ; avant : 3), en autonomie totale.

## Ce qu'il aime
- L'écran = ce qu'on voit À TRAVERS une fenêtre : jamais de cadre, de rebord ni d'objets devant. Un lieu fou, impossible, où on a envie de rester. Référence : village (s8), pics aux dragons (s1), jungle aux singes.
- LA RÈGLE DE LA FENÊTRE (Eliott, 29/12) : pas « juste » un monde, mais un monde qu'on peut voir à travers une fenêtre. Avant de construire, écrire en une phrase : « Je suis dans [quel endroit], à ma fenêtre, et dehors je vois… ». Puis vérifier sur le brouillon :
  1. Le regard est celui d'une personne debout ou assise à sa fenêtre : hauteur précise et crédible (étage, tour, cabane, cabine), horizon droit, caméra fixe. Pas de vue de drone, pas de point de vue flottant au milieu du vide ou au ras du sol.
  2. On regarde DEHORS. Jamais l'intérieur d'une pièce (la bibliothèque s10 est l'erreur à ne pas refaire).
  3. Ce qu'on voit juste devant et en contrebas appartient au lieu où l'on est : toits voisins, cour, ruelle, branches de l'arbre qui porte la cabane, falaise de la tour, quai sous la maison. Cela remplit le bas de l'image et donne l'échelle.
  4. Une vue avec de la profondeur : proche, milieu, lointain, et un point qui attire l'œil sans être en plein centre.
  5. De la vie tranquille au loin, comme quand on regarde par la fenêtre : lumière qui s'allume, fumée de cheminée, barque, lanterne, animal qui passe.
  6. Le son est celui qu'on entend depuis cette fenêtre : dehors un peu adouci, avec de la distance.
  Toujours SANS cadre, rebord, rideau, vitre ni objet devant : il trouve ce rendu moyen. La fenêtre se devine par le point de vue. Bons exemples : ville sous la pluie (s11), village dans les arbres (s8), ville la nuit, jungle.
- Travailler chaque monde : au moins 3 brouillons regardés et corrigés. Beaucoup de détails qui racontent une vie (portes, escaliers, balcons, linge, jardins, passerelles, enseignes sans texte), matières usées, formes irrégulières, pas de copies visibles en rang, une lumière principale claire et des ombres. Regarder aussi des recadrages à 100 % du premier plan. Se demander : est-ce que je resterais 3 h devant ?
- Calme : peu d'animations, lentes. Au plus un animal qui passe de temps en temps. Lumière soignée, premier plan sombre ou proche + plan moyen + lointains dans la brume.
- Chaque vidéo = un VRAI nouveau monde (lieu, formes, lumière, couleurs, cadrage, sons). Interdit : recolorer ou réutiliser un décor existant. YouTube retire la monétisation de toute la chaîne si les vidéos se ressemblent ou semblent faites à la chaîne. Mieux vaut 1 très bonne vidéo que 2 moyennes.
- Aucun personnage, lieu ou titre d'une œuvre connue. Rien de violent.

## file.json : le calendrier
`slug`, `dossier`, `titre` (100 caractères maximum), `description`, `sortie` "AAAA-MM-JJ HH:MM" (heure de Paris), `statut` (en fabrication → à publier → programmée → publiée), `parts`, `sha`, `lien`, `envoi` (heure d'envoi). Créneaux : 12:00 et 18:00, un seul par créneau, 2 par jour (celles déjà programmées à 21:00 restent).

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
## Idées (toujours avec l'endroit où se trouve la fenêtre)
Chambre d'une maison sur pilotis, port de pêcheurs sous une lune géante ; cabine d'une station spatiale, nébuleuse et autres modules au loin ; monastère accroché à la falaise, cent cascades au lever du soleil ; étage d'une maison de papier, rivière de lanternes ; tour du port des vaisseaux volants, quais dans les nuages ; auberge d'une oasis, ruelles et palmiers au crépuscule ; chambre du gardien de phare, tempête et bateaux au loin ; maison de thé en haut des terrasses de cerisiers ; appartement d'une ville sous cloche, cratère lunaire et Terre au ciel ; cabane de forêt d'automne, géant de pierre endormi en face ; ferme sous deux lunes, champ de fleurs lumineuses ; maison d'un canyon aux ponts suspendus, montgolfières ; logement dans une horloge en ruine, ville envahie de plantes ; cabine d'un dirigeable à quai, autres dirigeables au couchant ; maison troglodyte au bord d'un cratère turquoise ; moulin au-dessus d'un marais aux saules et lanternes ; chalet au-dessus d'un village sous la neige, train au loin ; observatoire sur un pic, vallée de lumières et voie lactée ; tour d'une ville bâtie sur le dos d'un pont immense ; hublot d'un village sous-marin, jardins de corail et maisons-bulles.
