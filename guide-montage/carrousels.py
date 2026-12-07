"""Chapitre bonus : les carrousels 3D (illustrations + contenu)."""
import illustrations as I

INK, SUN, SUNL, CORAL, GREY, PAPER = I.INK, I.SUN, I.SUNL, I.CORAL, I.GREY, I.PAPER
BG3D = "#2A2327"
PALETTE = [SUN, CORAL, "#8FA9A0", "#CFE0E3", "#F3D9C4", "#B9A6C9"]


def quad(pts, fill, op=1, stroke=INK, sw=1.2):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" opacity="{op}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def floor(y=128, rx=36):
    return f'<ellipse cx="45" cy="{y}" rx="{rx}" ry="7" fill="#000" opacity=".35"/>'


def manege():
    back = quad([(36, 52), (54, 52), (54, 84), (36, 84)], "#B9A6C9", .45)
    left = quad([(8, 56), (26, 50), (26, 104), (8, 98)], "#8FA9A0", .85)
    right = quad([(64, 50), (82, 56), (82, 98), (64, 104)], CORAL, .85)
    front = quad([(27, 44), (63, 44), (63, 112), (27, 112)], SUN, 1, "#fff", 1.6)
    orbit = '<ellipse cx="45" cy="78" rx="40" ry="12" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="3 3" opacity=".5"/>'
    arrow = f'<path d="M20,132 q25,10 50,0 m-5,-4 l5,4 l-6,3" stroke="{SUN}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return I.phone(floor(124) + orbit + back + left + right + front + arrow, bg=BG3D)


def cube():
    top = quad([(45, 40), (75, 52), (45, 64), (15, 52)], "#F3D9C4")
    lf = quad([(15, 52), (45, 64), (45, 112), (15, 100)], SUN)
    rt = quad([(45, 64), (75, 52), (75, 100), (45, 112)], CORAL)
    lbl = I.text(30, 88, "1", 14, INK) + I.text(60, 88, "2", 14, "#fff")
    arrow = f'<path d="M14,124 q31,14 62,0 m-6,-5 l6,5 l-7,3" stroke="{SUN}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return I.phone(floor(126, 30) + top + lf + rt + lbl + arrow, bg=BG3D)


def flip():
    a = quad([(8, 40), (40, 40), (40, 110), (8, 110)], GREY, 1, "#fff", 1.4) + I.text(24, 78, "AVANT", 6.5, INK)
    b = quad([(54, 36), (70, 44), (70, 106), (54, 114)], SUN, 1, "#fff", 1.4)
    c = quad([(70, 44), (84, 40), (84, 110), (70, 106)], "#E8C66A", .6, "#fff", 1)
    arrow = f'<path d="M50,30 q12,-10 26,0 m-5,-4 l5,4 l-6,2" stroke="{CORAL}" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return I.phone(floor(126, 34) + a + b + c + arrow + I.pill(48, 120, 36, 10, SUN, "APRÈS", 6), bg=BG3D)


def coverflow():
    out = ""
    out += quad([(2, 58), (14, 54), (14, 100), (2, 96)], "#B9A6C9", .5)
    out += quad([(76, 54), (88, 58), (88, 96), (76, 100)], "#8FA9A0", .5)
    out += quad([(10, 52), (28, 46), (28, 108), (10, 102)], "#CFE0E3", .85)
    out += quad([(62, 46), (80, 52), (80, 102), (62, 108)], CORAL, .85)
    out += quad([(28, 40), (62, 40), (62, 114), (28, 114)], SUN, 1, "#fff", 1.6)
    refl = '<rect x="28" y="116" width="34" height="14" fill="url(#rf)" opacity=".5"/>'
    grad = '<defs><linearGradient id="rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9B949"/><stop offset="1" stop-color="#E9B949" stop-opacity="0"/></linearGradient></defs>'
    dots = "".join(f'<circle cx="{33+i*6}" cy="142" r="1.8" fill="{SUN if i == 2 else "#fff"}" opacity="{1 if i == 2 else .5}"/>' for i in range(5))
    return I.phone(grad + out + refl + dots, bg=BG3D)


def spirale():
    out = ""
    pts = [(62, 122, 1.0), (28, 104, .9), (60, 84, .8), (32, 66, .7), (58, 50, .6), (38, 36, .5)]
    for i, (x, y, s) in reversed(list(enumerate(pts))):
        w, h = 22 * s, 30 * s
        out += quad([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2 + 2), (x + w / 2, y + h / 2 - 2), (x - w / 2, y + h / 2)],
                    PALETTE[i % len(PALETTE)], .55 + .45 * s, "#fff", 1)
    path = '<path d="M62,122 C10,112 10,98 28,104 C80,92 76,80 60,84 C14,74 16,62 32,66 C72,56 70,46 58,50" fill="none" stroke="#fff" stroke-width=".8" stroke-dasharray="2 2" opacity=".5"/>'
    return I.phone(path + out, bg=BG3D)


def tunnel():
    out = ""
    for i, (m, col) in enumerate([(4, "#B9A6C9"), (14, "#8FA9A0"), (24, CORAL), (33, SUN)]):
        x0, y0, x1, y1 = 6 + m, 14 + m * 1.6, 84 - m, 146 - m * 1.6
        out += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="3" fill="none" stroke="{col}" stroke-width="{3.2 - i*.5}" opacity="{.35 + i*.2}"/>'
    card = quad([(36, 60), (54, 60), (54, 100), (36, 100)], SUN, 1, "#fff", 1.4)
    rays = "".join(f'<line x1="45" y1="80" x2="{x}" y2="{y}" stroke="#fff" stroke-width=".6" opacity=".25"/>' for x, y in [(6, 6), (84, 6), (6, 154), (84, 154)])
    return I.phone(rays + out + card, bg=BG3D)


STYLES = [
    (manege, "Le manège", "Les deux",
     "Tes images sont disposées en cercle et tournent autour d'un axe vertical. Celle de devant est grande et nette, celles du fond s'estompent.",
     "Crée un carrousel 3D en manège avec ces [6] images : elles tournent autour d'un axe vertical, un tour complet en [5] secondes, avec une pause d'une demi-seconde quand chaque image passe de face."),
    (cube, "Le cube", "Les deux",
     "Chaque face du cube porte une image. Il pivote d'un quart de tour à chaque idée : un rythme net, parfait pour une liste.",
     "Place ces [4] images sur les faces d'un cube en 3D. Fais-le pivoter d'un quart de tour à chaque fois que je dis [« ensuite »], avec une ombre douce au sol."),
    (flip, "La carte qui se retourne", "Faceless",
     "Une carte pivote sur elle-même pour révéler son verso. L'effet idéal pour un avant / après ou une question et sa réponse.",
     "Mets [l'image avant] sur le recto d'une carte et [l'image après] sur le verso. À [0:03], retourne la carte en 3D en [0,6] seconde."),
    (coverflow, "L'éventail", "Les deux",
     "L'image du centre est de face, ses voisines sont inclinées sur les côtés, avec un reflet au sol. Elles glissent l'une après l'autre.",
     "Présente ces [5] images en éventail 3D : celle du centre de face, les autres inclinées sur les côtés avec un léger reflet. Fais-les glisser vers la gauche toutes les [1,5] seconde."),
    (spirale, "La spirale", "Faceless",
     "Les images montent en tournant le long d'une hélice, de la plus petite à la plus grande. Spectaculaire pour une collection.",
     "Fais monter ces [6] images le long d'une spirale 3D, en tournant lentement, pour finir sur [la dernière image] de face, en grand."),
    (tunnel, "Le tunnel", "Les deux",
     "Les images arrivent du fond de l'écran et foncent vers toi, une par une. Donne une forte impression de vitesse et d'élan.",
     "Fais arriver ces [5] images du fond de l'écran vers moi, dans un effet de tunnel 3D, une toutes les [1] seconde, la dernière reste affichée."),
]
