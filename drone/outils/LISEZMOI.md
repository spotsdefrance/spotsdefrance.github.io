# Fabriquer un film « vu de l'espace » (28/12/2026)
- Installer : pip `kokoro-onnx soundfile opencv-python-headless` ; polices Archivo et Besley (google/fonts) dans `/home/claude/shorts/` ; Kokoro v1.0 (`kokoro.onnx`, `voices.bin`) dans `/home/claude/voix/` ; Embree 4.3.3 depuis les versions GitHub.
- Compiler SANS `-ffast-math` (sinon la Terre vue de haut devient blanche) : `g++ -O3 -march=native -w -I embree/include -o t t.cpp -L embree/lib -Wl,-rpath,... -lembree4 -l:libtbb.so.12 -lpthread`.
- `son.py` calcule les musiques. `prep.py nom lat lon [mer]`, puis `bat.py nom` (6 min la première fois). Texte et caméra dans `lieux.json`. `pl.py nom 22` = planche rapide. `film.py nom` = rendu final, environ 3 s par image, soit 20 à 30 min : un seul rendu à la fois.
- `env` dans lieux.json : ROCHE = rayon (m) où les parois sont de la roche, FEN=0 = pas de fenêtres, MER = niveau de la mer recréée.
- Fin intégrée à l'image qui tourne : « Lien sur ma chaîne ». Envoi : `drone/poster.js`.
- Phare ou tour ronde : le relief laser seul donne une forme « fondue ». Mettre un profil `tour.txt` (centre, puis rayon, altitude, matière) dans `d/nom/`, relevé sur le laser, et aplatir le relief dessous (modèle : `tour-cordouan.txt`).
