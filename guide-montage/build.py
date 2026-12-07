"""Assemble guide.html à partir de guide.src.html et des illustrations, puis exporte le PDF.

Usage : python3 build.py   (nécessite Playwright + Chromium)
"""
import pathlib
import subprocess
import illustrations as I

HERE = pathlib.Path(__file__).parent
FOOT = '<div class="foot"><span>Montage express avec Claude · Breyn Digital · Licence personnelle</span><span class="pn"></span></div>'


def kicker(num, label):
    return f'<div class="kicker"><span class="num">{num}</span>{label}</div>'


def page(body):
    return f'<section class="page">\n{body}\n{FOOT}\n</section>\n'


def comment_reply():
    bubble = (f'<rect x="8" y="14" width="74" height="26" rx="6" fill="#fff" stroke="{I.INK}" stroke-width="1.2"/>'
              f'<circle cx="16" cy="22" r="4" fill="{I.CORAL}"/><rect x="23" y="20" width="26" height="3" rx="1.5" fill="{I.GREY}"/>'
              + I.text(45, 35, "Tu montes avec quoi ?", 6.5, I.INK))
    return I.phone(I.window() + I.person(cy=72) + bubble)


def fmt(svg, title, desc):
    return f'<div class="f">{svg}<h3>{title}</h3><p>{desc}</p></div>'


def facecam():
    a = page(kicker("05", "Acte II · Créer") + '''
  <h1>La méthode <span class="hl">facecam</span></h1>
  <p class="lead">En facecam, ton visage capte l'attention. Le rôle du montage, c'est d'enlever tout ce qui la fait retomber : les blancs, les hésitations, les plans fixes trop longs.</p>
  <h2>Quatre formats qui marchent</h2>
  <div class="fmt">''' +
        fmt(I.karaoke(), "Face caméra", "Tu parles à l'objectif. Conseils, storytelling, avis.") +
        fmt(I.green_screen(), "Écran vert", "Toi devant une capture ou un résultat. Parfait pour les preuves.") +
        fmt(I.broll(), "Face + B-roll", "Ta tête, entrecoupée de plans d'illustration.") +
        fmt(comment_reply(), "Réponse à un commentaire", "Tu réponds en vidéo à une question reçue.") + '''
  </div>
  <div class="dark"><h3>Le format qui vend le mieux</h3><p>La réponse à un commentaire. Elle montre que de vraies personnes s'intéressent à ce que tu fais, et elle répond à une question que d'autres se posent déjà. Garde toutes les questions sur ton produit : chacune est une vidéo.</p></div>
  <div class="note"><h3>Ton rituel de tournage</h3><p>Filme 3 à 5 vidéos d'affilée, le même jour, avec la même tenue et la même lumière. Tu montes ensuite une vidéo par jour avec Claude, et tu publies toute la semaine sans refilmer.</p></div>''')
    b = page(kicker("05", "Acte II · Créer · La méthode facecam (suite)") + f'''
  <h1>Filmer <span class="hl">ton visage</span></h1>
  <div class="illrow">{I.framing()}<div>
    <ul class="clean check">
      <li><b>Lumière face à toi</b> : une fenêtre devant toi, jamais derrière.</li>
      <li><b>Téléphone à hauteur des yeux</b>, tes yeux dans le tiers supérieur de l'écran.</li>
      <li><b>Le son d'abord</b> : une pièce calme et le téléphone proche. On pardonne une image moyenne, pas un son qui résonne.</li>
      <li><b>Une seule prise.</b> Si tu te trompes, marque une pause et reprends la phrase entière. Claude gardera la bonne version.</li>
      <li><b>Une seconde de silence</b> au début et à la fin, pour des coupes propres.</li>
    </ul></div></div>
  <h2>Le combo de montage facecam</h2>
  <p>Ces quatre types de montage (détaillés au chapitre 07) suffisent à rendre une vidéo parlée dynamique :</p>
  <div class="chips"><span>Jump cut</span><span>Zoom éclair</span><span>Sous-titres karaoké</span><span>Mot géant</span></div>
  ''' + phone_settings() + '''
  <div class="note"><h3>Sous-titres et visage</h3><p>Demande toujours des sous-titres placés au niveau du menton : ils restent lisibles sans jamais cacher ton visage ni tes expressions.</p></div>''')
    return a + b


def faceless():
    a = page(kicker("06", "Acte II · Créer") + '''
  <h1>La méthode <span class="hl">faceless</span></h1>
  <p class="lead">Sans visage, c'est le visuel qui retient l'attention. C'est aussi là que le montage avec Claude fait la plus grande différence.</p>
  <h2>Quatre formats qui marchent</h2>
  <div class="fmt">''' +
        fmt(I.phone(I.hands_product(), bg="#EFE7DC"), "Mains & produits", "Tes mains, ton bureau, ton téléphone ou ton produit.") +
        fmt(I.typewriter(), "Texte à l'écran", "Une phrase forte par écran. Zéro tournage.") +
        fmt(I.pip(), "Tuto écran", "Ton écran filmé, avec ou sans bulle facecam.") +
        fmt(I.motion_cards(), "Motion design", "Ta voix off illustrée par des cartes animées.") + '''
  </div>
  <div class="dark"><h3>Le format qui vend le mieux</h3><p>Le tuto écran. Il montre ton produit en action : la personne qui regarde se voit déjà l'utiliser. Termine toujours par le résultat final, en plein écran.</p></div>
  <div class="note"><h3>Le recyclage malin</h3><p>Une même voix off peut donner deux vidéos : une version « mains & produits », puis une version « texte à l'écran » quelques semaines plus tard.</p></div>''')
    b = page(kicker("06", "Acte II · Créer · La méthode faceless (suite)") + f'''
  <h1>Filmer <span class="hl">sans te montrer</span></h1>
  <h2>Trois angles suffisent</h2>
  <div class="angles"><div>{I.angle("dessus")}Vue du dessus</div><div>{I.angle("profil")}De profil</div><div>{I.angle("gros")}Gros plan</div></div>
  <ul class="clean check">
    <li><b>Des plans courts</b> : 3 à 5 secondes chacun. Filme-en plus qu'il n'en faut, Claude garde les meilleurs.</li>
    <li><b>Lumière naturelle</b> de côté, et un fond rangé : c'est ce qui donne un rendu « pro ».</li>
  </ul>
  <h2>La voix off</h2>
  <p>Enregistre-la <b>séparément</b>, avec le dictaphone de ton téléphone, dans une petite pièce remplie de tissus (un dressing est parfait). Parle avec un peu plus d'énergie que d'habitude : le micro aplatit toujours la voix.</p>
  <h2>Le combo de montage faceless</h2>
  <div class="chips"><span>Sous-titres karaoké</span><span>B-roll</span><span>Accéléré / ralenti</span><span>Zoom de tuto</span><span>Cartes animées</span></div>
  ''' + phone_settings())
    return a + b


def style_ab():
    a = I.phone(I.text(45, 40, "STYLE A", 7, I.SUN) + I.text(45, 70, "Mes 5", 13, "#fff") + I.text(45, 86, "outils", 13, "#fff")
                + f'<rect x="14" y="92" width="62" height="17" rx="3" fill="{I.SUN}"/>' + I.text(45, 105, "préférés", 13, I.INK)
                + f'<rect x="20" y="132" width="50" height="4" rx="2" fill="{I.SUN}"/>', bg=I.INK)
    b = I.phone(I.text(45, 40, "STYLE B", 7, I.CORAL)
                + f'<text x="45" y="74" font-size="13" fill="{I.INK}" text-anchor="middle" font-family="Georgia,serif" font-style="italic">Mes 5</text>'
                + f'<text x="45" y="92" font-size="13" fill="{I.INK}" text-anchor="middle" font-family="Georgia,serif" font-style="italic">outils</text>'
                + f'<text x="45" y="110" font-size="13" fill="{I.CORAL}" text-anchor="middle" font-family="Georgia,serif" font-style="italic">préférés</text>'
                + f'<circle cx="45" cy="132" r="4" fill="{I.CORAL}"/>', bg="#F3EADF")
    return a, b


def charte_express():
    a, b = style_ab()
    return page(kicker("03", "Acte I · Préparer · Option express") + f'''
  <h1>Pas envie de remplir ? <span class="hl">Fais-toi interviewer</span></h1>
  <p class="lead">Si tu ne sais pas encore quel style tu veux, inverse les rôles : c'est Claude qui te pose les questions, puis te propose deux styles à comparer. Tu n'as qu'à choisir.</p>
  <div class="prompt">Joue le rôle de directeur artistique pour mes vidéos TikTok.
Interviewe-moi en 6 questions maximum, une à la fois :
qui est mon audience, ce que je vends, l'émotion que mes vidéos doivent laisser,
2 comptes dont j'aime le style (pour l'ambiance, pas pour copier),
ce que je déteste voir dans une vidéo, et si je montre mon visage.

Ensuite, crée 2 images d'aperçu 1080×1920 très différentes (Style A et Style B)
avec un titre et des sous-titres d'exemple. Quand j'ai choisi, rédige ma fiche
de style complète au format du chapitre 03, prête à coller dans mon projet.</div>
  <div class="illrow" style="grid-template-columns:62mm 1fr;margin-top:5mm">
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm">{a}{b}</div>
    <div>
      <h3>Ce que tu obtiens</h3>
      <p>Deux directions visuelles concrètes, sur un vrai écran de téléphone. C'est beaucoup plus facile de dire « celui-là » que d'inventer un style à partir de rien.</p>
      <h3 style="margin-top:4mm">Si aucun ne te plaît</h3>
      <p>Mélange : <i>« Garde la police du style B, mais les couleurs du style A, et des sous-titres plus petits. »</i> Deux ou trois allers-retours suffisent.</p>
    </div>
  </div>
  <div class="note"><h3>Mets ta fiche à jour tous les mois</h3><p>Ton style va évoluer avec ton compte. Une fois par mois, regarde tes 3 vidéos qui ont le mieux marché et demande à Claude ce qu'elles ont en commun. Ajoute-le à ta fiche.</p></div>''')


def sound_layers():
    def bars(y, hs, fill, x0=22, step=4.2, w=2.6):
        return "".join(f'<rect x="{x0+i*step:.1f}" y="{y-h/2:.1f}" width="{w}" height="{h}" rx="1.2" fill="{fill}"/>' for i, h in enumerate(hs))
    voice = [3, 8, 14, 10, 16, 6, 2, 2, 12, 15, 9, 13, 7, 3, 2, 2, 10, 14, 11, 6, 15, 9, 4, 2, 2, 2, 2, 2]
    music = [10 if v <= 3 else 4 for v in voice]
    sfx = ""
    for x, label in [(48, "tic"), (92, "souffle"), (118, "ding")]:
        sfx += f'<circle cx="{x}" cy="108" r="4.5" fill="{I.CORAL}"/><text x="{x}" y="122" font-size="5" text-anchor="middle" fill="{I.INK}" font-family="Inter">{label}</text>'
    lab = lambda y, t: f'<text x="0" y="{y+3}" font-size="7" font-weight="700" fill="{I.INK}" font-family="Inter">{t}</text>'
    return (f'<svg viewBox="-2 0 150 135" width="100mm" style="display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg">'
            f'<rect x="20" y="10" width="125" height="30" rx="6" fill="#fff" stroke="{I.INK}"/>' + lab(25, "") +
            f'<rect x="20" y="52" width="125" height="30" rx="6" fill="#fff" stroke="{I.INK}"/>'
            f'<rect x="20" y="97" width="125" height="30" rx="6" fill="#fff" stroke="{I.INK}"/>'
            + bars(25, voice, I.INK) + bars(67, music, I.SUN) + sfx +
            f'<text x="22" y="7" font-size="5" font-weight="700" fill="{I.MID}" font-family="Inter" letter-spacing=".4">1 · VOIX</text>'
            f'<text x="22" y="49" font-size="5" font-weight="700" fill="{I.MID}" font-family="Inter" letter-spacing=".4">2 · MUSIQUE · baisse quand tu parles</text>'
            f'<text x="22" y="94" font-size="5" font-weight="700" fill="{I.MID}" font-family="Inter" letter-spacing=".4">3 · BRUITAGES · ponctuels</text>'
            "</svg>")


def chapitre_son():
    a = page(kicker("09", "Acte II · Créer") + f'''
  <h1>Le son <span class="hl">de ta vidéo</span></h1>
  <p class="lead">On croit qu'une vidéo se regarde. En réalité, elle s'écoute aussi : un son désagréable fait scroller plus vite qu'une image moyenne. Pense ton son en trois couches, de la plus importante à la moins importante.</p>
  <div style="margin:3mm 0 4mm">{sound_layers()}</div>
  <div class="grid3">
    <div class="card"><span class="tag">1 · La voix</span><p>Elle passe toujours en premier. Claude peut réduire le souffle de fond et égaliser le volume entre le début et la fin.</p></div>
    <div class="card"><span class="tag">2 · La musique</span><p>Elle installe l'ambiance, en fond. On doit la sentir sans jamais avoir à tendre l'oreille pour comprendre ta voix.</p></div>
    <div class="card"><span class="tag">3 · Les bruitages</span><p>Ils ponctuent : un petit son quand un texte apparaît, un souffle sur une transition. Un par moment fort, pas plus.</p></div>
  </div>
  <div class="dark"><h3>Le test du casque</h3><p>Écoute toujours ta vidéo une fois au casque, une fois sur le haut-parleur du téléphone. Si un bruitage te fait sursauter au casque, il est trop fort.</p></div>''')
    b = page(kicker("09", "Acte II · Créer · Le son (suite)") + '''
  <h1>Musique <span class="hl">et bruitages</span></h1>

  <h2 style="margin-top:2mm">Nettoyer ta voix</h2>
  <div class="prompt">Avant le montage, nettoie ma voix : réduis le bruit de fond et le souffle,
atténue les « s » qui sifflent, et mets le volume au niveau recommandé pour
les réseaux sociaux, sans saturation. Dis-moi ce que tu as corrigé.</div>
  <h2>La musique : deux options</h2>
  <div class="grid2">
    <div class="card"><span class="tag">Recommandée</span><p><b>Ajoute-la dans TikTok.</b> Demande à Claude une vidéo sans musique, puis choisis un son au moment de publier. C'est simple, sans risque de droits, et tu profites des sons du moment.</p></div>
    <div class="card"><span class="tag">Dans le fichier</span><p><b>Fournis ta propre musique</b>, avec une licence qui autorise l'usage commercial. Jamais un titre connu téléchargé sur internet : ta vidéo pourrait être rendue muette.</p></div>
  </div>
  <div class="prompt">Ajoute ce morceau en fond. Il doit rester nettement plus bas que ma voix,
remonter légèrement quand je ne parle pas, et arriver puis partir progressivement.</div>
  <h2>Les bruitages, créés pour toi</h2>
  <p>Claude peut fabriquer des petits sons simples directement avec du code : un petit « tic », un « ding » léger, un souffle. Ils sont générés spécialement pour ta vidéo, donc aucune question de droits ne se pose.</p>
  <div class="prompt">Crée toi-même des bruitages discrets, générés par code :
un son bref et doux quand un mot apparaît en grand, un souffle léger sur
les transitions. Maximum un bruitage toutes les 4 à 5 secondes.</div>''')
    return a + b


def diagnostic():
    rows = [
        ("L'image est trop sombre", "Éclaircis légèrement la vidéo et ravive les couleurs, sans rendre la peau orange."),
        ("Le recadrage me coupe la tête", "Recadre en suivant mon visage, pour qu'il reste entier dans l'image du début à la fin."),
        ("Il y a trop d'effets", "Retire la moitié des effets. Garde seulement ceux qui soulignent [le chiffre et le résultat]."),
        ("La fin tombe d'un coup", "Termine plus en douceur : la dernière image reste [1] seconde, avec mon appel à l'action."),
        ("Un texte cache mon produit", "À [0:09], déplace le texte pour qu'il ne recouvre plus le produit."),
        ("Les couleurs ne sont pas fidèles", "Le [rose] de mon produit paraît [orange] : corrige la teinte pour coller à cette photo."),
        ("Ma voix baisse par moments", "Égalise ma voix : le passage de [0:15] à [0:20] est plus faible que le reste."),
        ("L'image saccade", "La vidéo saccade vers [0:07] : vérifie la cadence et réexporte en 30 images par seconde."),
    ]
    trs = "".join(f'<tr><td>{a}</td><td style="font-family:\'JetBrains Mono\',monospace;font-size:8.4pt">{b}</td></tr>' for a, b in rows)
    return page(kicker("11", "Acte III · Monter · Diagnostic express") + f'''
  <h1>Le diagnostic <span class="hl">express</span></h1>
  <p class="lead">Repère ce qui cloche dans la colonne de gauche, puis envoie la phrase de droite. Remplace ce qui est entre crochets par ton cas.</p>
  <table><tr><th>Ce que tu remarques</th><th>Ce que tu envoies à Claude</th></tr>{trs}</table>
  <div class="note"><h3>Plusieurs soucis à la fois ?</h3><p>Regroupe-les dans un seul message, en commençant par le plus important. Si la réponse en oublie un, renvoie simplement la ligne concernée.</p></div>''')


def decoder():
    crit = [("Rythme", "Combien de coupes ? Toutes les combien de secondes ?"),
            ("Texte", "Quelle taille, quelle place, comment il apparaît ?"),
            ("Mouvement", "Zooms, transitions, plans fixes ou caméra qui bouge ?"),
            ("Son", "Voix seule, musique, bruitages à quels moments ?"),
            ("Structure", "Comment elle commence, se développe et se termine ?")]
    cards = "".join(f'<div class="card"><span class="tag">{i+1:02d} · {t}</span><p>{d}</p></div>' for i, (t, d) in enumerate(crit))
    return page(kicker("11", "Acte III · Monter · Bonus") + f'''
  <h1>Décoder <span class="hl">une tendance</span></h1>
  <p class="lead">Une vidéo t'a arrêtée dans ton scroll ? Ne cherche pas à la reproduire à l'identique. Décompose ce qui la rend efficace, puis applique ce mécanisme à ton propre style.</p>
  <h2>Les 5 questions à se poser</h2>
  <div class="grid3">{cards}<div class="card" style="background:var(--sun)"><span class="tag" style="background:#fff">Résultat</span><p>Un mécanisme réutilisable, à ton image.</p></div></div>
  <div class="prompt" style="margin-top:6mm">Voici une capture d'une vidéo qui m'a plu : [glisse ta capture ou décris la vidéo].
Analyse-la selon 5 critères : rythme, texte, mouvement, son, structure.
Puis propose-moi comment appliquer ce mécanisme à ma prochaine vidéo, avec ma
fiche de style, sans reprendre son texte, sa musique ni ses éléments visuels.
Si je valide, résume-le en une ligne et ajoute-le à ma fiche, sous « Mes signatures ».</div>
  <div class="note"><h3>Ta collection de signatures</h3><p>Chaque mécanisme validé s'ajoute à ta fiche de style. Au bout de quelques semaines, tu peux simplement écrire : <i>« Utilise ma signature n° 3 »</i>, et Claude sait exactement quoi faire.</p></div>
  <div class="dark"><h3>S'inspirer, pas copier</h3><p>On reprend une façon de faire, jamais le contenu de quelqu'un d'autre. C'est aussi ce qui te rendra reconnaissable : personne n'aura exactement tes signatures.</p></div>''')


def phone_settings():
    return '''<div class="note"><h3>Les réglages de ton téléphone</h3><p>Nettoie l'objectif avec un tissu doux, active la grille de l'appareil photo, mets le mode « Ne pas déranger » et <b>verrouille la mise au point et la lumière</b> (appui long sur l'écran) pour que l'image ne change pas pendant la prise. Ne zoome jamais avec les doigts : rapproche-toi.</p></div>'''


REL = {
    "R": ["Zoom de tuto", "Pause + annotations", "Accéléré / ralenti", "B-roll", "Bulle de pensée", "Raccord sur le geste"],
    "A": ["Écran vert", "Couleur isolée", "Le manège", "Le cube", "L'éventail", "La spirale", "Le tunnel"],
}
REL_LABEL = {"F": "✓ Fiable", "R": "Repères", "A": "Avancé"}


def rel_of(name):
    for k, names in REL.items():
        if name in names:
            return k
    return "F"


def tcard(i, t):
    fn, name, pour, desc, prompt = t
    r = rel_of(name)
    return (f'<div class="tcard">{fn()}<div><span class="for {pour}">{pour}</span><span class="rel {r}">{REL_LABEL[r]}</span>'
            f'<h3><span class="idx">{i:02d}</span>{name}</h3><p>{desc}</p></div>'
            f'<div class="tp"><b>À COPIER-COLLER</b>{prompt}</div></div>')


def types():
    T = [tcard(i + 1, t) for i, t in enumerate(I.TYPES)]
    lab = "Acte II · Créer · Les types de montage"
    out = page(kicker("07", "Acte II · Créer · Le cœur du guide") + '''
  <h1>Les 26 types <span class="hl">de montage</span></h1>
  <p class="lead">Voici tous les styles de montage que tu peux demander à Claude. Pour chacun : à quoi il ressemble, quand l'utiliser, et la phrase exacte à ajouter à ton message de montage.</p>
  <div class="grid3" style="margin-bottom:5mm">
    <div class="card"><span class="tag">Facecam</span><p>Pour les vidéos où tu parles face caméra.</p></div>
    <div class="card"><span class="tag" style="background:#E6EEF0">Faceless</span><p>Pour les vidéos sans visage.</p></div>
    <div class="card"><span class="tag">Les deux</span><p>Fonctionne quel que soit ton format.</p></div>
  </div>
  <p style="font-size:9pt;margin:-1mm 0 4mm"><span class="rel F" style="margin:0 1mm 0 0">✓ Fiable</span> marche dès le premier essai · <span class="rel R" style="margin:0 1mm">Repères</span> donne-lui les moments ou les zones exacts · <span class="rel A" style="margin:0 1mm">Avancé</span> rendu plus long, à tester avec un aperçu court</p>
  <div class="tgrid">''' + "".join(T[0:2]) + '''</div>
  <div class="note" style="margin-top:5mm"><h3>Le bon dosage</h3><p>Trois ou quatre types par vidéo, pas plus. Un montage qui en fait trop fatigue autant qu'un montage trop plat.</p></div>''')
    for k in range(2, 26, 4):
        out += page(kicker("07", lab) + f'<div class="tgrid">{"".join(T[k:k+4])}</div>')
    out += page(kicker("07", lab) + '''
  <h1>Les combinaisons <span class="hl">gagnantes</span></h1>
  <p class="lead">Tu n'as pas besoin de tout connaître par cœur. Pars d'un de ces six combos, puis ajuste selon ta vidéo.</p>
  <div class="combo">
    <div class="card"><span class="tag">Conseil face caméra</span><p>Jump cut + zoom éclair + sous-titres karaoké + mot géant.</p></div>
    <div class="card"><span class="tag">Démo de produit</span><p>Hook avant / après + accéléré + B-roll + trait de lecture.</p></div>
    <div class="card"><span class="tag">Tutoriel</span><p>Image dans l'image + zoom de tuto + pause et annotations.</p></div>
    <div class="card"><span class="tag">Vidéo inspirante</span><p>Texte tapé en direct + cartes animées + transition swipe entre les parties.</p></div>
    <div class="card"><span class="tag">Coulisses & quotidien</span><p>Format cinéma + glissement panoramique + raccord sur le geste.</p></div>
    <div class="card"><span class="tag">Preuve & résultats</span><p>Capture qui défile + anneau de score + couleur isolée sur le produit.</p></div>
  </div>
  <div class="dark" style="margin-top:6mm"><h3>Crée ton propre combo</h3><p>Quand une combinaison marche bien sur une vidéo, donne-lui un nom et ajoute-la à ta fiche de style. La fois suivante, il te suffira d'écrire : <i>« Monte avec mon combo Coulisses. »</i></p></div>''')
    return out


def carrousels():
    import carrousels as C
    K = lambda sub: kicker("Bonus", "Acte II · Créer · Les carrousels 3D" + sub)
    T = [tcard(i + 1, t) for i, t in enumerate(C.STYLES)]
    p1 = page(K("") + """
  <h1>Les carrousels <span class="hl">en 3D</span></h1>
  <p class="lead">Tes images tournent dans l'espace, comme sur un présentoir. Ce mouvement continu attire l'œil dès la première seconde, et il montre plusieurs visuels en un seul plan : tes produits, tes résultats, l'intérieur de ton guide.</p>
  <h2>Ce qui se passe en coulisses</h2>
  <p>Il n'y a pas de logiciel 3D derrière : Claude calcule, avec du code, la position et la perspective de chaque image pour chaque instant de la vidéo, puis assemble le tout. C'est pour ça qu'un carrousel prend un peu plus de temps qu'un montage classique, et qu'un aperçu court avant le rendu complet fait gagner beaucoup de temps.</p>
  <h2>Ce que tu prépares</h2>
  <div class="grid3">
    <div class="card"><span class="tag">Les images</span><p>4 à 8 visuels nets, tous au même format. Plus ils sont grands, plus le rendu est propre.</p></div>
    <div class="card"><span class="tag">Le fond</span><p>Une couleur unie de ta fiche de style. Un fond sombre fait ressortir la profondeur.</p></div>
    <div class="card"><span class="tag">Le texte</span><p>Une phrase fixe au-dessus du carrousel. Elle ne tourne pas : elle doit rester lisible.</p></div>
  </div>
  <h2>Ce qui fait vendre</h2>
  <div class="grid2">
    <div class="card"><span class="tag">L'intérieur de ton produit</span><p>Les pages de ton guide ou de tes templates qui défilent en 3D : on voit ce qu'on achète.</p></div>
    <div class="card"><span class="tag">Les retours clients</span><p>Des captures de messages et d'avis qui tournent l'une après l'autre : une preuve qui ne fait pas « liste ».</p></div>
    <div class="card"><span class="tag">Ta collection</span><p>Tous tes produits dans un seul plan, avec le produit phare qui finit de face.</p></div>
    <div class="card"><span class="tag">L'avant / après</span><p>La carte qui se retourne, ou deux faces d'un cube : le résultat se dévoile en un geste.</p></div>
  </div>""")
    p2 = page(K(" · Les 6 styles") + f'<div class="tgrid">{"".join(T[0:4])}</div>')
    p3 = page(K(" · Les 6 styles") + f'<div class="tgrid">{"".join(T[4:6])}</div>' + """
  <h2>Les réglages qui font la différence</h2>
  <table>
    <tr><th>Réglage</th><th>Ce qui marche</th></tr>
    <tr><td>Vitesse</td><td>Un tour complet en 4 à 6 secondes. Plus vite, on n'a pas le temps de voir les images.</td></tr>
    <tr><td>Temps d'arrêt</td><td>Une courte pause quand chaque image passe de face : c'est là qu'on la lit.</td></tr>
    <tr><td>Profondeur</td><td>Une ombre au sol et des images du fond légèrement assombries donnent le relief.</td></tr>
    <tr><td>Boucle</td><td>La dernière position rejoint la première : la vidéo tourne sans fin, et se revoit.</td></tr>
    <tr><td>Fluidité</td><td>Si le mouvement saccade, demande ce carrousel en 60 images par seconde.</td></tr>
  </table>""")
    p4 = page(K(" · De A à Z") + """
  <h1>Ton carrousel, <span class="hl">de A à Z</span></h1>
  <p class="lead">Joins tes images dans une nouvelle conversation de ton projet, puis envoie ce message en remplaçant ce qui est entre crochets.</p>
  <div class="prompt">Crée un carrousel 3D vertical (1080 × 1920) avec les <span class="f">[6]</span> images jointes,
dans l'ordre où je les ai envoyées.
Style : <span class="f">[manège / cube / carte qui se retourne / éventail / spirale / tunnel]</span>.
Fond : <span class="f">[couleur de ma fiche de style]</span>, avec une ombre douce au sol.
Texte fixe en haut, hors des zones cachées par TikTok : « <span class="f">[ta phrase]</span> ».
Durée : <span class="f">[8]</span> secondes, en boucle parfaite (la fin rejoint le début).
Mouvement fluide, avec une courte pause quand chaque image est de face.
Garde les proportions de chaque image, sans les étirer.
Commence par un aperçu de 3 secondes en qualité réduite. Quand je valide,
lance le rendu complet.</div>
  <h2>Si le résultat ne te plaît pas</h2>
  <table>
    <tr><th>Ce que tu vois</th><th>Ce que tu fais</th></tr>
    <tr><td>Images floues</td><td>Renvoie des fichiers plus grands, au moins 1080 pixels de large.</td></tr>
    <tr><td>Ça tourne trop vite</td><td>Donne la durée d'un tour complet : « un tour en 6 secondes ».</td></tr>
    <tr><td>Images déformées</td><td>Rappelle : « garde les proportions d'origine, sans étirer ».</td></tr>
    <tr><td>Mouvement saccadé</td><td>Demande le rendu en 60 images par seconde.</td></tr>
    <tr><td>Rendu très long</td><td>Réduis le nombre d'images, ou valide d'abord un aperçu court.</td></tr>
  </table>
  <div class="dark"><h3>Où le placer dans ta vidéo</h3><p>En ouverture, il sert de hook visuel pendant que tu poses ta question. En fin de vidéo, il présente ton produit pendant ton appel à l'action. Évite le milieu : il couperait le fil de tes explications.</p></div>""")
    return p1 + p2 + p3 + p4


def exemples():
    K = lambda sub: kicker("Exemple", "Acte III · Monter · Deux vrais montages" + sub)
    def shot(img, tc, title, txt, w="40mm"):
        return (f'<div class="shot" style="width:{w}"><img src="captures/{img}.jpg" alt=""><span class="tc">{tc}</span>'
                f'<h3>{title}</h3><p>{txt}</p></div>')
    p1 = page(K("") + """
  <h1>Deux vrais montages, <span class="hl">de A à Z</span></h1>
  <p class="lead">Voici deux vidéos faceless que j'ai montées avec Claude, avec cette méthode. Pour chaque moment clé : ce que tu vois, et le type de montage du chapitre 07 qui le produit.</p>
  <h2 style="margin-top:3mm">Exemple 1 · « Dimanche soir »</h2>
  <div class="shots">""" +
      shot("moka_1_hook", "0:04", "Le hook", "Fond moka foncé, mot clé géant, horloge animée. Sous-titres karaoké en bas.") +
      shot("moka_2_semaine", "0:12", "La solution", "Étiquettes jour par jour qui entrent une à une, capture de l'appli dans un téléphone.") +
      shot("moka_3_resultat", "0:21", "Le résultat", "Photo détourée sur fond clair, étoiles et petit objet décoratif.") +
      shot("moka_4_cta", "0:28", "L'appel à l'action", "« Écris HOOKLY en commentaire » en grand, pluie de confettis.") + """
  </div>
  <div class="fiche"><span><b>Durée</b> 29 s</span><span><b>Poids</b> 4,2 Mo</span><span><b>Palette</b> moka & beige, touche bordeaux #6B1E2B</span><span><b>Structure</b> avant → solution → résultat → action</span></div>
  <h2>Les types de montage utilisés</h2>
  <div class="chips"><span>Mot géant</span><span>Sous-titres karaoké</span><span>Vidéo + liste cochée</span><span>Capture dans un téléphone</span><span>Écran vert (détourage)</span><span>Bruitages générés par code</span></div>
  <div class="note"><h3>Ce que montre cet exemple</h3><p>Aucun plan filmé : tout part d'une voix off, d'une photo et d'une capture d'appli. Le détourage de la photo, marqué « Avancé » au chapitre 07, a fonctionné ici. Teste-le toujours d'abord sur un aperçu court.</p></div>""")
    p2 = page(K(" · suite") + """
  <h2 style="margin-top:0">Exemple 2 · « Première vente »</h2>
  <div class="shots two">""" +
      shot("vente_1_hook", "0:06", "Le hook", "Question en deux niveaux (petite phrase en italique, puis « 1RE VENTE » en géant), pastille « chaque soir », téléphone vide « Nouveau post » : la page blanche, en image. Un personnage illustré réagit en bas.", "52mm") +
      shot("vente_2_stop", "0:13", "La bascule", "Le message change de ton : « STOP », puis « arrête d'improviser ton contenu au jour le jour ». Les textes se croisent en fondu pour marquer le tournant.", "52mm") + """
  </div>
  <div class="fiche"><span><b>Durée</b> 34 s</span><span><b>Poids</b> 4,3 Mo</span><span><b>Palette</b> rose poudré, accent fuchsia</span><span><b>Structure</b> question → problème → bascule → solution</span></div>
  <h2>Ce que ces deux montages ont en commun</h2>
  <div class="grid2">
    <div class="card"><span class="tag">Une fiche par série</span><p>Même mise en page, couleurs différentes : chaque série (moka, poudre) a sa propre fiche de style.</p></div>
    <div class="card"><span class="tag">Titres sur deux niveaux</span><p>Une petite phrase en italique, puis le mot clé en très grand. On comprend le sujet en une seconde.</p></div>
    <div class="card"><span class="tag">Sous-titres à place fixe</span><p>Toujours dans une étiquette sombre, au centre-bas, hors des zones cachées par TikTok.</p></div>
    <div class="card"><span class="tag">Des fichiers légers</span><p>Environ 4 Mo pour 30 secondes : rapides à télécharger depuis Claude et à publier depuis le téléphone.</p></div>
  </div>""")
    p3 = page(K(" · Reproduis ce style") + """
  <h1>Reproduis <span class="hl">ce style</span></h1>
  <p class="lead">Ce message reprend la structure de l'exemple 1. Joins ta voix off et tes visuels (photo, capture de ton produit), puis remplace ce qui est entre crochets.</p>
  <div class="prompt">Monte une vidéo faceless de <span class="f">[30]</span> secondes avec ma voix off et les visuels joints.
Fond : dégradé <span class="f">[moka foncé → beige]</span> avec une grille fine et de petites étoiles qui scintillent.
Titres sur deux niveaux : une courte phrase en italique à empattements, puis le mot clé en très grand, dans une police condensée.
Sous-titres : 2 à 3 mots dans une étiquette sombre arrondie, au centre-bas, le mot prononcé en <span class="f">[couleur d'accent]</span>.
Déroulé :
0-5 s : le problème, « avant… <span class="f">[situation]</span> », avec <span class="f">[un objet animé, ex. une horloge]</span>.
5-15 s : ma solution, avec des étiquettes qui entrent une à une et la capture de <span class="f">[mon produit]</span> dans un téléphone dessiné.
15-25 s : le résultat, avec <span class="f">[ma photo]</span> détourée sur fond clair.
25-30 s : l'appel à l'action « écris <span class="f">[MOT]</span> en commentaire », avec une pluie de confettis.
Bruitages discrets, générés par code, à chaque apparition de texte.</div>
  <div class="note"><h3>Une série, une fiche</h3><p>Quand un style te plaît, enregistre-le comme une fiche à part dans ton projet (« Fiche Moka », « Fiche Poudre »). Ensuite, il te suffit d'écrire : <i>« Monte cette vidéo avec ma fiche Moka. »</i> Tes séries restent reconnaissables, sans tout réexpliquer.</p></div>
  <div class="dark"><h3>Ce que tu fournis, ce que Claude fait</h3><p>Tu fournis la voix off et les visuels : photos, illustrations, captures de ton produit. Claude s'occupe du reste : fond, animations, titres, sous-titres, bruitages et assemblage final.</p></div>""")
    return p1 + p2 + p3


def main():
    src = (HERE / "guide.src.html").read_text()
    html = (src.replace("{{CHAPITRES_05_06_07}}", facecam() + faceless() + types())
            .replace("{{CHARTE_EXPRESS}}", charte_express())
            .replace("{{CHAPITRE_SON}}", chapitre_son())
            .replace("{{DECODER}}", diagnostic() + decoder())
            .replace("{{CARROUSELS}}", carrousels())
            .replace("{{EXEMPLES}}", exemples()))
    (HERE / "guide.html").write_text(html)
    subprocess.run(["node", str(HERE / "render.js")], check=True)


if __name__ == "__main__":
    main()
