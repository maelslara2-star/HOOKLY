"""Assemble guide.html à partir de guide.src.html et des illustrations, puis exporte le PDF.

Usage : python3 build.py   (nécessite Playwright + Chromium)
"""
import pathlib
import subprocess
import illustrations as I

HERE = pathlib.Path(__file__).parent
FOOT = '<div class="foot"><span>Le studio dans ta poche · Usage personnel · Reproduction et partage interdits</span><span class="pn"></span></div>'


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
        fmt(I.green_screen(), "Écran vert", "Toi devant une capture ou un résultat. Idéal pour les preuves.") +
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
  <h2>La recette de montage facecam</h2>
  <p>Ces quatre types de montage (détaillés au chapitre 07) suffisent à rendre une vidéo parlée dynamique :</p>
  <div class="chips"><span>Jump cut</span><span>Zoom punch-in</span><span>Sous-titres karaoké</span><span>Mots qui pop</span></div>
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
  <h2>La recette de montage faceless</h2>
  <div class="chips"><span>Sous-titres karaoké</span><span>B-roll</span><span>Accéléré / ralenti</span><span>Zoom de tuto</span><span>Cartes animées</span></div>''')
    return a + b


def tcard(i, t):
    fn, name, pour, desc, prompt = t
    return (f'<div class="tcard">{fn()}<div><span class="for {pour}">{pour}</span>'
            f'<h3><span class="idx">{i:02d}</span>{name}</h3><p>{desc}</p></div>'
            f'<div class="tp"><b>À COPIER-COLLER</b>{prompt}</div></div>')


def types():
    T = [tcard(i + 1, t) for i, t in enumerate(I.TYPES)]
    lab = "Acte II · Créer · Les types de montage"
    out = page(kicker("07", "Acte II · Créer · Le cœur du guide") + '''
  <h1>Les 16 types <span class="hl">de montage</span></h1>
  <p class="lead">Voici tous les styles de montage que tu peux demander à Claude. Pour chacun : à quoi il ressemble, quand l'utiliser, et la phrase exacte à ajouter à ton message de montage.</p>
  <div class="grid3" style="margin-bottom:5mm">
    <div class="card"><span class="tag">Facecam</span><p>Pour les vidéos où tu parles face caméra.</p></div>
    <div class="card"><span class="tag" style="background:#E6EEF0">Faceless</span><p>Pour les vidéos sans visage.</p></div>
    <div class="card"><span class="tag">Les deux</span><p>Fonctionne quel que soit ton format.</p></div>
  </div>
  <div class="tgrid">''' + "".join(T[0:2]) + '''</div>
  <div class="note" style="margin-top:5mm"><h3>La règle d'or</h3><p>Trois ou quatre types par vidéo, pas plus. Un montage qui en fait trop fatigue autant qu'un montage trop plat.</p></div>''')
    for k in (2, 6, 10):
        out += page(kicker("07", lab) + f'<div class="tgrid">{"".join(T[k:k+4])}</div>')
    out += page(kicker("07", lab) + f'<div class="tgrid">{"".join(T[14:16])}</div>' + '''
  <h2>Les combinaisons gagnantes</h2>
  <div class="combo">
    <div class="card"><span class="tag">Conseil face caméra</span><p>Jump cut + zoom punch-in + sous-titres karaoké + mots qui pop.</p></div>
    <div class="card"><span class="tag">Démo de produit</span><p>Hook avant / après + accéléré + B-roll + barre de progression.</p></div>
    <div class="card"><span class="tag">Tutoriel</span><p>Image dans l'image + zoom de tuto + pause et annotations.</p></div>
    <div class="card"><span class="tag">Vidéo inspirante</span><p>Texte à l'écran + cartes animées + transition swipe entre les parties.</p></div>
  </div>''')
    return out


def main():
    src = (HERE / "guide.src.html").read_text()
    html = src.replace("{{CHAPITRES_05_06_07}}", facecam() + faceless() + types())
    (HERE / "guide.html").write_text(html)
    subprocess.run(["node", str(HERE / "render.js")], check=True)


if __name__ == "__main__":
    main()
