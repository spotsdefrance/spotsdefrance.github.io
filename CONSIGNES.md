# Atelier de « Gus et sa chaussette »

Branche de travail de la chaîne YouTube @Gusetsachaussette (id UCIC3TkDZe5_-bTB8pHOJTew). Elle ne touche pas au site.

- `videos/NN.mp4` : vidéos prêtes. `file.json` : titre, description, statut (`à publier` / `publiée`), youtube_id, date, vues.
- `kit/` : moteur de dessin et voix. À copier dans un dossier de travail puis :
  `pip install --break-system-packages kokoro-onnx soundfile cairocffi opencv-python-headless` ; télécharger dans ce dossier `kokoro-v1.0.onnx` et `voices-v1.0.bin` depuis https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ ; `mkdir -p voix out teas final`.

## Fabriquer un épisode n
1. Ajouter n dans `scenarios.json` (titre, lecon, voix : 60 à 75 mots, phrases courtes, accroche étrange, retournement, leçon).
2. `python3 voix.py n` (note le nombre de phrases ; corriger un mot lu en anglais avec DIRE).
3. Écrire `def en(E)` dans `scenes.py` (lire 3 ou 4 scènes existantes comme modèles : e6, e12, e21, e31). `T(i)` = début de la phrase i, `T(i,.5)` = son milieu, `F` = fin de la voix ; `E.build([(temps, pose, vitesse x, vitesse y, sens)], [(temps, hauteur)])`, `E.mood` (hauteur de la chaussette), `E.eyes`, `E.fx`, `E.back` (derrière Gus), `E.front` (devant), `E.gq`, `E.zoom`.
4. `python3 moteur.py p n 10 .19` dessine `planche.png` : la regarder et corriger. Puis `python3 moteur.py n` (20 s) écrit dans `out/`.
5. `teaser.json` : ajouter la phrase d'aperçu de l'épisode n+1 (`"n+1": ["Gus …", numéro de phrase à montrer]`), puis `python3 teaser.py n` : ajoute « La prochaine fois… » et « La suite sur mon compte », résultat dans `final/`. L'épisode n+1 doit donc déjà avoir sa voix et sa scène.

## Règles de la série
Gus : bonhomme bâton, une seule chaussette orange au pied droit, reste au centre, le décor bouge. Il ne parle pas (bulles des autres et du décor possibles). Une chaussette orange cachée dans chaque décor. Chute drôle après la leçon. Chaque épisode a une vraie idée et un décor différents : jamais deux fois la même leçon ni une vidéo de remplissage. Aucun personnage, marque, musique ou texte connu. Les 32 premiers épisodes n'ont pas d'aperçu (choix d'Eliott) ; tous les suivants en ont un.
