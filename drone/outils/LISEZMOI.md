# Fabriquer un film « vu de l'espace » (28/12/2026)
- Installer : pip `kokoro-onnx soundfile opencv-python-headless` ; polices Archivo et Besley (google/fonts) dans `/home/claude/shorts/` ; Kokoro v1.0 (`kokoro.onnx`, `voices.bin`) dans `/home/claude/voix/` ; Embree 4.3.3 depuis les versions GitHub.
- Compiler SANS `-ffast-math` (sinon la Terre vue de haut devient blanche) : `g++ -O3 -march=native -w -I embree/include -o t t.cpp -L embree/lib -Wl,-rpath,... -lembree4 -l:libtbb.so.12 -lpthread`.
- `son.py` calcule les musiques. `prep.py nom lat lon [mer]`, puis `bat.py nom` (6 min la première fois). Texte et caméra dans `lieux.json`. `pl.py nom 22` = planche rapide. `film.py nom` = rendu final, environ 3 s par image, soit 20 à 30 min : un seul rendu à la fois.
- `env` dans lieux.json : ROCHE = rayon (m) où les parois sont de la roche, FEN=0 = pas de fenêtres, MER = niveau de la mer recréée.
- Fin intégrée à l'image qui tourne : « Lien sur ma chaîne ». Envoi : `drone/poster.js`.
- Phare ou tour ronde : le relief laser seul donne une forme « fondue ». Mettre un profil `tour.txt` (centre, puis rayon, altitude, matière) dans `d/nom/`, relevé sur le laser, et aplatir le relief dessous (modèle : `tour-cordouan.txt`).

## Ajouts du 29/12/2026
- Ordre conseillé : `prep.py`, `bat.py`, puis selon le lieu `falaise.py nom 7 [26]` (vraie roche ; le dernier chiffre marque comme rocher ce qui dépasse le sol de plus de 26 m, pour les surplombs) et `murs.py nom` (remparts de la BD TOPO). Relancer `bat.py` efface ces marques. Lancer `prep.py` en arrière-plan : il peut bloquer plusieurs minutes.
- `une.py nom image [VAR=val]` = une image nette en 10 s : à regarder avant tout rendu final.
- `env` : FET = nombre d'étages de fenêtres au plus, DENS = part de murs sans fenêtre (0,55 à 0,6 pour les vieilles pierres).
- Compter environ 5 s par image, soit 35 min par film. Pour enchaîner deux films, attendre le fichier `film.mp4` (un `pgrep` sur le nom se trouve lui-même).
- `carcassonne` et `rocamadour` utilisent le même `t.cpp` (le binaire `t2` de lieux.json = le même programme compilé).
- Lieux déjà faits : voir `drone.json`. Idées : Minerve, Sisteron, Peyrepertuse, Aigues-Mortes, Crussol (histoires à vérifier).

## Ajouts du 30/12/2026
- Île ou côte : après `prep.py nom lat lon mer` et `bat.py`, lancer `mer.py nom 1.9` puis `falaise.py nom 5`, avec MER=0.5 dans `env`. Sans `mer.py`, l'eau mesurée par le laser perce la mer recréée en éclats sombres. Garder une copie de `alt.bin` avant.
- Tour ronde en pierre dorée : matière 8 dans `tour.txt` (assises et meurtrières), et `tour2.txt` (matière 7) pour une tourelle posée à côté de l'axe. Modèles : `tour-constance.txt`, `tour2-constance.txt`. Aplatir le relief laser sous la tour.
- `mur` dans lieux.json = couleur des murs (0,56 0,50 0,40 = pierre du Midi).
- Faits : l'île d'If (rhinocéros de 1516), tour de Constance (Marie Durand).
- Idées restantes : Minerve (siège de 1210), Sisteron, Peyrepertuse, Crussol, fort Boyard. Prochaine sortie libre : 10/01 à 18 h.

## Ajouts du 31/12/2026
- Lac : après `prep.py` et `bat.py`, lancer `lac.py nom 6`, puis mettre dans `env` MER = niveau affiché (+0,7 environ) et LAC = rayon affiché : l'eau animée n'est recréée que dans ce rayon. Sans cela, le laser laisse des facettes et des lignes noires sur l'eau.
- Dézoom utile sur un grand lac : d1 = 1150, d2 = 700. Compter 6 à 8 s par image à deux cœurs.
- Studio : le bouton « Changer de compte » n'ouvre plus rien dans le navigateur intégré. Ouvrir directement youtube.com/channel_switcher?next=(adresse Studio encodée), puis choisir la chaîne.
- Faits : lac Pavin (16), Mont-Saint-Michel (17). Prochaine sortie libre : 12/01 à 18 h.
- Sous-titres sur deux lignes : `film.py` les équilibre (plus de mot seul). `retouche.py nom` recalcule seulement ces passages dans un film déjà rendu (`film2.mp4`).

## Ajouts du 01/01/2027
- Faits : Château-Gaillard (18, 12/01), pic de Bugarach (19, 13/01). Prochaine sortie libre : 14/01 à 18 h.
- Château en ruine : `falaise.py nom 7`, FEN=0, `mur` clair, d1 = 300, d2 = 165, et `z` pris au pied du donjon.
- Montagne : `falaise.py nom 9`, d1 = 1500, d2 = 950, el = 20. Centrer les données sur la face filmée, pas sur le milieu du massif : hors du carré de 900 m, le relief est flou.
- Ne pas lancer de planche pendant un rendu final : il passe de 30 à 38 min.
- poster.js marche aussi depuis la page Contenus (les titres y sont visibles, donc le contrôle des doublons est plus sûr).
- Idées restantes : Minerve (siège de 1210), Sisteron, Peyrepertuse, Crussol, fort Boyard.
