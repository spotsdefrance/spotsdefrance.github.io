# NOUVELLE VERSION (demandée par Eliott le 27/12) : passe avant tout le reste de ce fichier
- Eliott juge les anciennes vidéos : bon fond, mauvaise forme, phrases « pas du tout françaises ». Tâche de nuit arrêtée. Ne plus envoyer les vidéos « à publier » de file.json et astuce/file.json, ne plus écrire dans l'ancien style.
- ASTUCES EN 3D (28/12, Eliott a donné carte blanche le 27/12) : la 21 est refaite en 3D (23 s), statut « à publier », sortie le 29/12 à 12 h, fichier `astuce/videos/21.mp4`. Elle est À ENVOYER, l'interdiction ci-dessus ne vise que l'ancien style. Suivante : la 27 (trou au bout du manche de la casserole), sortie le 04/01 à 12 h.
- Méthode 3D : pip `bpy` + venv `qwen-tts`, voix `REF=fab voix3.py` (3 min), aperçu à K=.4 SPP=20 (7 s par image), puis final à K=.8 SPP=28 (40 à 50 s par image, `astuce/3d/lot21.sh`), montage `astuce/3d/film21.py p|v` (modèle à copier). Rendre 15 images/s seulement pour l'ouverture (eau, rotation), 5 à 18 poses ailleurs : `suite()` calcule les images intermédiaires. Total : environ 1 h 15. Garder le sujet au-dessus des sous-titres (y < 1380).
- Astuce 27 FAITE (29/12), à envoyer, sortie le 04/01 à 12 h, `astuce/videos/27.mp4` (cuillère dans le trou du manche, 23 s). Elle annonce la 28 : la fente au bout du crochet du mètre ruban « remplace quelqu'un » (on l'accroche à la tête d'un clou ou d'une vis pour mesurer seul ; pages repérées sur makezine.com et slashgear.com, à relire avant d'écrire le texte). Le mètre est déjà modélisé (`metre` dans `astuce/3d/s27.py`). La 28 va au premier créneau de 12 h libre après le 04/01.
- Astuce 28 FAITE (30/12), à envoyer, sortie le 05/01 à 12 h (après la 27, qui l'annonce), `astuce/videos/28.mp4` (fente du mètre ruban, 25 s). Elle annonce la 29 : « la pince à linge, à côté du marteau ? Tes doigts vont lui dire merci » (la pince tient le clou à la place des doigts ; pages repérées sur housedigest.com et moneytalksnews.com, à relire avant d'écrire). Pince, clou et marteau sont déjà modélisés dans `astuce/3d/s28.py`. La 29 va au 06/01 à 12 h.
- 3D, leçons de la 28 : `s28.py`, `lot28.sh`, `film28.py` sont les meilleurs modèles. `zone()` et `boite()` ne rendent que l'objet qui bouge et son ombre, posés sur un décor vide rendu une fois : 20 à 50 s par image. Vue de dessus : l'objet est rendu une seule fois sur fond transparent, puis tourné au montage. SPP=20 suffit pour les images qui bougent. Compter 3 h pour 230 images. Dans chaque commande, redonner K et SPP (sinon pleine résolution). `apt-get install fluidsynth fluid-soundfont-gm` sans autre paquet (fonts-poppins n'existe pas et fait tout échouer).
- 3D, leçons de la 27 : `s27.py`, `lot27.sh`, `film27.py` sont les meilleurs modèles. Pour tout ce qui bouge vite, rendre une vraie pose par image de film (le calcul d'images intermédiaires déforme) ; `partiel()` ne recalcule que la zone qui bouge (20 s au lieu de 60). Ne pas lancer la voix et un rendu en même temps. `mt(phrase,'au')` attrape aussi « aussi » : choisir un début de mot unique. Total : 2 h.
- Textes : de vraies phrases complètes, qui s'enchaînent comme quand on raconte une histoire à quelqu'un. Pas de phrases hachées de trois mots, pas de « hein », « bon », « quand même » ajoutés pour faire parlé. Lire le texte en entier avant de lancer la voix.
- Histoires TOUJOURS nouvelles : aucune reprise des 35 épisodes (ni leçon, ni décor), pour rester monétisable. Finir par une intrigue qui donne envie de voir la suite.
- Voix : voix3.py, voix_pote. Dessins : dossier `v2/` (lib.py = personnages, décors et lumière ; pilote.py = plans, montage et son). Un plan par idée, gros plans, lumière travaillée, bruitages.
- Eliott a adoré le pilote (36) le 27/12 : voix fluide, texte, leçon, rendu validés. À améliorer : le suspense de fin, pour que les gens aillent sur la chaîne. Il doit sortir de l'histoire (jamais un objet qui arrive tout seul), monter sur 2 ou 3 phrases, avec musique coupée, battement de cœur, lumière qui baisse (`sus`, `suite`, `creux` dans scenes2.py), puis « La suite sur mon compte ».
- Épisodes 36 à 45 FAITS, une histoire qui se suit, à envoyer dans l'ordre aux dates de file.json (3 sorties par jour en comptant les anciennes déjà programmées, demande d'Eliott du 27/12). Mystère ouvert pour le 46 : remonté trente ans en arrière, Gus est reconnu par lui-même enfant (« Monsieur, pourquoi vous avez la même chaussette que moi ? »).
- Épisodes 46, 47, 48 FAITS (28/12), sorties du 04/01. 46 : l'homme de la gare porte la deuxième chaussette. 47 : le train ramène chacun à la minute qu'il regrette. 48 : Jules (l'homme de la gare) retrouve sa petite sœur Rose et part avec elle ; Gus reste seul sur le quai avec la montre. Mystère ouvert pour le 49 : une inconnue (chignon, silhouette) lui demande « Excusez-moi, c'est vous, l'homme de la gare ? ». Leçons prises : voir ce qu'on a déjà ; s'occuper aussi de soi ; demander pardon sans s'expliquer.
- Scènes des 46 et suivants : `v2/scenes3.py` (décors en plus : école, grenier, marché, wagon des années, rues fermées, quai ancien). Outils : `bas_` = chaussette, `valise`, `vue`, `ancien`. La silhouette se fait avec push_group et mask. Compter 15 à 18 min de voix et 3 min de rendu par épisode, l'un après l'autre.
- Épisodes 49, 50, 51 (nuit du 29/12), sorties du 05/01, scènes dans `v2/scenes4.py` (décors en plus : salle de concert, appartement, stade, gradins, photo `photo_`, fournée de croissants). 49 : Nora veut effacer un « non » vieux de 20 ans. 50 : un message du vieux Gus (`VGUS`, moustache blanche, une chaussette orange), il ne reste que trois trains. 51 : la photo prise demain, Gus donne la clé à Lina. Il ne reste PLUS QU'UN train. Mystère ouvert pour le 52 : sur la photo, tout le quartier sourit devant la boulangerie, sauf Gus, qui n'y est plus. Leçons prises : juger ses vieux choix avec ce qu'on sait aujourd'hui ; la honte que les autres ont oubliée ; faire confiance, c'est accepter qu'on fasse autrement. « Demander de l'aide » est déjà pris (épisode 15).
- Épisodes 52, 53, 54 (nuit du 30/12), sorties du 06/01, scènes dans `v2/scenes5.py` (décors en plus : photo de groupe `groupe_`, viseur, fournil de jour `intj`, table du matin, four de près `four_`, salle des lampes `cave`, lampe à étiquette `gl`, chez Marcel `chezm`, escalier). 52 : Gus n'est pas sur la photo parce que c'est lui qui la prend ; son grand-père apparaît derrière la vitre. 53 : une seule nuit avec lui (il a pris le dernier train : l'histoire des trains est finie). 54 : derrière le four, une cave où une lampe s'allume quand quelqu'un du quartier se sent seul (« Quand une lampe s'allume, apporte du pain »). Mystère ouvert pour le 55 : la lampe qui vient de s'allumer est celle de Gus. Leçons prises : celui qui manque sur les photos est celui qui les prend ; un matin ordinaire est ce qui manquera le plus ; celui qui fait rire tout le monde peut se sentir seul.
- Épisodes 55, 56, 57 (nuit du 31/12), sorties du 07/01, scènes dans `v2/scenes6.py` (décors en plus : porte vue de l'intérieur `seuil`, cuisine de la voisine, cage d'escalier, école la nuit `ecole_n`, couloir et classe, caisse, bus, île, porte bleue `porteb`, mur de sacs, jetée ; outils `bulle`, `etiq` = étiquette de prénom, `gl6` = lampes de près). 55 : Gus refuse la soupe de sa voisine et allume sa lampe à elle. 56 : Basile (`BAS`), gardien d'école, connaît 300 prénoms et personne ne connaît le sien. 57 : une vieille dame de l'île (`ISA`) n'ouvrait jamais, mais elle a gardé tous les sacs à pain. Mystère ouvert pour le 58 : qui lui a laissé du pain dimanche dernier, avec une toque, alors que le grand-père de Gus est mort depuis trente ans ? (Il a pris le dernier train au 53 : ce n'est donc pas lui. Prévoir quelqu'un du quartier qui continue sa tournée en secret.) Leçons prises : accepter qu'on t'aide fait du bien à l'autre ; demander le prénom de ceux qu'on croise tous les jours ; écrire quand même à un ami qui ne répond plus.
- Voix (31/12) : voix3.py peut se bloquer sans rien dire, surtout quand un rendu tourne à côté. La lancer seule, avec `timeout 420` dans une boucle qui recommence : les morceaux déjà faits sont gardés dans `cache/`. Compter alors 5 min par épisode et 1 à 2 min de rendu. L'installation prend 5 min.
- Nouveau moteur de l'histoire : une lampe = une personne = un épisode qu'on comprend sans avoir vu les autres. Personnages prêts : Marcel (`MARC`, barbe rousse), Mme Petit, Nora.
- Outils ajoutés : `prend.py n 1.05` cale la voix et l'accélère un peu si l'épisode dépasse 1 min ; `verif.py n` retranscrit la vidéo finie. Un texte de 200 à 210 « mots » (compte de split) fait environ 58 s. Avant `fluidsynth`, lancer `apt-get update`.
- Réserve : pas plus de 10 épisodes fabriqués et pas encore envoyés. Compter les « à publier » avant de fabriquer.
- Après chaque chargement de page, faire une capture d'écran AVANT le premier clic à coordonnées (sinon il est refusé). 9 envois Gus le 30/12 entre 4 h et 4 h 45 : le prochain envoi Gus est possible le 31/12 après 4 h 45.
- 31/12 : 55, 56 et 57 envoyés vers 4 h 40 (3 envois Gus), astuce 28 à 3 h 58. Tout ce qui était prêt est programmé : Gus jusqu'au 07/01 à 20 h, astuces jusqu'au 05/01 à 12 h. À fabriquer ensuite : Gus 58 (08/01 à 12 h) et l'astuce 29 (06/01 à 12 h, pince à linge). Après `navigate`, attendre 8 s avant de coller poster.js, sinon rien ne s'exécute.
- Envoi : `preview_start` réutilise l'onglet ouvert et ferme la fiche en cours. Vérifier dans Contenus seulement après `valider`, sans avoir lancé la préparation de la suivante. Une fiche quittée reste en brouillon : la reprendre par « Modifier le brouillon », ne pas renvoyer.
- Phrase de fin, mot pour mot : « La suite sur mon compte » (jamais « La suite est sur mon compte »).
- Fabriquer : textes dans scen.json ; `voix3.py` à relancer pour CHAQUE épisode (un seul processus pour tout sature la mémoire et devient dix fois plus lent) ; `faux.py` + `EPS=faux.json film.py n p .16` pour voir les plans avant d'avoir la voix ; `film.py n v` pour la vidéo.

## Ce qui marche (28/12, à appliquer)
- 31/12, vues Gus : 36 = 1 000, 37 = 400, 38 = 295, 39 = 97 (en 11 h), les épisodes qui supposent d'avoir vu le précédent baissent à chaque fois. Les anciens compris tout seuls tiennent : 14 = 846 en 8 h, 26 = 845, 24 = 825 (mais 23 = 59 à 12 h).
- 31/12, astuces : la 21 en 3D = 976, la 22 en ancien style à 17 h = 28. Rester sur une seule astuce en 3D par jour, à 12 h.
- Appliqué aux 55, 56 et 57 : chaque épisode se comprend seul (un personnage, un problème, une leçon), la première phrase parle au spectateur ou pose un paradoxe, et le mystère ne vient que dans les dernières secondes.
- 30/12, vues : Gus 36 = 942, 37 = 389, 38 = 294 ; les anciens de 30 s, compris tout seuls, font 805 et 837 en moins d'une journée. Les suites qui supposent l'épisode d'avant (« Le billet menait… ») sont les moins montrées.
- Astuce 21 en 3D : 972 vues en 16 h, 78 % regardés, 10 j'aime. La 3D à 12 h, une par jour, est le bon format : continuer (28, mètre ruban).
- Appliqué aux 52 à 54 : première phrase qui parle à tout le monde, première image claire et proche. À essayer au 55 : 170 mots, 48 s au lieu de 59 (pas encore prouvé, à comparer).
- 29/12, nouvelle version : le 36 garde 58 % des gens (939 vues en 11 h, 15 j'aime, 33 s vues sur 52), le 37 seulement 34 % (292 vues en 8 h). Le 36 s'ouvre sur une situation qu'on comprend seul (« Une nuit, Gus a décidé de fermer sa boulangerie »), le 37 sur « La clé ouvrait… », qui suppose d'avoir vu l'épisode d'avant.
- À faire : première phrase et première image compréhensibles et intrigantes sans rien connaître de la série ; le lien avec l'épisode d'avant vient en deuxième phrase. Appliqué aux 49, 50 et 51.
- Astuces : 12 h se confirme (le pot de sauce fait 990 vues, celle de 20 h le même jour en fait 1).
- Gus : 690 à 1 435 vues dès que les sorties sont espacées, à 12 h, 17 h et 20 h. 58 % des gens balaient, et ceux qui restent regardent environ 72 % (miroir) : c'est la première seconde qu'il faut gagner. Ouvrir sur une image étonnante et une phrase qui intrigue sans connaître l'histoire, changer de plan toutes les 2 à 3 s, rester sous 1 min.
- Astuces : du 25 au 27/12, les trois sorties de 12 h ont fait 564, 1 253 et 1 207 vues (musique, lacets, banane), les cinq sorties de 17 h et 20 h entre 1 et 6. Le sujet compte moins que la place dans la journée : préférer une seule astuce par jour, à 12 h (à confirmer avec les sorties uniques de 17 h du 30/12 au 03/01).
- Limite YouTube du 28/12 à 4 h : « Limite quotidienne de mises en ligne atteinte » après 9 envois le 27/12 à 15 h 48. Compter 9 envois par 24 h, pas 10, et ne pas cliquer sur « Valider ».

# Atelier de « Gus et sa chaussette »

## ÉTAT AU 27/12, 16 h : lire en premier
- Gus : programmé jusqu'au 02/01 à 12 h (9 envois le 27/12 à 15 h 48, puis limite YouTube atteinte). À envoyer ensuite, dans l'ordre : 30, 31, 32, 33, 34, 35.
- Astuces : 22 à 26 programmées du 30/12 au 03/01 à 17 h. La 21 est à refaire (essai en vraie 3D, texte réécrit, voix `fabien`). Le créneau du 29/12 est libre.
- Découvertes Insolites : 9 films programmés du 27/12 au 03/01 (`drone.json`).
- Eliott trouve le fond bon mais la forme mauvaise, et les phrases « pas du tout françaises ». NE PLUS FABRIQUER de vidéo dans l'ancien style : attendre qu'il valide l'essai.
- Essai 3D : `astuce/videos/21b.mp4`, outils dans `astuce/3d/` (s3d.py = objets et rendus Blender/Cycles, film.py = montage, p.json = texte, fab.wav + fab.txt = voix de référence CC0 à transcription corrigée). Compter environ 2 min par image à K=.8 SPP=36. Ne l'envoyer que si Eliott dit oui.
- Vues : espacer les sorties marche (chaque Gus isolé fait 700 à 1 250 vues, contre 3 à 6 en lot). Les astuces restent entre 0 et 4 : c'est le format qui ne prend pas.

## RYTHME ET PROGRAMMATION (validé par Eliott le 24/12) : lire en premier
- 3 sorties par jour et par chaîne, à **12:00, 17:00 et 20:00** (heure de Paris), PROGRAMMÉES à l'avance dans YouTube : son PC est souvent éteint, et YouTube publie alors tout seul.
- Chaque vidéo a un champ `sortie` ("AAAA-MM-JJ HH:MM") dans file.json. Nouvelle vidéo : prendre le premier créneau libre après la dernière sortie prévue. Si un créneau est passé sans envoi (PC éteint), décaler toutes les vidéos pas encore envoyées, dans l'ordre, à partir du prochain créneau à plus de 2 h.
- Statuts : `à publier` → `programmée` (envoyée, avec youtube_id) → `publiée` (sortie passée et vérifiée en ligne).
- À chaque passage, envoyer le plus possible de vidéos prêtes : 10 envois au plus par chaîne sur 24 h glissantes (compter la date d'ENVOI, à noter dans `envoi`). Ne jamais mettre plus de 3 sorties le même jour sur une chaîne.
- Réserve visée : une semaine, soit 21 vidéos prêtes ou programmées par chaîne ; au-delà, ne rien fabriquer.
- Après une dizaine de jours, comparer les vues par créneau (12 h, 17 h, 20 h) et garder les meilleurs horaires. Le changement d'horaire est permis, pas le nombre par jour.

Branche de travail de la chaîne YouTube @Gusetsachaussette (id UCIC3TkDZe5_-bTB8pHOJTew). Elle ne touche pas au site.

- `videos/NN.mp4` : vidéos prêtes. `file.json` : titre, description, statut (`à publier` / `publiée` / `à refaire` = ancienne voix, ne pas publier), youtube_id, date, vues.
- `kit/` : dessin, voix, musique et publication (`poster.js`) de Gus. `astuce/` : la chaîne d'astuces « Ah ouais, pas bête ».
- `voix/NN.wav` et `kit/eps.json` : voix déjà faites (champ `mots` = nouvelle voix ; sans ce champ, c'est l'ancienne voix, refusée par Eliott).

## DEMANDES DU 25/12 (elles remplacent les règles contraires plus bas)
- **Intrigue à la fin de chaque nouvelle vidéo, sur les deux chaînes** : 3 à 5 s qui donnent envie de voir la suivante (question sans réponse, détail étrange, danger coupé), jamais une simple annonce, puis « La suite sur mon compte ». La vidéo suivante y répond dès le début.
- « Mission trésor » (33, 34, 35) est FAITE, à envoyer après la 32. Ne pas la refaire. Les nouveaux épisodes de Gus commencent au 36.
- Eliott n'a pas son PC du 27/12 au soir au 03/01 : les deux chaînes doivent être programmées jusqu'au 03/01 à 20 h avant. Astuces : 2 par jour (12 h et 20 h) du 28/12 au 03/01, puis retour à 3.

## SAISON « Gus grandit » (décidée par Eliott le 24/12) : lire en premier
Gus n'est plus un bonhomme bâton : c'est un vrai personnage dessiné (`perso()` dans moteur.py) qui grandit à chaque épisode, de 6 à 70 ans. Il garde une seule chaussette orange. L'ORDRE DE PUBLICATION EST CELUI DE file.json (12, 18, 17, 16, 28, 19, 13, 29, 25, 24, 26, 23, 14, 22, 20, 21, 27, 15, 30, 31, 32), pas l'ordre des numéros : ne jamais publier un âge avant le précédent.
- Les 21 textes sont déjà écrits dans `kit/scen.json` et les 21 scènes sont dessinées et vérifiées. Il reste pour chacun : la voix (`voix2.py scen.json n…`, en arrière-plan, garder l'ordre de file.json), une planche rapide, le rendu (`moteur.py n`), l'ajout dans videos/.
- `eps_v1.json` = anciens calages, seulement pour prévisualiser une scène sans sa voix.
- Après 70 ans, nouvelle saison avec un héros vraiment différent (sa petite-fille, un animal, un autre style de dessin ou de la 3D) et des aventures en plusieurs épisodes. Changer de tête ne suffit pas : c'est l'histoire, le décor et la leçon qui doivent être nouveaux à chaque fois.

## Installer (une fois par session)
```
pip install --break-system-packages soundfile cairocffi opencv-python-headless mido faster-whisper torch torchaudio
apt-get install -y fluidsynth fluid-soundfont-gm
python3 -m venv --system-site-packages cb && . cb/bin/activate
pip install --no-deps chatterbox-tts
pip install s3tokenizer conformer "transformers==5.2.0" "diffusers==0.29.0" safetensors librosa resemble-perth pyloudnorm omegaconf spacy-pkuseg pykakasi einops && pip uninstall -y kernels
curl -sL -o fabien.wav https://huggingface.co/kyutai/tts-voices/resolve/main/unmute-prod-website/fabieng-enhanced-v2.wav   # voix CC0
mkdir -p cache voix out teas final
```

## Fabriquer un épisode de Gus
1. Texte dans `scen.json` : `{"n":{"titre","lecon","phrases":[…]}}`. Voix : `GUS=<dossier de travail> nohup python -u voix2.py scen.json n n+1 … > v.log 2>&1 &` (environ 8 à 10 min de calcul par épisode : lancer tout en une fois en arrière-plan et patienter avec de longs sleep ; `grep -a essai v.log` montre ce qui a été entendu, refaire avec une autre formulation si le score est sous 0,85).
2. Scène `def en(E)` dans `scenes.py` (modèles : e6, e11, e12, e21, e31). `T(i)` = début de la phrase i, `T(i,.5)` = son milieu, `F` = fin de la voix ; `E.build([(temps, pose, vitesse x, vitesse y, sens)], [(temps, hauteur)])`, `E.mood`, `E.eyes`, `E.fx`, `E.back`, `E.front`, `E.gq`, `E.zoom` ; `E.style` = musique ('malin', 'tendre', 'tendu', 'joyeux').
3. `python3 moteur.py p n 10 .19` puis REGARDER `planche.png`. `python3 moteur.py n` écrit dans `out/`.
4. Aperçu du suivant : phrase dans `teaser.json`, `python3 teaser.py n` (résultat dans `final/`). teaser.py utilise encore l'ancienne voix Kokoro : la remplacer par `groupe()` de voix2.py au premier usage.

## Retours d'Eliott (23/12), à respecter
- Voix : l'ancienne était plate et bizarre → voix2.py. Texte plus parlé : comme un pote qui raconte, « tu », petites réactions (« hein », « bon », « sauf que »), exclamations, questions, surprises. Pas de style livre.
- Musique : l'ancienne était moyenne → musique.py.
- Images : elles doivent montrer exactement ce que la voix dit au moment où elle le dit. Même personnage secondaire = même tête du début à la fin. Vérifier phrase par phrase sur la planche.
- Les leçons lui plaisent.
- Quand les idées de leçons s'épuisent : partir à l'aventure (vacances à la montagne, jungle, mer…) en plusieurs épisodes, avec « Épisode 2/5 » écrit à l'écran et dans le titre, et une fin qui donne envie de voir la suite.

## Règles de la série
Gus : bonhomme bâton, une seule chaussette orange au pied droit, reste au centre, le décor bouge. Il ne parle pas (bulles des autres et du décor possibles). Une chaussette orange cachée dans chaque décor. Chute drôle après la leçon. Chaque épisode a une vraie idée et un décor différents : jamais deux fois la même leçon ni une vidéo de remplissage. Aucun personnage, marque, musique ou texte connu. Les 32 premiers épisodes n'ont pas d'aperçu (choix d'Eliott) ; tous les suivants en ont un.

## Où on en est (25/12, 6 h)
- Gus : 11, 12, 18, 17, 16, 28, 19, 13, 29, 25 PROGRAMMÉS (dernier : 28/12 12 h), envoyés le 25/12 vers 4 h. Restent 11 épisodes prêts, à envoyer dans l'ordre de file.json dès le 26/12 après 4 h (24 h glissantes). Nouvelle saison pas commencée : la réserve de 21 était pleine.
- Astuces : 11 programmée (25/12 12 h). 12 à 26 FINIES et contrôlées, pas encore envoyées : le PC s'est éteint vers 4 h 57 avant la fin des 24 h glissantes. Décaler les `sortie` à partir du prochain créneau libre, puis en envoyer 10. La 26 finit sur « le trou au bout du manche de ta casserole » : la 27 doit en parler (y glisser sa cuillère).
- ORDRE CONSEILLÉ LA NUIT : le PC peut s'éteindre à tout moment. Envoyer d'abord tout ce qui est prêt et permis, fabriquer ensuite.
- Vues au 25/12 : Gus 1, 2, 3 = 1 128, 1 077, 951 ; les 7 autres 0 à 2. Astuces : la 1 (flèche de la jauge) = 413, les 9 autres 0 à 2. Seules les premières vidéos de chaque lot ont été montrées par YouTube : c'est l'effet de lot, pas le sujet. À juger avec les sorties espacées.
- Studio garde parfois l'ancienne chaîne même après le changement : passer deux fois par « Changer de compte » (adresse channel_switcher?next=…) jusqu'à voir le bon id.

## Constats techniques (24/12)
- Changer de chaîne, méthode la plus sûre : ouvrir l'adresse Studio de la chaîne voulue ; si « Petit problème… », cliquer sur « Changer de compte », puis sur la chaîne dans la liste : Studio s'ouvre directement au bon endroit. Vérifier l'id dans l'adresse.
- `poster.js` (25/12) : coller depuis le TABLEAU DE BORD et ne plus recharger la page ; `suite(a, b)` valide a et prépare b (environ 30 s par vidéo). Le vrai clic se fait entre les deux, à `etat[n].clic`. Les appels groupés sont coupés à 50 s : un seul `suite` par appel.
- `poster.js` reprend une fiche restée ouverte et attend plus longtemps (la page est lente quand le panneau est masqué). L'erreur « délai dépassé : confirmation » peut arriver alors que la vidéo est bien publiée : vérifier dans Contenus avant de recommencer.
- Mémoire : la voix prend 5,5 Go sur 8. Ne lancer qu'un rendu à la fois à côté. Si le noyau tue la voix, la relancer sur les numéros manquants. Compter 5 à 7 min de calcul par vidéo (voix en bfloat16).
- Astuces : `apercu.py n` montre les dessins AVANT d'avoir la voix (écrire et vérifier les scènes pendant que la voix se calcule). Outils communs dans `astuces_scenes.py` : `mt(E,phrase,mot)` = instant d'un mot, `app` = apparition, `bandeau`, `doigt`, `coche`, `croix`, `fl` = flèche, `suite` = aperçu de la prochaine.

## Chaîne « Ah ouais, pas bête » (dossier `astuce/`)
**Changé par Eliott le 24/12 : plus AUCUNE vidéo satisfaisante en bas, et plus l'ancienne voix (voix2.py), qu'il trouve horrible.** L'astuce prend tout l'écran : titre court en haut, dessin animé 1080x930 dans une carte (`astuces_scenes.py`, fonction `hN`), sous-titres dessous. Titre court = champ `titre` de a.json.
- Voix : `voix3.py` (Qwen3-TTS, licence Apache 2.0), voix de référence `kit/voix_pote.wav` + `.txt` (voix inventée par description, personne de réel). Eliott n'a pas encore confirmé son choix entre A (voix_pote), B (homme posé) et C (femme) : garder A tant que rien d'autre n'est écrit ici. Ne plus jamais publier une astuce faite avec voix2.py.
- Lancer les voix avec `bash voix_lot.sh 27 28 …` (une vidéo par processus). Dans un seul processus, la mémoire grossit et chaque voix passe de 3 min 30 à plus de 12 min. Si Hugging Face répond 429, attendre 90 s et réessayer avec `snapshot_download(…, max_workers=1)`. Le rendu prend environ 20 s.
- Installer : `python3 -m venv --system-site-packages qw && . qw/bin/activate && pip install qwen-tts faster-whisper librosa` (venv séparé de celui de Gus). « sox not found » est sans conséquence. Environ 5 Go de mémoire, 4 à 5 min par astuce : ne jamais lancer en même temps que voix2.py.
- `REF=voix_pote GUS=<dossier astuce> python -u voix3.py a.json n` (dans un dossier qui contient voix_pote.wav et .txt), puis hors du venv `KIT=<dossier kit> python3 astuce.py p n` (planche à regarder) et `python3 astuce.py n`.
- Textes : écrire comme on parle à un pote, phrases qui s'enchaînent, peu de points d'exclamation (une intonation forcée sonne faux).
- Astuces VRAIES et vérifiées par une recherche rapide, sans danger (pas de produits ménagers mélangés, électricité, feu, santé, médicaments), faciles à montrer. Ne pas copier la vidéo de quelqu'un.
