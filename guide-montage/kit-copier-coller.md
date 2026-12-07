# Le kit copier-coller

*Montage express avec Claude · Breyn Digital · Version 1 · décembre 2026*

Toutes les phrases de **Montage express avec Claude**, rangées selon ce que tu veux faire, plus des bonus réservés au kit.

**Comment l'utiliser**
- Repère ta situation dans le sommaire, copie la phrase avec le bouton de copie du bloc, colle-la dans Claude.
- Remplace tout ce qui est entre crochets [ ] par ton propre cas, puis supprime les crochets.
- Sur Notion : clique sur « Dupliquer » en haut à droite pour avoir le kit dans ton propre espace et y ajouter tes phrases.

**Mises à jour gratuites** : quand le kit s'enrichit (nouveaux effets, nouvelles ambiances), tu reçois la nouvelle version sans rien payer de plus.

*Licence personnelle, non transférable : revente, partage et duplication interdits (détails dans « Ta licence », en fin de kit). Kit indépendant, édité par Breyn Digital, non affilié à Anthropic ni à TikTok.*

## Sommaire

- **1.** Je prépare mon espace de montage (3)
- **2.** Je monte une vidéo (6)
- **3.** Je veux un effet précis (26)
- **4.** Je crée un carrousel 3D (7)
- **5.** Je corrige un montage (9)
- **6.** Je m'inspire d'une vidéo (2)
- **Bonus 1.** Les fiches d'ambiance (5)
- **Bonus 2.** Les hooks par thème (26)

---

# 1. Je prépare mon espace de montage

*À faire au début, puis à enrichir au fil des vidéos.*

### Le mode d'emploi de ton monteur

À coller dans les instructions de ton projet « Montage TikTok ». · guide p. 8

```text
MODE D'EMPLOI · MONTAGE TIKTOK
Rôle : tu montes mes vidéos TikTok verticales. Je t'envoie des fichiers bruts, tu me rends une vidéo terminée à télécharger. Explique-moi les choses simplement, sans jargon.

TA BOÎTE À OUTILS
• Découpe, son, assemblage et export : FFmpeg, avec Python si besoin.
• Transcription : un modèle de type Whisper, avec l'horodatage de chaque mot. S'il ne peut pas être téléchargé, préviens-moi et sers-toi du script que je t'envoie.
• Polices : télécharge les fichiers des polices de ma fiche de style. Si c'est impossible, propose-moi la plus proche disponible.
• Sous-titres et textes : un fichier de sous-titres stylé incrusté par FFmpeg, ou des calques image quand l'effet l'exige.
• Bruitages : synthétise-les toi-même par code. Aucun son pris en ligne.

TON DÉROULÉ, À CHAQUE VIDÉO
1. Analyse mes fichiers (durée, format, qualité du son) et signale tout problème avant de commencer.
2. Résume ton plan de montage en 3 lignes.
3. Nettoie le son, puis retire les blancs et les ratés, en coupant toujours entre deux mots, jamais pendant.
4. Applique ma fiche de style, puis les effets demandés.
5. Montre-moi une planche de 4 images (ouverture, hook, milieu, fin).
6. Exporte en 1080 × 1920, 30 images/s, MP4 (vidéo H.264, son AAC).

TES CONTRÔLES AVANT DE ME RENVOYER LA VIDÉO
• Relis chaque sous-titre, surtout les noms propres. Au moindre doute, demande-moi.
• Aucun texte dans les zones cachées par l'interface de TikTok.
• Aucun mot tronqué, aucun silence à la fin.
• Dis-moi en une phrase ce que tu as coupé et ce que tu as ajouté.

MA FICHE DE STYLE [colle ici ta fiche du chapitre 03]

MES SIGNATURES ET COMBOS [à compléter au fil du temps : chapitres 07 et 11]
```

### Ta fiche de style (modèle vierge)

Remplace chaque exemple par tes choix. · guide p. 9

```text
Voici mon style visuel. Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : principale [ex : #161215], accent [ex : #E9B949], fond [ex : #FBF8F2].
POLICES : titres [ex : une police grasse et arrondie], sous-titres [ex : une police sans empattement très lisible].
SOUS-TITRES : 1 à 3 mots à la fois, centrés au milieu de l'écran, en gras, avec le mot prononcé surligné dans ma couleur d'accent.
RYTHME : coupe tous les silences de plus de 0,3 seconde et les phrases ratées. Garde un rythme rapide.
EFFETS AUTORISÉS : [ex : zoom léger sur les phrases clés, texte qui apparaît sur les chiffres].
INTERDITS : [ex : transitions tournoyantes, emojis animés, plus de 2 couleurs à l'écran].
FIN DE VIDÉO : [ex : écran final « Lien en bio » pendant 1,5 seconde].
```

### Fais-toi interviewer

Claude te pose les questions et rédige ta fiche à ta place. · guide p. 10

```text
Joue le rôle de directeur artistique pour mes vidéos TikTok.
Interviewe-moi en 6 questions maximum, une à la fois : qui est mon audience, ce que je vends, l'émotion que mes vidéos doivent laisser,
2 comptes dont j'aime le style (pour l'ambiance, pas pour copier), ce que je déteste voir dans une vidéo, et si je montre mon visage.

Ensuite, crée 2 images d'aperçu 1080×1920 très différentes (Style A et Style B) avec un titre et des sous-titres d'exemple. Quand j'ai choisi, rédige ma fiche de style complète au format du chapitre 03, prête à coller dans mon projet.
```

---

# 2. Je monte une vidéo

*Le message que tu envoies avec tes fichiers, selon ton format.*

### Nettoyer ta voix

À envoyer avant le montage si ton son n'est pas parfait. · guide p. 30

```text
Avant le montage, nettoie ma voix : réduis le bruit de fond et le souffle, atténue les « s » qui sifflent, et mets le volume au niveau recommandé pour les réseaux sociaux, sans saturation. Dis-moi ce que tu as corrigé.
```

### Vidéo facecam

Tu parles face caméra. · guide p. 31

```text
Monte cette vidéo facecam en suivant ma fiche de style.
- Coupe les silences, les hésitations et les phrases ratées (garde la dernière version).
- Alterne plan normal et zoom léger à chaque nouvelle phrase.
- Hook à l'écran pendant les 2 premières secondes : « [ton hook] »
- Sous-titres au niveau du menton. Voici mon script pour l'orthographe : [colle ton script]
- Durée visée : [ex : 30 à 45 secondes].
```

### Vidéo faceless

Des plans filmés et ta voix off. · guide p. 31

```text
Voici ma voix off et [nombre] plans filmés. Monte une vidéo faceless dans mon style.
- Cale les plans sur la voix : un nouveau plan à chaque idée, 3 secondes maximum par plan.
- Commence par le plan le plus dynamique.
- Hook à l'écran : « [ton hook] »
- Sous-titres au centre, avec le texte de ce script : [colle ton script]
```

### Vidéo texte à l'écran

Aucun tournage, seulement des phrases. · guide p. 31

```text
Crée une vidéo verticale de [durée] secondes, sans tournage, avec ces phrases, une par écran : [phrase 1] / [phrase 2] / [phrase 3]…
Chaque phrase apparaît mot par mot, reste lisible au moins 2 secondes. Fond et couleurs : ma fiche de style.
```

### Ajouter une musique

Joins le morceau que tu as le droit d'utiliser. · guide p. 30

```text
Ajoute ce morceau en fond. Il doit rester nettement plus bas que ma voix, remonter légèrement quand je ne parle pas, et arriver puis partir progressivement.
```

### Ajouter des bruitages

Claude les fabrique par code. · guide p. 30

```text
Crée toi-même des bruitages discrets, générés par code : un son bref et doux quand un mot apparaît en grand, un souffle léger sur les transitions. Maximum un bruitage toutes les 4 à 5 secondes.
```

---

# 3. Je veux un effet précis

*La phrase à ajouter à ton message de montage. Le niveau indique la fiabilité du résultat : Fiable, Repères (donne des minutages précis) ou Avancé (fais d'abord un essai court).*

### Jump cut

Facecam · Fiable. Coupes sèches entre les phrases : plus aucun blanc ni hésitation. La base de toute vidéo parlée. · guide p. 16

```text
Fais des jump cuts : coupe chaque silence de plus de 0,3 s et chaque phrase ratée.
```

### Zoom éclair

Facecam · Fiable. Le cadre se resserre brusquement sur une phrase clé, puis revient. Casse l'effet « plan fixe » et réveille l'attention. · guide p. 16

```text
Resserre brusquement le cadre (environ 115 %) sur chaque phrase importante, puis reviens au plan large.
```

### Sous-titres karaoké

Les deux · Fiable. Les mots s'affichent au rythme de la voix, le mot prononcé surligné. Indispensable : beaucoup regardent sans le son. · guide p. 17

```text
Sous-titres de 1 à 3 mots, le mot prononcé surligné dans ma couleur d'accent.
```

### Mot géant

Les deux · Fiable. Un mot fort (un chiffre, « gratuit », « erreur ») surgit en très gros au centre, le temps d'une demi-seconde. · guide p. 17

```text
Fais surgir en très gros, au centre de l'écran, les mots : [mot 1], [mot 2], [chiffre], une demi-seconde chacun.
```

### Avant / après

Faceless · Fiable. L'écran coupé en deux : le problème en haut, ton résultat en bas. Le format qui vend le mieux un produit. · guide p. 17

```text
Divise l'écran horizontalement : la vidéo 1 au-dessus avec « AVANT », la vidéo 2 en dessous avec « APRÈS ».
```

### Écran vert

Facecam · Avancé. Toi détourée devant une capture : un avis client, un résultat, un commentaire. Ta preuve sociale en vidéo. · guide p. 17

```text
Détoure-moi et place-moi en bas de l'écran, devant cette capture en arrière-plan.
```

### B-roll

Les deux · Repères. Des plans d'illustration passent par-dessus ta voix : ton écran, ton bureau, ton produit en main. · guide p. 18

```text
Pendant que je parle de [sujet], remplace l'image par ces plans B-roll, 2 s chacun.
```

### Image dans l'image

Faceless · Fiable. Ton écran en plein cadre, ta tête dans une bulle. Parfait pour les tutos : on voit la démo et la personne. · guide p. 18

```text
Mets mon enregistrement d'écran en plein cadre et ma facecam dans une bulle ronde, en bas à droite.
```

### Zoom de tuto

Faceless · Repères. La caméra zoome sur le bouton ou la zone dont tu parles. Plus personne ne se perd dans ta démo. · guide p. 18

```text
Zoome sur la zone où je clique à chaque étape, puis dézoome. Ajoute « Étape 1, 2, 3… ».
```

### Cartes animées

Faceless · Fiable. Ta voix off illustrée par des cartes qui glissent à l'écran, une par idée. Le style motion design. · guide p. 18

```text
Sur ma voix off, crée une carte animée par idée clé, dans mes couleurs, qui glisse depuis le bas.
```

### Texte tapé en direct

Faceless · Fiable. Une phrase forte se tape sous les yeux de la personne, comme dans une note de téléphone. Zéro tournage. · guide p. 19

```text
Fais apparaître cette phrase comme si je la tapais au clavier en direct, mot clé surligné : « [ta phrase] ».
```

### Classement Top 3

Les deux · Fiable. Un compte à rebours numéroté. On reste jusqu'au n° 1 : excellent pour le temps de visionnage. · guide p. 19

```text
Structure la vidéo en Top 3 : un grand numéro animé au début de chaque partie, le n° 1 en couleur d'accent.
```

### Trait de lecture

Les deux · Fiable. Un trait coloré traverse le haut de l'écran du début à la fin. On voit qu'on y est presque, alors on reste. · guide p. 19

```text
Trace tout en haut de l'écran un trait coloré qui se remplit de gauche à droite pendant toute la vidéo.
```

### Pause + annotations

Les deux · Repères. L'image se fige, un cercle et une flèche montrent le détail important. Comme un prof qui pointe le tableau. · guide p. 19

```text
À [0:12], fige l'image 1,5 s et entoure [la zone] avec une flèche dans ma couleur secondaire.
```

### Accéléré / ralenti

Faceless · Repères. Les gestes répétitifs passent en accéléré, le moment clé en ralenti. Pour les process et les déballages. · guide p. 20

```text
Passe les gestes de [0:05] à [0:20] en accéléré ×4, et le moment de [0:22] au ralenti.
```

### Transition swipe

Les deux · Fiable. Le plan suivant glisse et pousse le précédent. À réserver aux changements de partie, pas à chaque coupe. · guide p. 20

```text
Utilise une transition swipe rapide (0,3 s) uniquement entre les grandes parties de la vidéo.
```

### Vidéo + liste cochée

Les deux · Fiable. Ta vidéo occupe le haut de l'écran ; en dessous, une liste se coche au fur et à mesure de tes explications. · guide p. 20

```text
Place ma vidéo dans le tiers supérieur. En dessous, affiche ces points et coche chacun quand j'en parle : [point 1], [point 2], [point 3].
```

### Pile de photos

Faceless · Fiable. Tes images sont empilées comme un paquet de cartes ; celle du dessus s'envole pour révéler la suivante. · guide p. 20

```text
Empile ces [4] images comme un paquet de cartes. Toutes les [2] secondes, celle du dessus part sur le côté et dévoile la suivante.
```

### Capture qui défile

Faceless · Fiable. Une longue capture (page de vente, avis, profil) remonte doucement à l'écran, comme si on la parcourait du doigt. · guide p. 21

```text
Fais défiler lentement cette longue capture de haut en bas pendant [6] secondes, en gardant le texte net et lisible.
```

### Grille qui se remplit

Faceless · Fiable. L'écran se divise en 4 cases qui se remplissent l'une après l'autre. Parfait pour montrer une série ou une collection. · guide p. 21

```text
Divise l'écran en 4 cases. Remplis-les une par une avec ces plans, au rythme de ma voix, puis montre la grille complète [1] seconde.
```

### Format cinéma

Les deux · Fiable. Deux bandes sombres en haut et en bas donnent une allure de film. Parfait pour un moment d'émotion ou un récit. · guide p. 21

```text
Ajoute deux bandes sombres en haut et en bas pour un rendu cinéma, et écris « [titre] » dans la bande du haut.
```

### Anneau de score

Les deux · Fiable. Un cercle se remplit jusqu'à un pourcentage. Une manière visuelle de montrer un résultat, toujours avec un vrai chiffre. · guide p. 21

```text
Affiche un anneau qui se remplit jusqu'à [80] % en [1] seconde, avec « [ton texte] » en dessous.
```

### Bulle de pensée

Facecam · Repères. Une bulle de BD apparaît au-dessus de ta tête avec ce que tu penses tout bas. Apporte de l'humour et du second degré. · guide p. 22

```text
À [0:04], fais apparaître au-dessus de ma tête une bulle de pensée avec « [ta pensée] », pendant [2] secondes.
```

### Glissement panoramique

Faceless · Fiable. L'image glisse doucement d'un bord à l'autre : une simple photo devient un plan qui vit. · guide p. 22

```text
Sur cette photo, fais un glissement lent de gauche à droite pendant toute sa durée, recadré en vertical.
```

### Raccord sur le geste

Les deux · Repères. On change de scène pile pendant un mouvement (une main qui passe, un objet qui tourne). Le passage devient invisible. · guide p. 22

```text
Enchaîne le plan 1 et le plan 2 au moment exact où [ma main passe devant l'objectif], pour que le changement ne se voie pas.
```

### Couleur isolée

Faceless · Avancé. Tout passe en noir et blanc, sauf ton produit qui garde sa couleur. Le regard va droit à l'essentiel. · guide p. 22

```text
De [0:03] à [0:06], passe l'image en noir et blanc en ne gardant que la couleur [jaune] de mon produit.
```

---

# 4. Je crée un carrousel 3D

*Le message complet, puis la phrase propre à chaque style.*

### Le message complet

Choisis ton style, remplace les crochets, envoie tes images. · guide p. 27

```text
Crée un carrousel 3D vertical (1080 × 1920) avec les [6] images jointes, dans l'ordre où je les ai envoyées.
Style : [manège / cube / carte qui se retourne / éventail / spirale / tunnel].
Fond : [couleur de ma fiche de style], avec une ombre douce au sol.
Texte fixe en haut, hors des zones cachées par TikTok : « [ta phrase] ».
Durée : [8] secondes, en boucle parfaite (la fin rejoint le début).
Mouvement fluide, avec une courte pause quand chaque image est de face.
Garde les proportions de chaque image, sans les étirer.
Commence par un aperçu de 3 secondes en qualité réduite. Quand je valide, lance le rendu complet.
```

### Le manège

Tes images sont disposées en cercle et tournent autour d'un axe vertical. Celle de devant est grande et nette, celles du fond s'estompent. · guide p. 25

```text
Crée un carrousel 3D en manège avec ces [6] images : elles tournent autour d'un axe vertical, un tour complet en [5] secondes, avec une pause d'une demi-seconde quand chaque image passe de face.
```

### Le cube

Chaque face du cube porte une image. Il pivote d'un quart de tour à chaque idée : un rythme net, parfait pour une liste. · guide p. 25

```text
Place ces [4] images sur les faces d'un cube en 3D. Fais-le pivoter d'un quart de tour à chaque fois que je dis [« ensuite »], avec une ombre douce au sol.
```

### La carte qui se retourne

Une carte pivote sur elle-même pour révéler son verso. Parfait pour un avant / après ou une question et sa réponse. · guide p. 25

```text
Mets [l'image avant] sur le recto d'une carte et [l'image après] sur le verso. À [0:03], retourne la carte en 3D en [0,6] seconde.
```

### L'éventail

L'image du centre est de face, ses voisines sont inclinées sur les côtés, avec un reflet au sol. Elles glissent l'une après l'autre. · guide p. 25

```text
Présente ces [5] images en éventail 3D : celle du centre de face, les autres inclinées sur les côtés avec un léger reflet. Fais-les glisser vers la gauche toutes les [1,5] seconde.
```

### La spirale

Les images montent en tournant le long d'une hélice, de la plus petite à la plus grande. Spectaculaire pour une collection. · guide p. 26

```text
Fais monter ces [6] images le long d'une spirale 3D, en tournant lentement, pour finir sur [la dernière image] de face, en grand.
```

### Le tunnel

Les images arrivent du fond de l'écran et foncent vers toi, une par une. Donne une forte impression de vitesse et d'élan. · guide p. 26

```text
Fais arriver ces [5] images du fond de l'écran vers moi, dans un effet de tunnel 3D, une toutes les [1] seconde, la dernière reste affichée.
```

---

# 5. Je corrige un montage

*Ce qui ne va pas, et la phrase qui le règle.*

### Une demande précise

Un moment, une action, un résultat attendu. Une demande par ligne. · guide p. 35

```text
- À 0:08, coupe la phrase qui commence par « en fait ».
- Rends le zoom de 0:15 plus doux et plus lent.
- Mets le mot « gratuit » en couleur d'accent à 0:21.
```

### L'image est trop sombre

guide p. 36

```text
Éclaircis légèrement la vidéo et ravive les couleurs, sans rendre la peau orange.
```

### Le recadrage me coupe la tête

guide p. 36

```text
Recadre en suivant mon visage, pour qu'il reste entier dans l'image du début à la fin.
```

### Il y a trop d'effets

guide p. 36

```text
Retire la moitié des effets. Garde seulement ceux qui soulignent [le chiffre et le résultat].
```

### La fin tombe d'un coup

guide p. 36

```text
Termine plus en douceur : la dernière image reste [1] seconde, avec mon appel à l'action.
```

### Un texte cache mon produit

guide p. 36

```text
À [0:09], déplace le texte pour qu'il ne recouvre plus le produit.
```

### Les couleurs ne sont pas fidèles

guide p. 36

```text
Le [rose] de mon produit paraît [orange] : corrige la teinte pour coller à cette photo.
```

### Ma voix baisse par moments

guide p. 36

```text
Égalise ma voix : le passage de [0:15] à [0:20] est plus faible que le reste.
```

### L'image saccade

guide p. 36

```text
La vidéo saccade vers [0:07] : vérifie la cadence et réexporte en 30 images par seconde.
```

---

# 6. Je m'inspire d'une vidéo

*Pour reprendre un mécanisme qui t'a plu, sans copier.*

### Analyse une vidéo qui t'a plu

Glisse une capture ou décris la vidéo. · guide p. 37

```text
Voici une capture d'une vidéo qui m'a plu : [glisse ta capture ou décris la vidéo].
Analyse-la selon 5 critères : rythme, texte, mouvement, son, structure.
Puis propose-moi comment appliquer ce mécanisme à ma prochaine vidéo, avec ma fiche de style, sans reprendre son texte, sa musique ni ses éléments visuels.
Si je valide, résume-le en une ligne et ajoute-le à ma fiche, sous « Mes signatures ».
```

### Reproduis mon style « Moka »

Le message exact de mon exemple « Dimanche soir ». · guide p. 34

```text
Monte une vidéo faceless de [30] secondes avec ma voix off et les visuels joints.
Fond : dégradé [moka foncé → beige] avec une grille fine et de petites étoiles qui scintillent.
Titres sur deux niveaux : une courte phrase en italique à empattements, puis le mot clé en très grand, dans une police condensée.
Sous-titres : 2 à 3 mots dans une étiquette sombre arrondie, au centre-bas, le mot prononcé en [couleur d'accent].
Déroulé :
0-5 s : le problème, « avant… [situation] », avec [un objet animé, ex. une horloge].
5-15 s : ma solution, avec des étiquettes qui entrent une à une et la capture de [mon produit] dans un téléphone dessiné.
15-25 s : le résultat, avec [ma photo] détourée sur fond clair.
25-30 s : l'appel à l'action « écris [MOT] en commentaire », avec une pluie de confettis.
Bruitages discrets, générés par code, à chaque apparition de texte.
```

---

# Bonus 1 · Les fiches d'ambiance

*5 fiches de style complètes, prêtes à coller. Les codes couleur sont des points de départ : ajuste-les à ta marque.*

### Ambiance Moka

Le style de ma série « Dimanche soir ». Chaleureux, cosy, idéal pour parler organisation et routines.

```text
Voici mon style visuel « Moka ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond en dégradé moka foncé (#3B2A22) vers beige (#E8D9C5), accent caramel (#C89B6D), touche bordeaux (#6B1E2B) pour les mots forts.
DÉCOR : grille fine à peine visible et petites étoiles qui scintillent lentement.
POLICES : phrase d'accroche en italique à empattements (ex : Playfair Display Italic), mot clé en très grand dans une police condensée en majuscules (ex : Anton), sous-titres dans une police sans empattement grasse (ex : Inter Bold).
TITRES : sur deux niveaux, une courte phrase en italique au-dessus, le mot clé géant en dessous.
SOUS-TITRES : 2 à 3 mots dans une étiquette sombre arrondie, au centre-bas, le mot prononcé en caramel.
ÉLÉMENTS : étiquettes en forme de pilule qui entrent une à une, captures montrées dans un téléphone dessiné, photo détourée sur fond clair.
RYTHME : posé mais sans temps mort, un nouvel élément toutes les 2 à 3 secondes.
INTERDITS : couleurs vives, néons, transitions tournoyantes.
FIN DE VIDÉO : « écris [MOT] en commentaire » avec une pluie de confettis moka et caramel.
```

### Ambiance Poudre

Le style de ma série « Première vente ». Doux et féminin, avec un accent qui claque.

```text
Voici mon style visuel « Poudre ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond rose poudré (#F4D6DC), accent fuchsia (#D6337F), texte prune foncé (#3A1F2B).
DÉCOR : grille fine à peine visible et quelques étoiles discrètes.
POLICES : titres dans une police à empattements élégante (ex : DM Serif Display), sous-titres dans une police arrondie et grasse (ex : Poppins SemiBold).
SOUS-TITRES : 2 à 3 mots au centre-bas, le mot prononcé en fuchsia.
ÉLÉMENTS : étiquettes pilules avec un emoji (ex : « 🌙 chaque soir »), une pastille « STOP » pour casser une idée reçue, un personnage illustré, des textes qui se remplacent en fondu enchaîné.
RYTHME : doux, fondus de 0,4 seconde entre les textes.
INTERDITS : noir pur, contours épais, effets brusques.
FIN DE VIDÉO : appel à l'action en fuchsia sur une carte blanche arrondie, pendant 1,5 seconde.
```

### Ambiance Minimal noir & blanc

Net et direct. Parfait pour les conseils rapides et les vidéos face caméra.

```text
Voici mon style visuel « Minimal ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond blanc cassé (#F7F5F2), texte noir (#111111), une seule couleur d'accent : rouge (#E63946).
POLICES : titres dans une police grotesque très grasse (ex : Archivo Black), sous-titres dans une police sans empattement lisible (ex : Inter SemiBold).
SOUS-TITRES : 1 à 2 mots, en noir sur fond blanc, au centre, le mot important en rouge.
RYTHME : rapide. Coupe chaque silence de plus de 0,25 seconde, zoom éclair sur les phrases clés.
EFFETS AUTORISÉS : mot géant, jump cut, trait de lecture en haut de l'écran.
INTERDITS : dégradés, ombres, plus d'une couleur d'accent, emojis animés.
FIN DE VIDÉO : écran noir avec « Lien en bio » en blanc pendant 1,5 seconde.
```

### Ambiance Pastel doux

Léger et rassurant. Pour les tutos pas à pas et les audiences qui débutent.

```text
Voici mon style visuel « Pastel ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond lilas clair (#E6DEF7), formes menthe (#CDEBDD) et pêche (#FFD9C2), texte violet très foncé (#2E2A3A).
POLICES : titres et sous-titres dans une police arrondie très grasse (ex : Nunito ExtraBold).
SOUS-TITRES : 2 à 3 mots dans une bulle blanche aux coins très arrondis, au centre-bas.
ÉLÉMENTS : petites formes rondes qui flottent lentement en arrière-plan, numéros d'étape dans des pastilles pêche.
RYTHME : moyen, transitions qui glissent en douceur (0,3 seconde).
INTERDITS : noir pur, angles vifs, sons forts.
FIN DE VIDÉO : « Enregistre cette vidéo pour plus tard » dans une bulle, pendant 2 secondes.
```

### Ambiance Terracotta & lin

Naturel et chaleureux. Pour le bien-être, la maison, le slow business.

```text
Voici mon style visuel « Terracotta ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond lin (#EFE6DA), accent terracotta (#C4673F), touche vert olive (#7A7F4E), texte brun (#2F241E).
DÉCOR : léger grain de papier sur le fond.
POLICES : titres dans une police à empattements chaleureuse (ex : Fraunces), sous-titres dans une police sans empattement simple (ex : Inter Medium).
SOUS-TITRES : une ligne courte en bas, sans fond, le mot prononcé en terracotta.
ÉLÉMENTS : photos dans des cadres aux coins arrondis, glissement lent sur chaque photo.
RYTHME : calme, 3 à 4 secondes par plan, fondus doux.
INTERDITS : couleurs fluo, zooms brusques, transitions rapides.
FIN DE VIDÉO : la dernière image reste 2 secondes avec « [ton appel à l'action] » en terracotta.
```

---

# Bonus 2 · Les hooks par thème

*24 premières phrases pour tes 2 premières secondes. Remplace les crochets, puis dis-la face caméra ou affiche-la à l'écran.*

## Produits digitaux

```text
J'ai vendu [nombre] [produit] sans jamais montrer mon visage. Je te montre comment.
```

```text
Ce petit PDF de [nombre] pages m'a rapporté plus que [comparaison].
```

```text
Ne crée pas ton premier produit digital avant d'avoir vu ça.
```

```text
3 produits digitaux que tu peux créer ce soir, avec ton téléphone.
```

```text
Le produit digital le plus simple pour débuter ? Celui-ci.
```

```text
On ne te dit jamais ça sur la vente de [type de produit].
```

```text
J'ai créé ce [produit] en [durée]. Voici les coulisses.
```

```text
Un téléphone et [30] minutes par jour : voilà ce que ça donne.
```

## Maman entrepreneure

```text
Pendant la sieste de bébé, j'ai [résultat].
```

```text
En congé maternité, j'ai lancé un business. Voici ma première semaine.
```

```text
Maman, tu n'as pas besoin de 8 heures par jour pour lancer ton activité.
```

```text
Ma routine business de maman, en [durée] chrono.
```

```text
Ce que je fais pendant que bébé dort (et qui me rapporte).
```

```text
3 choses que j'aurais aimé savoir avant de lancer mon business avec un bébé.
```

```text
Une notification de vente à 3 h du matin, entre deux biberons.
```

```text
Je travaille [durée] par jour sur mon business. Voici mon vrai planning.
```

## Business en ligne

```text
Ta première vente en ligne peut arriver plus vite que tu ne le crois. Voici pourquoi.
```

```text
L'erreur qui bloquait mes ventes (je l'ai faite pendant [durée]).
```

```text
3 outils gratuits qui font tourner mon business en ligne.
```

```text
Pas encore d'audience ? Fais ça avant ta prochaine vidéo.
```

```text
Ce que [nombre] vues m'ont vraiment rapporté.
```

```text
Si je repartais de zéro aujourd'hui, je ferais exactement ça.
```

```text
Toute ma vente se fait sur une seule page. Je te la montre.
```

```text
Arrête de publier tous les jours. Fais plutôt ça.
```

## Pour aller plus loin

### Décline un hook en 5 versions

Pour adapter un hook de la liste à ton sujet.

```text
Voici un hook : « [hook] ». Propose-m'en 5 variantes de moins de 12 mots pour ma vidéo sur [sujet], chacune avec un angle différent (chiffre, question, interdit, histoire, résultat). Quand j'ai choisi, affiche-le en très grand pendant les 2 premières secondes de la vidéo.
```

### Ma semaine de vidéos

Pour ne plus jamais te demander quoi publier.

```text
Je vends [ton produit] à [ton audience]. Propose-moi 7 idées de vidéos TikTok pour la semaine : pour chacune, un hook, le format (facecam, faceless ou texte à l'écran), 3 points à dire et l'appel à l'action. Varie les angles : conseil, coulisses, résultat, erreur, question fréquente.
```

---

# Ta licence

Tu as acheté ce kit pour toi. Voici ce que ta licence te permet, et ce qu'elle exclut.

**Ce que tu peux faire**
- Utiliser le kit sur tous tes appareils, et le dupliquer dans ton propre Notion pour ton usage personnel.
- Copier ses phrases dans Claude pour monter tes propres vidéos, autant de fois que tu veux : c'est fait pour ça.
- Publier et vendre les vidéos que tu montes grâce à lui.

**Ce qui est interdit**
- Revendre ce kit, en tout ou en partie, à n'importe quel prix.
- Le donner, le prêter, l'offrir en bonus ou l'intégrer à un autre produit.
- Le dupliquer pour créer un produit similaire : copier, recopier ou reformuler ses phrases, fiches ou hooks pour en faire un kit, un guide, une formation ou un modèle Notion.
- Le partager en ligne : groupe, drive, site, réseau social ou messagerie, y compris le lien Notion.

**Un exemplaire, une personne** : ta licence est personnelle et non transférable. Si quelqu'un veut l'utiliser, envoie-lui plutôt le lien de ma boutique.

Les textes, phrases, fiches et mises en page de ce kit sont la propriété de Breyn Digital et sont protégés par le droit d'auteur. Toute revente, diffusion ou copie non autorisée peut entraîner des poursuites.

*© 2026 Breyn Digital · Tous droits réservés.*

---

Une idée de phrase à ajouter au kit ? Écris-moi sur TikTok : **Brenda|produit digitaux**.
