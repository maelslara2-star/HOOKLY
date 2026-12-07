"""Plan de lancement TikTok du pack Montage express : 8 vidéos.
Produit lancement-tiktok.md et lancement-tiktok.pdf (style Crème)."""
import html
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
KW = "MONTAGE"

VIDEOS = [
    {"j": "J-3", "titre": "Le teaser : « sans appli de montage »", "but": "Intriguer et montrer le résultat avant d'expliquer.",
     "format": "Faceless · style Moka · 15 à 20 s",
     "hook": "Cette vidéo, je ne l'ai pas montée avec une appli de montage.",
     "script": [
         ("0-3 s", "« Cette vidéo, je ne l'ai pas montée avec une appli de montage. »"),
         ("3-8 s", "« Je n'ai pas touché à une seule timeline. »"),
         ("8-14 s", "« J'ai envoyé mes fichiers, j'ai écrit ce que je voulais… et elle était prête. »"),
         ("14-18 s", "« Je te montre comment très bientôt. Abonne-toi pour ne pas rater ça. »"),
     ],
     "ecran": "« sans appli de montage » en mot géant · « 0 timeline » · « prête à publier »",
     "plans": "3 ou 4 de tes plus belles vidéos déjà montées (extraits de 2 s), ta voix off.",
     "legende": "Je monte toutes mes vidéos autrement 👀 Je te montre bientôt comment. #montagevideo #ia #faceless #produitsdigitaux #astucetiktok",
     "cta": "Abonne-toi pour la suite.",
     "prompt": "Monte une vidéo faceless de [18] secondes avec ma voix off, dans ma fiche de style Moka.\nEnchaîne ces extraits de mes anciennes vidéos, 2 secondes chacun, dans l'ordre où je les envoie.\nMot géant à 0:03 : « SANS APPLI ». Mot géant à 0:10 : « PRÊTE ».\nSous-titres de 2 à 3 mots au centre-bas.\nTermine sur « Abonne-toi pour la suite » pendant 2 secondes."},
    {"j": "J-2", "titre": "La démonstration express", "but": "Prouver que c'est réel et rapide.",
     "format": "Enregistrement d'écran + ta facecam dans une bulle · 30 à 40 s",
     "hook": "Je te montre comment je monte une vidéo en 3 minutes, depuis mon téléphone.",
     "script": [
         ("0-3 s", "« Je te montre comment je monte une vidéo en 3 minutes, depuis mon téléphone. »"),
         ("3-12 s", "« J'envoie mes fichiers bruts à Claude, dans mon espace de montage. »"),
         ("12-22 s", "« Je colle une seule phrase : ce que je veux, le hook, les sous-titres. »"),
         ("22-32 s", "« Et voilà le résultat. » (montre la vidéo finale)"),
         ("32-38 s", "« Je prépare un guide pour t'apprendre à faire pareil. Écris " + KW + " en commentaire si ça t'intéresse. »"),
     ],
     "ecran": "Étape 1 / 2 / 3 · « 3 minutes » · « " + KW + " en commentaire »",
     "plans": "Une capture vidéo de ton écran pendant que tu envoies tes fichiers et ta phrase dans Claude, puis la vidéo finale. Ta facecam pour la bulle.",
     "legende": "Mon montage en 3 minutes, sans logiciel 🎬 Écris " + KW + " si tu veux apprendre. #montagevideo #claude #ia #tutotiktok",
     "cta": "Écris " + KW + " en commentaire.",
     "prompt": "Mets mon enregistrement d'écran en plein cadre et ma facecam dans une bulle ronde, en bas à droite.\nZoome sur la zone où je clique à chaque étape, puis dézoome. Ajoute « Étape 1, 2, 3 ».\nAccélère ×4 les moments d'attente.\nÀ la fin, affiche la vidéo finale en plein écran pendant 6 secondes.\nDernier écran : « Écris " + KW + " en commentaire »."},
    {"j": "J-1", "titre": "Les coulisses du guide", "but": "Créer l'attente et récolter les commentaires.",
     "format": "Faceless · carrousel 3D en manège · 15 s",
     "hook": "Demain, je sors le guide que tout le monde me demande.",
     "script": [
         ("0-3 s", "« Demain, je sors le guide que tout le monde me demande. »"),
         ("3-10 s", "« Comment je monte mes vidéos TikTok avec Claude, en facecam ou en faceless. »"),
         ("10-15 s", "« Prix spécial les 7 premiers jours. Écris " + KW + " pour être prévenue. »"),
     ],
     "ecran": "« Demain » · « Montage express avec Claude » · « prix spécial 7 jours »",
     "plans": "6 captures de pages du guide (couverture, 26 types, carrousels, exemples, kit).",
     "legende": "Demain 🤫 Écris " + KW + " pour être prévenue en premier. #produitsdigitaux #montagevideo #ia #mamanentrepreneure",
     "cta": "Écris " + KW + " pour être prévenue.",
     "prompt": "Crée un carrousel 3D en manège avec ces [6] captures de mon guide : elles tournent autour d'un axe vertical, un tour complet en [6] secondes, avec une pause d'une demi-seconde quand chaque image passe de face.\nFond : ma fiche de style Moka.\nTexte fixe en haut : « Demain ».\nAjoute ma voix off et des sous-titres de 2 à 3 mots au centre-bas.\nDurée : 15 secondes."},
    {"j": "Jour J", "titre": "L'annonce", "but": "Ouvrir les ventes avec ton histoire.",
     "format": "Facecam · style de ta fiche · 40 à 50 s",
     "hook": "En congé maternité, j'ai appris à monter mes vidéos autrement. Aujourd'hui, je te donne ma méthode.",
     "script": [
         ("0-4 s", "« En congé maternité, j'ai appris à monter mes vidéos autrement. Aujourd'hui, je te donne ma méthode. »"),
         ("4-14 s", "« Avec un bébé, je n'avais pas des heures pour le montage. Alors je fais tout avec Claude : j'envoie mes fichiers, j'écris ce que je veux, il monte. »"),
         ("14-28 s", "« J'ai tout mis dans un guide : ta première vidéo en 15 minutes, 26 types de montage illustrés, les carrousels 3D, et mes vraies vidéos décortiquées. »"),
         ("28-38 s", "« Et dans le pack, il y a le kit copier-coller : toutes les phrases, avec un bouton Copier sur ton téléphone. »"),
         ("38-46 s", "« Pendant 7 jours, le pack est à 29 € au lieu de 39 €. Le lien est dans ma bio. »"),
     ],
     "ecran": "« 15 minutes » · « 26 types de montage » · « 29 € pendant 7 jours » · « lien en bio »",
     "plans": "Ta facecam. 2 ou 3 plans de coupe : les pages du guide, la page web du kit sur ton téléphone.",
     "legende": "Il est là 🎉 Ma méthode pour monter tes vidéos TikTok avec Claude. 29 € pendant 7 jours, lien en bio. #produitsdigitaux #montagevideo #claude #mamanentrepreneure #businessenligne",
     "cta": "Lien en bio, 29 € pendant 7 jours.",
     "prompt": "Monte cette vidéo facecam en suivant ma fiche de style.\n- Coupe les silences, les hésitations et les phrases ratées (garde la dernière version).\n- Hook à l'écran pendant les 2 premières secondes : « Ma méthode de montage, enfin dispo »\n- Pendant que je parle du guide (vers 0:14), remplace l'image par ces plans de coupe, 2 secondes chacun.\n- Mot géant à [0:40] : « 29 € ».\n- Sous-titres au niveau du menton. Voici mon script pour l'orthographe : [colle ton script]\n- Dernier écran : « Lien en bio » pendant 1,5 seconde."},
    {"j": "J+1", "titre": "Une phrase offerte", "but": "Donner de la valeur gratuitement et montrer le kit en action.",
     "format": "Enregistrement d'écran · texte à l'écran · 20 à 30 s",
     "hook": "Copie cette phrase, colle-la dans Claude, et regarde ce qui arrive à ta vidéo.",
     "script": [
         ("0-3 s", "« Copie cette phrase, colle-la dans Claude, et regarde ce qui arrive à ta vidéo. »"),
         ("3-10 s", "Montre la phrase : « Fais surgir en très gros, au centre de l'écran, les mots : [mot 1], [mot 2], une demi-seconde chacun. »"),
         ("10-20 s", "« Avant… après. » (montre les deux versions)"),
         ("20-26 s", "« Il y en a 84 comme ça dans mon kit, avec un bouton Copier. Lien en bio. »"),
     ],
     "ecran": "La phrase en entier, lisible au moins 3 secondes · « AVANT » / « APRÈS »",
     "plans": "Une vidéo brute, la même vidéo après la phrase « mot géant », une capture de la page web du kit.",
     "legende": "Une phrase, un effet 🔥 Garde-la pour ta prochaine vidéo. #montagevideo #claude #ia #astucetiktok",
     "cta": "Enregistre la vidéo, lien en bio pour les 84 phrases.",
     "prompt": "Divise l'écran horizontalement : la vidéo 1 au-dessus avec « AVANT », la vidéo 2 en dessous avec « APRÈS ».\nAvant cela, affiche cette phrase en texte tapé en direct pendant 4 secondes : « [la phrase du mot géant] ».\nSous-titres de 2 à 3 mots, le mot prononcé en couleur d'accent.\nDernier écran : « 84 phrases · lien en bio »."},
    {"j": "J+3", "titre": "Les questions qu'on me pose", "but": "Lever les freins à l'achat.",
     "format": "Faceless · texte à l'écran · style Poudre · 20 à 25 s",
     "hook": "« Mais je n'y connais rien en montage… »",
     "script": [
         ("0-4 s", "« Mais je n'y connais rien en montage… » → « Justement : tu décris, Claude monte. »"),
         ("4-9 s", "« Ça marche sur téléphone ? » → « Oui, et le kit a un bouton Copier sur chaque phrase. »"),
         ("9-15 s", "« Facecam ou faceless ? » → « Les deux, avec des modèles pour chacun. »"),
         ("15-21 s", "« Il faut payer Claude ? » → « Vérifie que la création de fichiers est disponible sur ton offre. »"),
         ("21-25 s", "« Il reste [4] jours à 29 €. Lien en bio. »"),
     ],
     "ecran": "Chaque question dans une bulle, la réponse en dessous en fuchsia · pastille « STOP » sur la première",
     "plans": "Aucun : vidéo uniquement en texte à l'écran, avec ta voix off si tu veux.",
     "legende": "Tes questions, mes réponses 💬 Il reste [4] jours au prix de lancement. #produitsdigitaux #montagevideo #ia #faq",
     "cta": "Lien en bio, prix de lancement.",
     "prompt": "Crée une vidéo verticale de [25] secondes, sans tournage, dans ma fiche de style Poudre, avec ces questions et réponses, une paire par écran :\n[question 1] / [réponse 1]\n[question 2] / [réponse 2]\n[question 3] / [réponse 3]\n[question 4] / [réponse 4]\nLa question apparaît dans une bulle, la réponse arrive en dessous mot par mot, en fuchsia. Chaque écran reste lisible au moins 4 secondes.\nPastille « STOP » sur la première question.\nDernier écran : « Il reste [4] jours à 29 € · lien en bio »."},
    {"j": "J+5", "titre": "Une vidéo, trois ambiances", "but": "Montrer les bonus du pack (les fiches d'ambiance).",
     "format": "Faceless · grille ou enchaînement · 20 s",
     "hook": "La même vidéo, trois styles différents, en changeant une seule phrase.",
     "script": [
         ("0-3 s", "« La même vidéo, trois styles différents, en changeant une seule phrase. »"),
         ("3-9 s", "« Version Moka : chaleureuse, cosy. »"),
         ("9-14 s", "« Version Poudre : douce, avec du fuchsia. »"),
         ("14-18 s", "« Version Minimal : nette, directe. »"),
         ("18-22 s", "« Les 5 fiches d'ambiance sont dans le pack. Lien en bio. »"),
     ],
     "ecran": "« MOKA » · « POUDRE » · « MINIMAL » en mot géant au début de chaque version",
     "plans": "La même vidéo montée 3 fois, avec les fiches Moka, Poudre et Minimal du kit.",
     "legende": "Choisis ton ambiance ☕️🌸🖤 Laquelle te ressemble ? #montagevideo #ia #branding #produitsdigitaux",
     "cta": "Dis-moi en commentaire ta préférée, lien en bio.",
     "prompt": "Divise l'écran en 3 bandes verticales. Remplis-les une par une avec ces 3 versions de ma vidéo, au rythme de ma voix, puis montre les trois ensemble 2 secondes.\nAvant chaque version, mot géant : « MOKA », puis « POUDRE », puis « MINIMAL ».\nSous-titres de 2 à 3 mots au centre-bas.\nDernier écran : « 5 ambiances dans le pack · lien en bio »."},
    {"j": "J+6", "titre": "Le dernier rappel", "but": "Faire passer à l'action avant la fin du prix de lancement.",
     "format": "Facecam courte · 12 à 15 s",
     "hook": "Demain, le pack passe à 39 €.",
     "script": [
         ("0-3 s", "« Demain, le pack passe à 39 €. »"),
         ("3-10 s", "« Aujourd'hui, c'est ta dernière chance de l'avoir à 29 € : le guide, le kit copier-coller et tous les bonus. »"),
         ("10-14 s", "« Le lien est dans ma bio. »"),
     ],
     "ecran": "« DERNIER JOUR » · « 29 € → 39 € demain » · « lien en bio »",
     "plans": "Ta facecam. Un plan de coupe de la vignette du pack.",
     "legende": "Dernier jour à 29 € ⏳ Demain le pack passe à 39 €. Lien en bio. #produitsdigitaux #montagevideo #claude",
     "cta": "Lien en bio, avant ce soir minuit.",
     "prompt": "Monte cette vidéo facecam en suivant ma fiche de style.\n- Coupe les silences et les phrases ratées.\n- Mot géant à 0:00 : « DERNIER JOUR ».\n- À [0:06], remplace l'image par la vignette du pack pendant 2 secondes, avec un zoom lent.\n- Barre « 29 € → 39 € demain » en haut de l'écran pendant toute la vidéo.\n- Dernier écran : « Lien en bio » pendant 1,5 seconde."},
]

AVANT = [
    "Ta boutique Beacons est prête, l'achat test est fait, et le lien Beacons est dans ta bio TikTok.",
    "Tu as filmé ou rassemblé les plans de J-3, J-2 et J-1 à l'avance.",
    "Le jour J, tu bloques 30 minutes après la publication pour répondre aux commentaires.",
    "Tu notes ici la date de fin du prix de lancement : J+6 à minuit.",
]

REPONSE = ("Coucou ! 🎬 Le guide est dispo : tout est dans le lien de ma bio. "
           "Le pack est à 29 € jusqu'au [date], avec le kit copier-coller et les bonus. "
           "Dis-moi si tu as une question !")

CONSEILS = [
    ("Le mot clé " + KW, "TikTok n'envoie pas de lien automatiquement. Avant le jour J, réponds simplement « Merci, c'est demain ! ». À partir du jour J, réponds avec le message type ci-dessous et renvoie au lien en bio."),
    ("Heure de publication", "Publie quand ton audience est en ligne : regarde l'onglet « Statistiques » de TikTok, rubrique « Abonnés », pour voir tes meilleures heures."),
    ("Ne promets pas de chiffres", "Parle de temps gagné et de facilité, jamais de vues ou de revenus garantis."),
    ("Les retours clientes", "Si une acheteuse t'envoie sa vidéo ou un message, demande-lui l'autorisation, puis montre-le en story ou dans une vidéo bonus. N'invente jamais un témoignage."),
]


def md():
    o = ["# Ton lancement TikTok · Pack Montage express\n\n*Breyn Digital · 8 vidéos sur 10 jours*\n\n",
         "## Le calendrier\n\n| Jour | Vidéo | Objectif |\n|---|---|---|\n"]
    o += [f"| {v['j']} | {v['titre']} | {v['but']} |\n" for v in VIDEOS]
    o.append("\n## Avant de commencer\n\n" + "".join(f"- [ ] {a}\n" for a in AVANT))
    for i, v in enumerate(VIDEOS, 1):
        o.append(f"\n---\n\n## Vidéo {i} · {v['j']} · {v['titre']}\n\n**Objectif :** {v['but']}\n\n**Format :** {v['format']}\n\n**Hook :** {v['hook']}\n\n**Script :**\n\n")
        o += [f"- **{t}** {s}\n" for t, s in v["script"]]
        o.append(f"\n**Texte à l'écran :** {v['ecran']}\n\n**À préparer :** {v['plans']}\n\n**Appel à l'action :** {v['cta']}\n\n**Légende TikTok :**\n\n```text\n{v['legende']}\n```\n\n**Message de montage à copier dans Claude :**\n\n```text\n{v['prompt']}\n```\n")
    o.append("\n---\n\n## Répondre aux commentaires\n\n```text\n" + REPONSE + "\n```\n\n## Mes conseils\n\n")
    o += [f"- **{t}** : {c}\n" for t, c in CONSEILS]
    return "".join(o)


def e(s):
    return re.sub(r"(\[[^\]]*\])", r'<span class="f">\1</span>', html.escape(s))


CSS = """
@page{size:A4;margin:16mm 16mm 18mm}@page :first{margin:0}
:root{--ink:#161215;--paper:#FBF8F2;--sun:#E9B949;--sunl:#FBF0D3;--coral:#E0603F;--muted:#6A6266;--line:#E6DFD3}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:9.8pt/1.5 Inter,sans-serif;color:var(--ink)}
h1,h2,h3{font-family:Fraunces,Georgia,serif;letter-spacing:-.02em}
.cover{width:210mm;height:297mm;background:var(--paper);padding:22mm 20mm;display:flex;flex-direction:column;justify-content:space-between;break-after:page}
.cover .top{display:flex;justify-content:space-between;font-size:9pt;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:600}
.cover h1{font-size:58pt;line-height:.95;font-weight:900}
.cover h1 span{background:linear-gradient(transparent 55%,var(--sun) 55%,var(--sun) 90%,transparent 90%)}
.cover .sub{font-size:14pt;color:#3a3236;margin-top:8mm;max-width:140mm}
.days{display:flex;gap:2.5mm;flex-wrap:wrap}
.days span{border:1.5px solid var(--ink);border-radius:30px;padding:1.5mm 4.5mm;font-weight:600;font-size:10pt;background:#fff}
.days span.j{background:var(--sun)}
h2{font-size:20pt;font-weight:900;margin:0 0 4mm}
table{width:100%;border-collapse:collapse;margin-bottom:6mm}
th{text-align:left;font-size:8pt;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);border-bottom:2px solid var(--ink);padding:2mm}
td{border-bottom:1px solid var(--line);padding:2.2mm;vertical-align:top}
td:first-child{font-weight:700;white-space:nowrap;color:var(--coral)}
ul.chk{list-style:none}ul.chk li{padding-left:7mm;position:relative;margin-bottom:2mm}
ul.chk li::before{content:"";position:absolute;left:0;top:.3em;width:3.6mm;height:3.6mm;border:1.6px solid var(--ink);border-radius:3px}
.vid{break-before:page}
.vh{display:flex;gap:3mm;align-items:center;margin-bottom:2mm}
.vh .d{background:var(--ink);color:var(--sun);font-weight:800;border-radius:6px;padding:1mm 3mm;font-size:10pt}
.vh .n{font-size:9pt;color:var(--muted);font-weight:600}
.vid h2{margin-bottom:2mm}
.meta{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin:3mm 0 4mm}
.meta div{background:var(--paper);border-radius:10px;padding:3mm 4mm;font-size:9.2pt}
.meta b{display:block;font-size:7.5pt;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin-bottom:.5mm}
.hook{background:var(--sunl);border-left:5px solid var(--sun);border-radius:0 10px 10px 0;padding:3.5mm 4.5mm;font-family:Fraunces,serif;font-size:14pt;font-weight:700;margin-bottom:4mm}
.sc{margin-bottom:4mm}.sc div{display:grid;grid-template-columns:18mm 1fr;padding:1.6mm 0;border-bottom:1px solid var(--line)}
.sc span{font-weight:700;color:var(--coral);font-size:8.8pt}
h3{font-size:11pt;margin:3mm 0 1.5mm}
.p{background:var(--ink);color:#F4EEE6;border-radius:10px;padding:3.5mm 4.5mm;font:8.4pt/1.6 "JetBrains Mono",monospace;white-space:pre-wrap;break-inside:avoid}
.p .f,.f{color:var(--sun)}
.tips div{margin-bottom:3mm}.tips b{font-family:Fraunces,serif;font-size:11pt;display:block}
"""


def to_html():
    rows = "".join(f"<tr><td>{v['j']}</td><td><b>{html.escape(v['titre'])}</b></td><td>{html.escape(v['but'])}</td></tr>" for v in VIDEOS)
    days = "".join(f'<span class="{"j" if v["j"] == "Jour J" else ""}">{v["j"]}</span>' for v in VIDEOS)
    body = [f"""<section class="cover"><div class="top"><span>Breyn Digital</span><span>Brenda|produit digitaux</span></div>
<div><h1>Ton<br>lancement<br><span>TikTok.</span></h1><p class="sub">8 vidéos sur 10 jours pour lancer le pack Montage express : le script, le texte à l'écran, la légende et le message de montage à copier dans Claude.</p></div>
<div class="days">{days}</div></section>
<section><h2>Le calendrier</h2><table><tr><th>Jour</th><th>Vidéo</th><th>Objectif</th></tr>{rows}</table>
<h2>Avant de commencer</h2><ul class="chk">{"".join(f"<li>{html.escape(a)}</li>" for a in AVANT)}</ul></section>"""]
    for i, v in enumerate(VIDEOS, 1):
        sc = "".join(f"<div><span>{t}</span><p>{e(s)}</p></div>" for t, s in v["script"])
        body.append(f"""<section class="vid"><div class="vh"><span class="d">{v['j']}</span><span class="n">Vidéo {i} sur {len(VIDEOS)}</span></div>
<h2>{html.escape(v['titre'])}</h2>
<div class="meta"><div><b>Objectif</b>{html.escape(v['but'])}</div><div><b>Format</b>{html.escape(v['format'])}</div>
<div><b>Texte à l'écran</b>{e(v['ecran'])}</div><div><b>À préparer</b>{html.escape(v['plans'])}</div></div>
<div class="hook">{e(v['hook'])}</div>
<h3>Le script</h3><div class="sc">{sc}</div>
<h3>Légende TikTok · appel à l'action : {html.escape(v['cta'])}</h3><div class="p">{e(v['legende'])}</div>
<h3>Message de montage à copier dans Claude</h3><div class="p">{e(v['prompt'])}</div></section>""")
    tips = "".join(f"<div><b>{html.escape(t)}</b>{html.escape(c)}</div>" for t, c in CONSEILS)
    body.append(f"""<section class="vid"><h2>Répondre aux commentaires</h2><div class="p">{e(REPONSE)}</div>
<h2 style="margin-top:8mm">Mes conseils</h2><div class="tips">{tips}</div></section>""")
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Ton lancement TikTok · Breyn Digital</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,700;9..144,900&family=Inter:wght@400;600;700;800&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{"".join(body)}</body></html>"""


def main():
    (HERE / "lancement-tiktok.md").write_text(md())
    (HERE / "lancement-tiktok.html").write_text(to_html())
    js = """const { chromium } = require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://%s',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'%s',format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
footerTemplate:'<div style="width:100%%;margin:0 16mm;display:flex;justify-content:space-between;font-family:Inter;font-size:6.5pt;letter-spacing:.12em;text-transform:uppercase;color:#9a9195"><span>Ton lancement TikTok · Breyn Digital</span><span class=pageNumber></span></div>'});
await b.close()})();""" % (HERE / "lancement-tiktok.html", HERE / "lancement-tiktok.pdf")
    subprocess.run(["node", "-e", js], check=True)
    print("ok", len(VIDEOS))


if __name__ == "__main__":
    main()
