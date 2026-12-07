"""Le kit copier-coller : toutes les phrases du guide, rangées par situation,
plus les bonus. Produit kit-copier-coller.md (import Notion) et
kit-copier-coller.html, rendu en PDF par render_kit.js.

À lancer après build.py (il relit le fichier texte exporté par le guide)."""
import html
import re
import subprocess
from pathlib import Path

import illustrations as I
import carrousels as C
from build import rel_of, REL_LABEL

HERE = Path(__file__).parent
TXT = HERE / "montage-express-phrases-a-copier.txt"
VERSION = "Version 1 · décembre 2026"


def guide_prompts():
    t = TXT.read_text()
    out = {}
    for m in re.finditer(r"==== (.*?) \(page (\d+)\) ====\n\n(.*?)(?=\n\n====|\n*\Z)", t, re.S):
        out[m.group(1)] = (m.group(3).strip(), int(m.group(2)))
    return out


G = guide_prompts()


def g(title, name=None, note=""):
    text, page = G[title]
    return {"t": name or title, "note": note, "p": text, "ref": f"guide p. {page}"}


# ---------------------------------------------------------------- bonus
FICHES = [
    ("Moka", "Le style de ma série « Dimanche soir ». Chaleureux, cosy, idéal pour parler organisation et routines.",
     """Voici mon style visuel « Moka ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond en dégradé moka foncé (#3B2A22) vers beige (#E8D9C5), accent caramel (#C89B6D), touche bordeaux (#6B1E2B) pour les mots forts.
DÉCOR : grille fine à peine visible et petites étoiles qui scintillent lentement.
POLICES : phrase d'accroche en italique à empattements (ex : Playfair Display Italic), mot clé en très grand dans une police condensée en majuscules (ex : Anton), sous-titres dans une police sans empattement grasse (ex : Inter Bold).
TITRES : sur deux niveaux, une courte phrase en italique au-dessus, le mot clé géant en dessous.
SOUS-TITRES : 2 à 3 mots dans une étiquette sombre arrondie, au centre-bas, le mot prononcé en caramel.
ÉLÉMENTS : étiquettes en forme de pilule qui entrent une à une, captures montrées dans un téléphone dessiné, photo détourée sur fond clair.
RYTHME : posé mais sans temps mort, un nouvel élément toutes les 2 à 3 secondes.
INTERDITS : couleurs vives, néons, transitions tournoyantes.
FIN DE VIDÉO : « écris [MOT] en commentaire » avec une pluie de confettis moka et caramel."""),
    ("Poudre", "Le style de ma série « Première vente ». Doux et féminin, avec un accent qui claque.",
     """Voici mon style visuel « Poudre ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond rose poudré (#F4D6DC), accent fuchsia (#D6337F), texte prune foncé (#3A1F2B).
DÉCOR : grille fine à peine visible et quelques étoiles discrètes.
POLICES : titres dans une police à empattements élégante (ex : DM Serif Display), sous-titres dans une police arrondie et grasse (ex : Poppins SemiBold).
SOUS-TITRES : 2 à 3 mots au centre-bas, le mot prononcé en fuchsia.
ÉLÉMENTS : étiquettes pilules avec un emoji (ex : « 🌙 chaque soir »), une pastille « STOP » pour casser une idée reçue, un personnage illustré, des textes qui se remplacent en fondu enchaîné.
RYTHME : doux, fondus de 0,4 seconde entre les textes.
INTERDITS : noir pur, contours épais, effets brusques.
FIN DE VIDÉO : appel à l'action en fuchsia sur une carte blanche arrondie, pendant 1,5 seconde."""),
    ("Minimal noir & blanc", "Net et direct. Parfait pour les conseils rapides et les vidéos face caméra.",
     """Voici mon style visuel « Minimal ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond blanc cassé (#F7F5F2), texte noir (#111111), une seule couleur d'accent : rouge (#E63946).
POLICES : titres dans une police grotesque très grasse (ex : Archivo Black), sous-titres dans une police sans empattement lisible (ex : Inter SemiBold).
SOUS-TITRES : 1 à 2 mots, en noir sur fond blanc, au centre, le mot important en rouge.
RYTHME : rapide. Coupe chaque silence de plus de 0,25 seconde, zoom éclair sur les phrases clés.
EFFETS AUTORISÉS : mot géant, jump cut, trait de lecture en haut de l'écran.
INTERDITS : dégradés, ombres, plus d'une couleur d'accent, emojis animés.
FIN DE VIDÉO : écran noir avec « Lien en bio » en blanc pendant 1,5 seconde."""),
    ("Pastel doux", "Léger et rassurant. Pour les tutos pas à pas et les audiences qui débutent.",
     """Voici mon style visuel « Pastel ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond lilas clair (#E6DEF7), formes menthe (#CDEBDD) et pêche (#FFD9C2), texte violet très foncé (#2E2A3A).
POLICES : titres et sous-titres dans une police arrondie très grasse (ex : Nunito ExtraBold).
SOUS-TITRES : 2 à 3 mots dans une bulle blanche aux coins très arrondis, au centre-bas.
ÉLÉMENTS : petites formes rondes qui flottent lentement en arrière-plan, numéros d'étape dans des pastilles pêche.
RYTHME : moyen, transitions qui glissent en douceur (0,3 seconde).
INTERDITS : noir pur, angles vifs, sons forts.
FIN DE VIDÉO : « Enregistre cette vidéo pour plus tard » dans une bulle, pendant 2 secondes."""),
    ("Terracotta & lin", "Naturel et chaleureux. Pour le bien-être, la maison, le slow business.",
     """Voici mon style visuel « Terracotta ». Respecte-le dans chaque montage :

FORMAT : vertical 9:16, 1080×1920, 30 images/seconde.
COULEURS : fond lin (#EFE6DA), accent terracotta (#C4673F), touche vert olive (#7A7F4E), texte brun (#2F241E).
DÉCOR : léger grain de papier sur le fond.
POLICES : titres dans une police à empattements chaleureuse (ex : Fraunces), sous-titres dans une police sans empattement simple (ex : Inter Medium).
SOUS-TITRES : une ligne courte en bas, sans fond, le mot prononcé en terracotta.
ÉLÉMENTS : photos dans des cadres aux coins arrondis, glissement lent sur chaque photo.
RYTHME : calme, 3 à 4 secondes par plan, fondus doux.
INTERDITS : couleurs fluo, zooms brusques, transitions rapides.
FIN DE VIDÉO : la dernière image reste 2 secondes avec « [ton appel à l'action] » en terracotta."""),
]

HOOKS = [
    ("Produits digitaux", [
        "J'ai vendu [nombre] [produit] sans jamais montrer mon visage. Je te montre comment.",
        "Ce petit PDF de [nombre] pages m'a rapporté plus que [comparaison].",
        "Ne crée pas ton premier produit digital avant d'avoir vu ça.",
        "3 produits digitaux que tu peux créer ce soir, avec ton téléphone.",
        "Le produit digital le plus simple pour débuter ? Celui-ci.",
        "On ne te dit jamais ça sur la vente de [type de produit].",
        "J'ai créé ce [produit] en [durée]. Voici les coulisses.",
        "Un téléphone et [30] minutes par jour : voilà ce que ça donne.",
    ]),
    ("Maman entrepreneure", [
        "Pendant la sieste de bébé, j'ai [résultat].",
        "En congé maternité, j'ai lancé un business. Voici ma première semaine.",
        "Maman, tu n'as pas besoin de 8 heures par jour pour lancer ton activité.",
        "Ma routine business de maman, en [durée] chrono.",
        "Ce que je fais pendant que bébé dort (et qui me rapporte).",
        "3 choses que j'aurais aimé savoir avant de lancer mon business avec un bébé.",
        "Une notification de vente à 3 h du matin, entre deux biberons.",
        "Je travaille [durée] par jour sur mon business. Voici mon vrai planning.",
    ]),
    ("Business en ligne", [
        "Ta première vente en ligne peut arriver plus vite que tu ne le crois. Voici pourquoi.",
        "L'erreur qui bloquait mes ventes (je l'ai faite pendant [durée]).",
        "3 outils gratuits qui font tourner mon business en ligne.",
        "Pas encore d'audience ? Fais ça avant ta prochaine vidéo.",
        "Ce que [nombre] vues m'ont vraiment rapporté.",
        "Si je repartais de zéro aujourd'hui, je ferais exactement ça.",
        "Toute ma vente se fait sur une seule page. Je te la montre.",
        "Arrête de publier tous les jours. Fais plutôt ça.",
    ]),
]

HOOK_TOOLS = [
    {"t": "Décline un hook en 5 versions", "note": "Pour adapter un hook de la liste à ton sujet.", "ref": "",
     "p": "Voici un hook : « [hook] ». Propose-m'en 5 variantes de moins de 12 mots pour ma vidéo sur [sujet], chacune avec un angle différent (chiffre, question, interdit, histoire, résultat). Quand j'ai choisi, affiche-le en très grand pendant les 2 premières secondes de la vidéo."},
    {"t": "Ma semaine de vidéos", "note": "Pour ne plus jamais te demander quoi publier.", "ref": "",
     "p": "Je vends [ton produit] à [ton audience]. Propose-moi 7 idées de vidéos TikTok pour la semaine : pour chacune, un hook, le format (facecam, faceless ou texte à l'écran), 3 points à dire et l'appel à l'action. Varie les angles : conseil, coulisses, résultat, erreur, question fréquente."},
]


# ---------------------------------------------------------------- structure
def effets():
    out = []
    for fn, name, pour, desc, prompt in I.TYPES:
        out.append({"t": name, "note": f"{pour} · {REL_LABEL[rel_of(name)].replace('✓ ', '')}. {desc}",
                    "p": G[name][0], "ref": f"guide p. {G[name][1]}"})
    return out


def carrousels():
    out = [g("Ton carrousel, de A à Z", "Le message complet", "Choisis ton style, remplace les crochets, envoie tes images.")]
    for fn, name, pour, desc, prompt in C.STYLES:
        out.append({"t": name, "note": desc, "p": G[name][0], "ref": f"guide p. {G[name][1]}"})
    return out


def corrections():
    out = [{"t": "Une demande précise", "note": "Un moment, une action, un résultat attendu. Une demande par ligne.",
            "p": G["Trois demandes bien formulées"][0], "ref": f"guide p. {G['Trois demandes bien formulées'][1]}"}]
    for k, (text, page) in G.items():
        if k.startswith("Diagnostic : "):
            out.append({"t": k.replace("Diagnostic : ", ""), "note": "", "p": text, "ref": f"guide p. {page}"})
    return out


SECTIONS = [
    ("1", "Je prépare mon espace de montage", "À faire au début, puis à enrichir au fil des vidéos.", [
        g("Le mode d'emploi de ton monteur", "Le mode d'emploi de ton monteur",
          "À coller dans les instructions de ton projet « Montage TikTok »."),
        g("Ta fiche de style", "Ta fiche de style (modèle vierge)", "Remplace chaque exemple par tes choix."),
        g("Pas envie de remplir ? Fais-toi interviewer", "Fais-toi interviewer",
          "Claude te pose les questions et rédige ta fiche à ta place."),
    ]),
    ("2", "Je monte une vidéo", "Le message que tu envoies avec tes fichiers, selon ton format.", [
        g("Nettoyer ta voix", "Nettoyer ta voix", "À envoyer avant le montage si ton son n'est pas parfait."),
        g("Modèle facecam", "Vidéo facecam", "Tu parles face caméra."),
        g("Modèle faceless (plans + voix off)", "Vidéo faceless", "Des plans filmés et ta voix off."),
        g("Modèle « texte à l'écran »", "Vidéo texte à l'écran", "Aucun tournage, seulement des phrases."),
        g("La musique : deux options", "Ajouter une musique", "Joins le morceau que tu as le droit d'utiliser."),
        g("Les bruitages, créés pour toi", "Ajouter des bruitages", "Claude les fabrique par code."),
    ]),
    ("3", "Je veux un effet précis", "La phrase à ajouter à ton message de montage. Le niveau indique la fiabilité du résultat : Fiable, Repères (donne des minutages précis) ou Avancé (fais d'abord un essai court).", effets()),
    ("4", "Je crée un carrousel 3D", "Le message complet, puis la phrase propre à chaque style.", carrousels()),
    ("5", "Je corrige un montage", "Ce qui ne va pas, et la phrase qui le règle.", corrections()),
    ("6", "Je m'inspire d'une vidéo", "Pour reprendre un mécanisme qui t'a plu, sans copier.", [
        g("Les 5 questions à se poser", "Analyse une vidéo qui t'a plu", "Glisse une capture ou décris la vidéo."),
        g("Reproduis ce style", "Reproduis mon style « Moka »", "Le message exact de mon exemple « Dimanche soir »."),
    ]),
]

BONUS = [
    ("B1", "Les fiches d'ambiance", "5 fiches de style complètes, prêtes à coller. Les codes couleur sont des points de départ : ajuste-les à ta marque.",
     [{"t": f"Ambiance {n}", "note": d, "p": p, "ref": ""} for n, d, p in FICHES]),
    ("B2", "Les hooks par thème", "24 premières phrases pour tes 2 premières secondes. Remplace les crochets, puis dis-la face caméra ou affiche-la à l'écran.",
     [{"t": f"{th} · {i + 1}", "note": "", "p": h, "ref": "", "hook": th} for th, hs in HOOKS for i, h in enumerate(hs)] + HOOK_TOOLS),
]

INTRO_MD = """Toutes les phrases de **Montage express avec Claude**, rangées selon ce que tu veux faire, plus des bonus réservés au kit.

**Comment l'utiliser**
- Repère ta situation dans le sommaire, copie la phrase avec le bouton de copie du bloc, colle-la dans Claude.
- Remplace tout ce qui est entre crochets [ ] par ton propre cas, puis supprime les crochets.
- Sur Notion : clique sur « Dupliquer » en haut à droite pour avoir le kit dans ton propre espace et y ajouter tes phrases.

**Mises à jour gratuites** : quand le kit s'enrichit (nouveaux effets, nouvelles ambiances), tu reçois la nouvelle version sans rien payer de plus.

*Licence personnelle, non transférable : revente, partage et duplication interdits (détails dans « Ta licence », en fin de kit). Kit indépendant, édité par Breyn Digital, non affilié à Anthropic ni à TikTok.*
"""


LICENCE_MD = """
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
"""


def all_sections():
    return SECTIONS + BONUS


# ---------------------------------------------------------------- markdown
def to_md():
    out = [f"# Le kit copier-coller\n\n*Montage express avec Claude · Breyn Digital · {VERSION}*\n\n", INTRO_MD, "\n## Sommaire\n\n"]
    for n, title, intro, items in all_sections():
        label = f"Bonus {n[1]}" if n.startswith("B") else n
        out.append(f"- **{label}.** {title} ({len(items)})\n")
    for n, title, intro, items in all_sections():
        label = f"Bonus {n[1]} · " if n.startswith("B") else f"{n}. "
        out.append(f"\n---\n\n# {label}{title}\n\n*{intro}*\n")
        theme = None
        for it in items:
            if it.get("hook") and it["hook"] != theme:
                theme = it["hook"]
                out.append(f"\n## {theme}\n")
            if it.get("hook"):
                out.append(f"\n```text\n{it['p']}\n```\n")
                continue
            if theme and not it.get("hook"):
                theme = None
                out.append("\n## Pour aller plus loin\n")
            out.append(f"\n### {it['t']}\n")
            meta = " · ".join(x for x in [it["note"], it["ref"]] if x)
            if meta:
                out.append(f"\n{meta}\n")
            out.append(f"\n```text\n{it['p']}\n```\n")
    out.append(LICENCE_MD)
    out.append("\n---\n\nUne idée de phrase à ajouter au kit ? Écris-moi sur TikTok : **Brenda|produit digitaux**.\n")
    return "".join(out)


# ---------------------------------------------------------------- html / pdf
def esc(s):
    s = html.escape(s)
    return re.sub(r"(\[[^\]]*\])", r'<span class="f">\1</span>', s)


CSS = """
@page { size: A4; margin: 17mm 17mm 20mm; }
@page :first { margin: 0; }
:root{--ink:#161215;--paper:#FBF8F2;--sun:#E9B949;--sun-l:#FBF0D3;--coral:#E0603F;--muted:#6A6266;--line:#E6DFD3}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:Inter,sans-serif;color:var(--ink);font-size:10pt;line-height:1.5}
h1,h2,h3{font-family:"Bricolage Grotesque",Inter,sans-serif;letter-spacing:-.02em}
.cover{width:210mm;height:297mm;background:var(--ink);color:#F4EEE6;padding:20mm 19mm 22mm;display:flex;flex-direction:column;justify-content:space-between;break-after:page}
.cover .top{display:flex;justify-content:space-between;font-size:8pt;letter-spacing:.16em;text-transform:uppercase;color:#bfb5ad}
.cover h1{font-size:54pt;line-height:.95;font-weight:800;margin-bottom:7mm}
.cover h1 span{color:var(--sun)}
.cover .sub{font-size:14pt;line-height:1.45;max-width:150mm;color:#e2d9cf}
.pills{display:flex;gap:3mm;flex-wrap:wrap}
.pills span{border:1.5px solid var(--sun);color:var(--sun);border-radius:30px;padding:1.5mm 5mm;font-weight:600;font-size:9.5pt}
.clip{display:flex;gap:2.5mm;margin-bottom:9mm}
.clip i{display:block;width:16mm;height:22mm;border-radius:3mm;border:2px solid var(--sun)}
.clip i:nth-child(2){background:var(--sun)}.clip i:nth-child(3){border-color:var(--coral);background:var(--coral);transform:rotate(6deg)}
.intro{break-after:page}
.kicker{display:flex;align-items:center;gap:10px;font-weight:600;font-size:8.5pt;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:5mm}
.num{font-family:"Bricolage Grotesque";font-weight:800;font-size:9pt;background:var(--ink);color:var(--sun);border-radius:6px;padding:2px 8px}
h1.t{font-size:28pt;line-height:1.05;font-weight:800;margin-bottom:4mm}
h1.t .hl{background:linear-gradient(transparent 58%,var(--sun) 58%,var(--sun) 92%,transparent 92%)}
.lead{font-size:11.5pt;color:#2c2629;margin-bottom:6mm}
.note{border-left:5px solid var(--sun);background:var(--sun-l);padding:4mm 5mm;border-radius:0 10px 10px 0;margin:4mm 0}
.note p{margin:0 0 1.5mm}.note p:last-child{margin:0}
.toc a{display:grid;grid-template-columns:16mm 1fr auto;padding:2.2mm 0;border-bottom:1px solid var(--line);color:inherit;text-decoration:none;align-items:baseline}
.toc .n{font-family:"Bricolage Grotesque";font-weight:800;font-size:13pt}
.toc .c{font-size:8pt;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.sec{break-before:page}
.item{break-inside:avoid;margin:0 0 5mm}
.item h3{font-size:12pt;font-weight:800;margin-bottom:.8mm;display:flex;gap:2mm;align-items:baseline}
.item h3 .i{color:var(--coral);font-size:9.5pt}
.item .m{font-size:8.8pt;color:var(--muted);margin-bottom:1.8mm}
.item .m b{color:var(--ink);font-weight:600}
.lvl{display:inline-block;font-size:6.6pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:20px;padding:0 6px;border:1.2px solid var(--ink);margin-right:1mm}
.lvl.F{background:#DDF0E1}.lvl.R{background:#fff}.lvl.A{background:#FBE6DF}
.p{background:var(--ink);color:#F4EEE6;border-radius:10px;padding:3.6mm 4.5mm;font-family:"JetBrains Mono",monospace;font-size:8.4pt;line-height:1.6;white-space:pre-wrap}
.p .f{color:var(--sun)}
.theme{font-size:14pt;font-weight:800;margin:6mm 0 2mm;break-after:avoid}
.hooks{display:grid;grid-template-columns:1fr 1fr;gap:2.5mm}
.hooks .p{font-size:8.2pt;padding:3mm 3.8mm;break-inside:avoid}
.lic{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-bottom:4mm}
.lic>div{border:1.5px solid var(--ink);border-radius:12px;padding:4.5mm 5mm;box-shadow:3px 3px 0 var(--ink);background:#fff}
.lic .no{box-shadow:3px 3px 0 var(--coral)}
.lic h3{font-size:12pt;margin-bottom:2mm}
.lic ul{padding-left:4.5mm;font-size:9.6pt}
.lic li{margin-bottom:1.6mm}
.end{break-before:page;text-align:center;padding-top:70mm}
.end h1{font-size:30pt;font-weight:800;margin-bottom:5mm}
.end h1 span{background:var(--sun);padding:0 3mm;border-radius:4px}
"""


def item_html(it, k):
    meta = ""
    note = it["note"]
    lvl = ""
    if " · " in note and note.split(" · ")[0] in ("Facecam", "Faceless", "Les deux"):
        pour, rest = note.split(" · ", 1)
        level, desc = rest.split(". ", 1)
        code = {"Fiable": "F", "Repères": "R", "Avancé": "A"}[level]
        lvl = f'<span class="lvl {code}">{level}</span><b>{pour}</b> · '
        note = desc
    bits = [x for x in [note, it["ref"]] if x]
    if bits or lvl:
        meta = f'<p class="m">{lvl}{html.escape(" · ".join(bits))}</p>'
    return (f'<div class="item"><h3><span class="i">{k:02d}</span>{html.escape(it["t"])}</h3>{meta}'
            f'<div class="p">{esc(it["p"])}</div></div>')


def to_html():
    secs = all_sections()
    toc = "".join(
        f'<a href="#s{n}"><span class="n">{"★" if n.startswith("B") else n}</span>'
        f'<span>{html.escape(t)}</span><span class="c">{len(items)} phrases</span></a>'
        for n, t, intro, items in secs)
    total = sum(len(s[3]) for s in secs)
    body = [f"""
<section class="cover">
  <div class="top"><span>Breyn Digital</span><span>Kit · {VERSION}</span></div>
  <div>
    <div class="clip"><i></i><i></i><i></i></div>
    <h1>Le kit<br><span>copier-<br>coller.</span></h1>
    <p class="sub">Toutes les phrases de « Montage express avec Claude », rangées selon ce que tu veux faire. Tu choisis ta situation, tu copies, tu colles, Claude monte.</p>
  </div>
  <div class="pills"><span>{total} phrases prêtes</span><span>5 fiches d'ambiance</span><span>24 hooks</span><span>Mises à jour offertes</span></div>
</section>
<section class="intro">
  <div class="kicker"><span class="num">Kit</span>Mode d'emploi</div>
  <h1 class="t">Trouve ta situation, <span class="hl">copie, colle.</span></h1>
  <p class="lead">Ce kit accompagne le guide « Montage express avec Claude ». Le guide t'explique le pourquoi ; ici, tu vas droit à la phrase dont tu as besoin.</p>
  <div class="toc">{toc}</div>
  <div class="note"><p><b>Les crochets [ ]</b> : remplace ce qu'ils contiennent par ton propre cas, puis supprime-les.</p>
  <p><b>Sur téléphone</b> : copie depuis la version Notion. Les phrases copiées d'un PDF gardent souvent des retours à la ligne cassés.</p>
  <p><b>Mises à jour gratuites</b> : quand le kit s'enrichit, tu reçois la nouvelle version sans rien payer de plus.</p></div>
  <p class="m" style="font-size:8pt;color:#6A6266;margin-top:4mm">Licence personnelle, non transférable : revente, partage et duplication interdits (détails page « Ta licence »). Kit indépendant, édité par Breyn Digital, non affilié à Anthropic ni à TikTok.</p>
</section>"""]
    for n, title, intro, items in secs:
        is_b = n.startswith("B")
        kick = f'<div class="kicker"><span class="num">{"Bonus" if is_b else n}</span>{"Bonus réservé au kit" if is_b else "Situation " + n}</div>'
        words = title.split(" ")
        h = " ".join(words[:-2]) + f' <span class="hl">{" ".join(words[-2:])}</span>'
        parts = [f'<section class="sec" id="s{n}">{kick}<h1 class="t">{h}</h1><p class="lead">{html.escape(intro)}</p>']
        hooks = [it for it in items if it.get("hook")]
        others = [it for it in items if not it.get("hook")]
        if hooks:
            for th, _ in HOOKS:
                parts.append(f'<h2 class="theme">{th}</h2><div class="hooks">'
                             + "".join(f'<div class="p">{esc(it["p"])}</div>' for it in hooks if it["hook"] == th) + "</div>")
            parts.append('<h2 class="theme">Pour aller plus loin</h2>')
        parts += [item_html(it, k + 1) for k, it in enumerate(others)]
        parts.append("</section>")
        body.append("".join(parts))
    body.append("""<section class="sec"><div class="kicker"><span class="num">©</span>Conditions d'utilisation</div>
<h1 class="t">Ta <span class="hl">licence</span></h1>
<p class="lead">Tu as acheté ce kit pour toi. Voici ce que ta licence te permet, et ce qu'elle exclut.</p>
<div class="lic"><div><h3>Ce que tu peux faire</h3><ul>
<li>Utiliser le kit sur tous tes appareils, et le dupliquer dans ton propre Notion pour ton usage personnel.</li>
<li>Copier ses phrases dans Claude pour monter tes propres vidéos, autant de fois que tu veux : c'est fait pour ça.</li>
<li>Publier et vendre les vidéos que tu montes grâce à lui.</li></ul></div>
<div class="no"><h3>Ce qui est interdit</h3><ul>
<li>Revendre ce kit, en tout ou en partie, à n'importe quel prix.</li>
<li>Le donner, le prêter, l'offrir en bonus ou l'intégrer à un autre produit.</li>
<li>Le dupliquer pour créer un produit similaire : copier, recopier ou reformuler ses phrases, fiches ou hooks pour en faire un kit, un guide, une formation ou un modèle Notion.</li>
<li>Le partager en ligne : groupe, drive, site, réseau social ou messagerie, y compris le lien Notion.</li></ul></div></div>
<div class="note"><p><b>Un exemplaire, une personne</b> : ta licence est personnelle et non transférable. Si quelqu'un veut l'utiliser, envoie-lui plutôt le lien de ma boutique.</p>
<p>Les textes, phrases, fiches et mises en page de ce kit sont la propriété de Breyn Digital et sont protégés par le droit d'auteur. Toute revente, diffusion ou copie non autorisée peut entraîner des poursuites.</p></div>
<p class="m" style="color:#6A6266;font-size:8.6pt">© 2026 Breyn Digital · Tous droits réservés.</p></section>""")
    body.append("""<section class="end"><h1>À toi de <span>monter.</span></h1>
<p class="lead">Une idée de phrase à ajouter au kit ?<br>Écris-moi sur TikTok : <b>Brenda|produit digitaux</b>.</p>
<p class="m" style="color:#6A6266">Brenda · Breyn Digital</p></section>""")
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Le kit copier-coller · Breyn Digital</title>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,800&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{"".join(body)}</body></html>"""


def main():
    md = to_md()
    (HERE / "kit-copier-coller.md").write_text(md)
    (HERE / "kit-copier-coller.html").write_text(to_html())
    n = md.count("```text")
    print(f"phrases dans le kit : {n}")
    subprocess.run(["node", str(HERE / "render_kit.js")], check=True)


if __name__ == "__main__":
    main()
