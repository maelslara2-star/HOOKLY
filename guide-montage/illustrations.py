"""Illustrations SVG du guide : écrans de téléphone stylisés (viewBox 90x160)."""

INK = "#161215"; SUN = "#E9B949"; SUNL = "#FBF0D3"; CORAL = "#E0603F"
PAPER = "#FBF8F2"; WALL = "#EDE6DA"; SKIN = "#E7B99A"; GREY = "#CFC6BA"; MID = "#8C8287"
FONT = "font-family:'Bricolage Grotesque',Inter,sans-serif;font-weight:800"

_uid = [0]


def phone(inner, bg=WALL, w="100%"):
    _uid[0] += 1
    cid = f"c{_uid[0]}"
    return (
        f'<svg class="ill" viewBox="0 0 90 160" width="{w}" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><clipPath id="{cid}"><rect x="3" y="3" width="84" height="154" rx="10"/></clipPath></defs>'
        f'<rect x="1" y="1" width="88" height="158" rx="12" fill="{INK}"/>'
        f'<g clip-path="url(#{cid})"><rect x="3" y="3" width="84" height="154" fill="{bg}"/>{inner}</g>'
        f'<rect x="36" y="6" width="18" height="3.5" rx="1.75" fill="{INK}"/>'
        "</svg>"
    )


def person(cx=45, cy=62, s=1.0, body=INK, head=SKIN):
    r = 13 * s
    return (
        f'<path d="M{cx-30*s},{cy+120*s} L{cx-30*s},{cy+46*s} Q{cx-30*s},{cy+24*s} {cx},{cy+24*s} '
        f'Q{cx+30*s},{cy+24*s} {cx+30*s},{cy+46*s} L{cx+30*s},{cy+120*s} Z" fill="{body}"/>'
        f'<rect x="{cx-5*s}" y="{cy+8*s}" width="{10*s}" height="{18*s}" fill="{head}"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{head}"/>'
        f'<path d="M{cx-r},{cy-1*s} Q{cx-r},{cy-r-3*s} {cx},{cy-r-2*s} Q{cx+r},{cy-r-3*s} {cx+r},{cy-1*s} '
        f'Q{cx+6*s},{cy-8*s} {cx-r},{cy-1*s} Z" fill="{INK}"/>'
    )


def window():
    return (f'<rect x="56" y="18" width="24" height="34" rx="2" fill="{PAPER}" opacity=".9"/>'
            f'<line x1="68" y1="18" x2="68" y2="52" stroke="{WALL}" stroke-width="1.5"/>'
            f'<line x1="56" y1="35" x2="80" y2="35" stroke="{WALL}" stroke-width="1.5"/>')


def text(x, y, t, size=9, fill=INK, anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" style="{FONT}" {extra}>{t}</text>'


def pill(x, y, w, h, fill, label="", size=7, color=INK):
    t = text(x + w / 2, y + h / 2 + size * .36, label, size, color) if label else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="{fill}"/>{t}'


def caption_karaoke(y=118, words=("TROP", "FACILE"), hl=1):
    # largeur approx par mot
    widths = [len(w) * 5.6 + 6 for w in words]
    total = sum(widths) + 3 * (len(words) - 1)
    x = 45 - total / 2
    out = ""
    for i, (w, ww) in enumerate(zip(words, widths)):
        if i == hl:
            out += f'<rect x="{x}" y="{y-10}" width="{ww}" height="13" rx="3" fill="{SUN}"/>'
        out += text(x + ww / 2, y, w, 7, INK if i == hl else "#fff",
                     extra='' if i == hl else f'stroke="{INK}" stroke-width="2.2" paint-order="stroke"')
        x += ww + 3
    return out


def ui_screen(y0=16):
    """Faux écran d'appli (capture / tuto)."""
    return (f'<rect x="8" y="{y0}" width="74" height="10" rx="3" fill="#fff"/>'
            f'<rect x="8" y="{y0+14}" width="74" height="40" rx="4" fill="#fff"/>'
            f'<rect x="13" y="{y0+19}" width="30" height="4" rx="2" fill="{GREY}"/>'
            f'<rect x="13" y="{y0+27}" width="60" height="3" rx="1.5" fill="{GREY}"/>'
            f'<rect x="13" y="{y0+33}" width="52" height="3" rx="1.5" fill="{GREY}"/>'
            f'<rect x="13" y="{y0+43}" width="26" height="7" rx="3.5" fill="{SUN}"/>'
            f'<rect x="8" y="{y0+58}" width="35" height="30" rx="4" fill="#fff"/>'
            f'<rect x="47" y="{y0+58}" width="35" height="30" rx="4" fill="#fff"/>')


def hands_product(y=78, prod=SUN):
    return (f'<rect x="10" y="{y+30}" width="70" height="60" fill="#D8CDBE"/>'
            f'<rect x="30" y="{y}" width="30" height="42" rx="4" fill="{prod}" stroke="{INK}" stroke-width="1.5"/>'
            f'<rect x="35" y="{y+8}" width="20" height="3" rx="1.5" fill="{INK}" opacity=".5"/>'
            f'<ellipse cx="25" cy="{y+30}" rx="9" ry="12" fill="{SKIN}"/>'
            f'<ellipse cx="65" cy="{y+30}" rx="9" ry="12" fill="{SKIN}"/>')


# ---------- les types de montage ----------

def jump_cut():
    clips = ""
    xs = [(8, 16), (27, 12), (42, 18), (63, 19)]
    for x, w in xs:
        clips += f'<rect x="{x}" y="138" width="{w}" height="9" rx="2" fill="{SUN}" stroke="{INK}" stroke-width="1"/>'
    cuts = "".join(f'<line x1="{x}" y1="134" x2="{x}" y2="151" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="2 1.5"/>'
                   for x in (25.5, 40.5, 61.5))
    return phone(window() + person() + f'<rect x="3" y="130" width="84" height="27" fill="{PAPER}"/>' + clips + cuts
                 + text(45, 128, "✂ ✂ ✂", 8, CORAL))


def punch_in():
    br = f'stroke="{SUN}" stroke-width="2.5" fill="none" stroke-linecap="round"'
    return phone(window() + person(cy=56, s=1.3)
                 + f'<path d="M10,22 L10,14 L18,14" {br}/><path d="M72,14 L80,14 L80,22" {br}/>'
                 + f'<path d="M10,138 L10,146 L18,146" {br}/><path d="M72,146 L80,146 L80,138" {br}/>'
                 + pill(28, 134, 34, 11, SUN, "ZOOM 115 %", 6))


def karaoke():
    return phone(window() + person() + caption_karaoke())


def pop_words():
    rays = "".join(f'<line x1="{45+20*c}" y1="{78+20*s}" x2="{45+30*c}" y2="{78+30*s}" stroke="{CORAL}" stroke-width="2" stroke-linecap="round"/>'
                   for c, s in [(1, 0), (-1, 0), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)])
    return phone(window() + person(body="#3A3236") + rays
                 + f'<g transform="rotate(-8 45 82)"><rect x="14" y="70" width="62" height="20" rx="4" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>'
                 + text(45, 85, "GRATUIT", 12) + "</g>")


def split_before_after():
    top = f'<rect x="3" y="3" width="84" height="77" fill="{GREY}"/>' + \
          f'<rect x="22" y="20" width="46" height="46" rx="4" fill="#B5ACA2"/>' + pill(8, 10, 28, 10, INK, "AVANT", 6, "#fff")
    bot = f'<rect x="3" y="80" width="84" height="77" fill="{SUNL}"/>' + \
          f'<rect x="22" y="96" width="46" height="46" rx="4" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>' + \
          f'<path d="M34,120 l7,7 l14,-15" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>' + \
          pill(8, 86, 28, 10, CORAL, "APRÈS", 6, "#fff")
    return phone(top + bot + f'<line x1="3" y1="80" x2="87" y2="80" stroke="{INK}" stroke-width="2"/>')


def green_screen():
    post = (f'<rect x="3" y="3" width="84" height="154" fill="#F4EFE8"/>'
            f'<rect x="9" y="16" width="72" height="62" rx="5" fill="#fff" stroke="{GREY}"/>'
            f'<circle cx="18" cy="26" r="5" fill="{CORAL}"/><rect x="26" y="23" width="30" height="3" rx="1.5" fill="{GREY}"/>'
            f'<rect x="15" y="36" width="60" height="3" rx="1.5" fill="{GREY}"/><rect x="15" y="43" width="52" height="3" rx="1.5" fill="{GREY}"/>'
            + text(45, 66, "+ 1 200 ventes", 9, INK))
    return phone(post + person(cx=45, cy=104, s=.9, body=CORAL))


def broll():
    laptop = (f'<rect x="3" y="3" width="84" height="154" fill="#D8CDBE"/>'
              f'<rect x="16" y="52" width="58" height="38" rx="3" fill="{INK}"/>'
              f'<rect x="20" y="56" width="50" height="30" rx="1" fill="{SUNL}"/>'
              f'<rect x="10" y="90" width="70" height="5" rx="2" fill="#5A5155"/>'
              f'<ellipse cx="66" cy="112" rx="10" ry="6" fill="#fff" stroke="{INK}"/>')
    wave = "".join(f'<rect x="{18+i*5}" y="{136-h/2}" width="3" height="{h}" rx="1.5" fill="{SUN}"/>'
                   for i, h in enumerate([4, 9, 14, 7, 12, 16, 8, 11, 5, 9, 13, 6]))
    return phone(laptop + pill(8, 14, 26, 10, INK, "B-ROLL", 6, SUN)
                 + f'<rect x="12" y="126" width="66" height="20" rx="10" fill="{INK}" opacity=".85"/>' + wave)


def pip():
    return phone(ui_screen() + f'<circle cx="66" cy="132" r="17" fill="{WALL}" stroke="{SUN}" stroke-width="2.5"/>'
                 + f'<clipPath id="pipc"><circle cx="66" cy="132" r="15.5"/></clipPath>'
                 + f'<g clip-path="url(#pipc)">{person(cx=66, cy=130, s=.45)}</g>', bg="#F4EFE8")


def zoom_tuto():
    return phone(ui_screen() + f'<circle cx="32" cy="63" r="20" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                 + f'<rect x="18" y="57" width="28" height="12" rx="6" fill="{SUN}"/>' + text(32, 66, "Clique ici", 6)
                 + f'<line x1="46" y1="77" x2="58" y2="89" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
                 + f'<rect x="14" y="120" width="62" height="16" rx="4" fill="{INK}"/>' + text(45, 131, "Étape 2", 8, SUN),
                 bg="#F4EFE8")


def motion_cards():
    c = ""
    for i, (y, f) in enumerate([(26, "#fff"), (64, SUN), (102, "#fff")]):
        c += (f'<g transform="rotate({-4+i*4} 45 {y+15})"><rect x="14" y="{y}" width="62" height="30" rx="6" fill="{f}" stroke="{INK}" stroke-width="1.5"/>'
              f'{text(24, y+19, str(i+1), 12, CORAL)}<rect x="32" y="{y+10}" width="36" height="4" rx="2" fill="{INK}" opacity=".7"/>'
              f'<rect x="32" y="{y+18}" width="26" height="3" rx="1.5" fill="{INK}" opacity=".35"/></g>')
    arrows = f'<path d="M80,40 q6,20 0,40" stroke="{CORAL}" stroke-width="1.8" fill="none" stroke-dasharray="3 2"/>'
    return phone(c + arrows, bg=PAPER)


def typewriter():
    return phone(text(12, 58, "Arrête de", 11, INK, "start") + text(12, 74, "monter tes", 11, INK, "start")
                 + f'<rect x="10" y="80" width="60" height="16" rx="3" fill="{SUN}"/>' + text(12, 92, "vidéos à la", 11, INK, "start")
                 + text(12, 108, "main", 11, INK, "start") + f'<rect x="41" y="99" width="2.5" height="12" fill="{CORAL}"/>',
                 bg=PAPER)


def top3():
    rows = ""
    for i, (n, w) in enumerate([("3", 40), ("2", 48), ("1", 34)]):
        y = 34 + i * 36
        fill = SUN if n == "1" else "#fff"
        rows += (f'<rect x="10" y="{y}" width="70" height="28" rx="6" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
                 + text(22, y + 21, n, 18, CORAL) + f'<rect x="34" y="{y+10}" width="{w}" height="4" rx="2" fill="{INK}" opacity=".7"/>'
                 f'<rect x="34" y="{y+17}" width="{w-12}" height="3" rx="1.5" fill="{INK}" opacity=".35"/>')
    return phone(text(45, 25, "TOP 3", 10, INK) + rows, bg=PAPER)


def progress():
    return phone(window() + person() + f'<rect x="3" y="3" width="84" height="6" fill="#fff" opacity=".7"/>'
                 + f'<rect x="3" y="3" width="52" height="6" fill="{SUN}"/>'
                 + f'<circle cx="55" cy="6" r="4" fill="{CORAL}"/>' + pill(30, 14, 30, 10, INK, "60 %", 6, SUN))


def annotations():
    return phone(ui_screen() + f'<rect x="3" y="3" width="84" height="154" fill="{INK}" opacity=".12"/>'
                 + f'<ellipse cx="29" cy="62" rx="20" ry="9" fill="none" stroke="{CORAL}" stroke-width="2.5"/>'
                 + f'<path d="M66,118 Q70,92 46,72" stroke="{CORAL}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
                 + f'<path d="M46,72 l8,1 M46,72 l2,8" stroke="{CORAL}" stroke-width="2.5" stroke-linecap="round"/>'
                 + f'<rect x="36" y="120" width="46" height="16" rx="4" fill="{CORAL}"/>' + text(59, 131, "PAUSE ⏸", 7, "#fff"),
                 bg="#F4EFE8")


def speed():
    lines = "".join(f'<line x1="{8}" y1="{y}" x2="{20}" y2="{y}" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" opacity=".5"/>'
                    for y in (86, 96, 106))
    return phone(hands_product() + lines + pill(54, 16, 28, 16, INK, "×4", 10, SUN)
                 + f'<path d="M14,22 a10,10 0 1 1 0,0.1" fill="none" stroke="{INK}" stroke-width="2"/>'
                 + f'<circle cx="24" cy="24" r="10" fill="#fff" stroke="{INK}" stroke-width="2"/><line x1="24" y1="24" x2="24" y2="17" stroke="{INK}" stroke-width="2"/><line x1="24" y1="24" x2="29" y2="26" stroke="{CORAL}" stroke-width="2"/>',
                 bg="#EFE7DC")


def swipe():
    return phone(f'<rect x="3" y="3" width="50" height="154" fill="{WALL}"/>'
                 + f'<rect x="53" y="3" width="34" height="154" fill="{SUNL}"/>'
                 + person(cx=26, cy=62, s=.9)
                 + "".join(f'<line x1="{48+i*2}" y1="{20+i*22}" x2="{62+i*2}" y2="{20+i*22}" stroke="{INK}" stroke-width="2" stroke-linecap="round" opacity=".6"/>' for i in range(6))
                 + f'<rect x="58" y="60" width="24" height="34" rx="4" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>'
                 + f'<path d="M30,140 L60,140 m-6,-5 l6,5 l-6,5" stroke="{CORAL}" stroke-width="2.5" fill="none" stroke-linecap="round"/>')


# ---------- illustrations des chapitres facecam / faceless ----------

def framing():
    grid = "".join(f'<line x1="3" y1="{y}" x2="87" y2="{y}" stroke="{SUN}" stroke-width="1" stroke-dasharray="3 2"/>' for y in (54, 106))
    grid += "".join(f'<line x1="{x}" y1="3" x2="{x}" y2="157" stroke="{SUN}" stroke-width="1" stroke-dasharray="3 2"/>' for x in (31, 59))
    eyes = f'<rect x="6" y="49" width="78" height="10" rx="5" fill="none" stroke="{CORAL}" stroke-width="1.5"/>'
    return phone(window() + person(cy=58) + grid + eyes + pill(17, 140, 56, 11, SUN, "yeux au tiers haut", 6))


def angle(kind):
    if kind == "dessus":
        inner = (f'<rect x="3" y="3" width="84" height="154" fill="#D8CDBE"/>'
                 f'<rect x="22" y="50" width="46" height="60" rx="5" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>'
                 f'<ellipse cx="20" cy="120" rx="10" ry="14" fill="{SKIN}"/><circle cx="72" cy="40" r="10" fill="#fff" stroke="{INK}"/>')
    elif kind == "profil":
        inner = (f'<rect x="3" y="100" width="84" height="57" fill="#D8CDBE"/>'
                 f'<rect x="20" y="56" width="20" height="46" rx="3" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>'
                 f'<rect x="48" y="70" width="26" height="32" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    else:
        inner = (f'<rect x="3" y="3" width="84" height="154" fill="{SUN}"/>'
                 f'<rect x="14" y="40" width="62" height="8" rx="4" fill="{INK}" opacity=".6"/>'
                 f'<ellipse cx="62" cy="112" rx="22" ry="30" fill="{SKIN}"/>')
    return phone(inner, bg=WALL)


# ---------- types 17 à 26 ----------

def checklist():
    rows = ""
    for i, (done, w) in enumerate([(True, 40), (True, 34), (False, 44)]):
        y = 92 + i * 20
        box = (f'<rect x="12" y="{y}" width="11" height="11" rx="2.5" fill="{SUN if done else "#fff"}" stroke="{INK}" stroke-width="1.4"/>'
               + (f'<path d="M14.5,{y+5.5} l3,3 l5,-6" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>' if done else ""))
        rows += box + f'<rect x="28" y="{y+3.5}" width="{w}" height="4" rx="2" fill="{INK}" opacity="{.35 if done else .75}"/>'
    top = (f'<rect x="3" y="3" width="84" height="76" fill="{WALL}"/>' + f'<g transform="translate(0,-8)">{person(cy=40, s=.75)}</g>'
           + f'<rect x="3" y="79" width="84" height="78" fill="{PAPER}"/>')
    return phone(top + rows)


def card_stack():
    c = ""
    for ang, fill, dx in [(-9, GREY, 0), (5, "#fff", 0), (-2, SUN, 0)]:
        c += (f'<g transform="rotate({ang} 45 80)"><rect x="{20+dx}" y="48" width="50" height="66" rx="5" fill="{fill}" stroke="{INK}" stroke-width="1.4"/></g>')
    top = (f'<g transform="translate(26,-6) rotate(18 45 80)"><rect x="20" y="48" width="50" height="66" rx="5" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
           f'<circle cx="45" cy="72" r="9" fill="{CORAL}"/><rect x="30" y="92" width="30" height="4" rx="2" fill="{GREY}"/></g>')
    arrow = f'<path d="M58,138 l20,0 m-5,-5 l5,5 l-5,5" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    return phone(c + top + arrow, bg=PAPER)


def long_scroll():
    page = ""
    for i in range(7):
        y = 8 + i * 22
        page += (f'<rect x="10" y="{y}" width="62" height="18" rx="3" fill="#fff"/>'
                 f'<circle cx="18" cy="{y+9}" r="4" fill="{SUN if i % 3 == 0 else GREY}"/>'
                 f'<rect x="26" y="{y+5}" width="36" height="3" rx="1.5" fill="{GREY}"/><rect x="26" y="{y+11}" width="26" height="3" rx="1.5" fill="{GREY}"/>')
    bar = f'<rect x="78" y="10" width="4" height="140" rx="2" fill="{GREY}"/><rect x="78" y="44" width="4" height="34" rx="2" fill="{INK}"/>'
    arrow = f'<path d="M45,150 l0,-16 m-6,6 l6,-6 l6,6" stroke="{CORAL}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
    return phone(page + bar + arrow, bg="#F4EFE8")


def grid4():
    cells = [(6, 20, SUN), (46, 20, CORAL), (6, 84, INK), (46, 84, None)]
    out = ""
    for x, y, f in cells:
        if f:
            out += f'<rect x="{x}" y="{y}" width="38" height="58" rx="4" fill="{f}"/>'
        else:
            out += f'<rect x="{x}" y="{y}" width="38" height="58" rx="4" fill="none" stroke="{INK}" stroke-width="1.4" stroke-dasharray="3 2.5"/>' + text(x + 19, y + 34, "4", 14, MID)
    return phone(out, bg=PAPER)


def cinema():
    return phone(window() + person() + f'<rect x="3" y="3" width="84" height="36" fill="{INK}"/><rect x="3" y="122" width="84" height="35" fill="{INK}"/>'
                 + text(45, 28, "Chapitre 1", 9, SUN), bg=WALL)


def ring():
    import math
    r, cx, cy = 26, 45, 72
    end = 2 * math.pi * .8 - math.pi / 2
    x2, y2 = cx + r * math.cos(end), cy + r * math.sin(end)
    arc = f'<path d="M{cx},{cy-r} A{r},{r} 0 1 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{SUN}" stroke-width="9" stroke-linecap="round"/>'
    return phone(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREY}" stroke-width="9"/>' + arc
                 + text(cx, cy + 5, "80 %", 13) + text(45, 124, "de clientes", 8, INK) + text(45, 136, "satisfaites", 8, INK), bg=PAPER)


def thought():
    bubble = (f'<ellipse cx="50" cy="26" rx="34" ry="15" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
              f'<circle cx="34" cy="46" r="4" fill="#fff" stroke="{INK}" stroke-width="1.2"/><circle cx="29" cy="54" r="2.5" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
              + text(50, 24, "« encore 3 vidéos", 6.2) + text(50, 32, "à monter… »", 6.2))
    return phone(window() + person(cy=74) + bubble)


def pan():
    land = (f'<g><rect x="-30" y="3" width="150" height="154" fill="#CFE0E3"/><circle cx="72" cy="40" r="12" fill="{SUN}"/>'
            f'<path d="M-30,120 L10,70 L40,105 L70,60 L120,118 L120,157 L-30,157 Z" fill="#8FA9A0"/>'
            f'<path d="M-30,140 L120,128 L120,157 L-30,157 Z" fill="#6E8C82"/></g>')
    arrows = (f'<path d="M14,80 l-7,0 m4,-4 l-4,4 l4,4" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
              f'<path d="M76,80 l7,0 m-4,-4 l4,4 l-4,4" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    return phone(land + arrows + pill(26, 140, 38, 10, INK, "glissement", 5.5, SUN))


def match_cut():
    left = f'<rect x="3" y="3" width="42" height="154" fill="{WALL}"/><rect x="16" y="66" width="20" height="30" rx="3" fill="{GREY}" stroke="{INK}"/>'
    right = f'<rect x="45" y="3" width="42" height="154" fill="{SUNL}"/><rect x="56" y="62" width="22" height="34" rx="3" fill="{SUN}" stroke="{INK}"/>'
    hand = f'<ellipse cx="45" cy="80" rx="16" ry="24" fill="{SKIN}" stroke="{INK}" stroke-width="1.2"/>'
    return phone(left + right + hand + f'<line x1="45" y1="3" x2="45" y2="157" stroke="{CORAL}" stroke-width="1.6" stroke-dasharray="3 2"/>'
                 + pill(22, 132, 46, 11, INK, "raccord invisible", 5.5, SUN))


def color_pop():
    return phone(f'<rect x="10" y="108" width="70" height="49" fill="#B9B4B0"/>'
                 f'<rect x="12" y="30" width="22" height="30" rx="3" fill="#A7A29E"/><circle cx="68" cy="40" r="10" fill="#C9C5C1"/>'
                 f'<rect x="31" y="70" width="28" height="42" rx="4" fill="{SUN}" stroke="{INK}" stroke-width="1.5"/>'
                 f'<ellipse cx="25" cy="104" rx="9" ry="12" fill="#BDB8B4"/><ellipse cx="65" cy="104" rx="9" ry="12" fill="#BDB8B4"/>', bg="#D9D6D3")


TYPES = [
    # (fonction, nom, pour, description, prompt)
    (jump_cut, "Jump cut", "Facecam",
     "Coupes sèches entre les phrases : plus aucun blanc ni hésitation. La base de toute vidéo parlée.",
     "Fais des jump cuts : coupe chaque silence de plus de 0,3 s et chaque phrase ratée."),
    (punch_in, "Zoom éclair", "Facecam",
     "Le cadre se resserre brusquement sur une phrase clé, puis revient. Casse l'effet « plan fixe » et réveille l'attention.",
     "Resserre brusquement le cadre (environ 115 %) sur chaque phrase importante, puis reviens au plan large."),
    (karaoke, "Sous-titres karaoké", "Les deux",
     "Les mots s'affichent au rythme de la voix, le mot prononcé surligné. Indispensable : beaucoup regardent sans le son.",
     "Sous-titres de 1 à 3 mots, le mot prononcé surligné dans ma couleur d'accent."),
    (pop_words, "Mot géant", "Les deux",
     "Un mot fort (un chiffre, « gratuit », « erreur ») surgit en très gros au centre, le temps d'une demi-seconde.",
     "Fais surgir en très gros, au centre de l'écran, les mots : [mot 1], [mot 2], [chiffre], une demi-seconde chacun."),
    (split_before_after, "Avant / après", "Faceless",
     "L'écran coupé en deux : le problème en haut, ton résultat en bas. Le format qui vend le mieux un produit.",
     "Divise l'écran horizontalement : la vidéo 1 au-dessus avec « AVANT », la vidéo 2 en dessous avec « APRÈS »."),
    (green_screen, "Écran vert", "Facecam",
     "Toi détourée devant une capture : un avis client, un résultat, un commentaire. Ta preuve sociale en vidéo.",
     "Détoure-moi et place-moi en bas de l'écran, devant cette capture en arrière-plan."),
    (broll, "B-roll", "Les deux",
     "Des plans d'illustration passent par-dessus ta voix : ton écran, ton bureau, ton produit en main.",
     "Pendant que je parle de [sujet], remplace l'image par ces plans B-roll, 2 s chacun."),
    (pip, "Image dans l'image", "Faceless",
     "Ton écran en plein cadre, ta tête dans une bulle. Parfait pour les tutos : on voit la démo et la personne.",
     "Mets mon enregistrement d'écran en plein cadre et ma facecam dans une bulle ronde, en bas à droite."),
    (zoom_tuto, "Zoom de tuto", "Faceless",
     "La caméra zoome sur le bouton ou la zone dont tu parles. Plus personne ne se perd dans ta démo.",
     "Zoome sur la zone où je clique à chaque étape, puis dézoome. Ajoute « Étape 1, 2, 3… »."),
    (motion_cards, "Cartes animées", "Faceless",
     "Ta voix off illustrée par des cartes qui glissent à l'écran, une par idée. Le style motion design.",
     "Sur ma voix off, crée une carte animée par idée clé, dans mes couleurs, qui glisse depuis le bas."),
    (typewriter, "Texte tapé en direct", "Faceless",
     "Une phrase forte se tape sous les yeux de la personne, comme dans une note de téléphone. Zéro tournage.",
     "Fais apparaître cette phrase comme si je la tapais au clavier en direct, mot clé surligné : « [ta phrase] »."),
    (top3, "Classement Top 3", "Les deux",
     "Un compte à rebours numéroté. On reste jusqu'au n° 1 : excellent pour le temps de visionnage.",
     "Structure la vidéo en Top 3 : un grand numéro animé au début de chaque partie, le n° 1 en couleur d'accent."),
    (progress, "Trait de lecture", "Les deux",
     "Un trait coloré traverse le haut de l'écran du début à la fin. On voit qu'on y est presque, alors on reste.",
     "Trace tout en haut de l'écran un trait coloré qui se remplit de gauche à droite pendant toute la vidéo."),
    (annotations, "Pause + annotations", "Les deux",
     "L'image se fige, un cercle et une flèche montrent le détail important. Comme un prof qui pointe le tableau.",
     "À [0:12], fige l'image 1,5 s et entoure [la zone] avec une flèche dans ma couleur secondaire."),
    (speed, "Accéléré / ralenti", "Faceless",
     "Les gestes répétitifs passent en accéléré, le moment clé en ralenti. Pour les process et les déballages.",
     "Passe les gestes de [0:05] à [0:20] en accéléré ×4, et le moment de [0:22] au ralenti."),
    (swipe, "Transition swipe", "Les deux",
     "Le plan suivant glisse et pousse le précédent. À réserver aux changements de partie, pas à chaque coupe.",
     "Utilise une transition swipe rapide (0,3 s) uniquement entre les grandes parties de la vidéo."),
    (checklist, "Vidéo + liste cochée", "Les deux",
     "Ta vidéo occupe le haut de l'écran ; en dessous, une liste se coche au fur et à mesure de tes explications.",
     "Place ma vidéo dans le tiers supérieur. En dessous, affiche ces points et coche chacun quand j'en parle : [point 1], [point 2], [point 3]."),
    (card_stack, "Pile de photos", "Faceless",
     "Tes images sont empilées comme un paquet de cartes ; celle du dessus s'envole pour révéler la suivante.",
     "Empile ces [4] images comme un paquet de cartes. Toutes les [2] secondes, celle du dessus part sur le côté et dévoile la suivante."),
    (long_scroll, "Capture qui défile", "Faceless",
     "Une longue capture (page de vente, avis, profil) remonte doucement à l'écran, comme si on la parcourait du doigt.",
     "Fais défiler lentement cette longue capture de haut en bas pendant [6] secondes, en gardant le texte net et lisible."),
    (grid4, "Grille qui se remplit", "Faceless",
     "L'écran se divise en 4 cases qui se remplissent l'une après l'autre. Parfait pour montrer une série ou une collection.",
     "Divise l'écran en 4 cases. Remplis-les une par une avec ces plans, au rythme de ma voix, puis montre la grille complète [1] seconde."),
    (cinema, "Format cinéma", "Les deux",
     "Deux bandes sombres en haut et en bas donnent une allure de film. Parfait pour un moment d'émotion ou un récit.",
     "Ajoute deux bandes sombres en haut et en bas pour un rendu cinéma, et écris « [titre] » dans la bande du haut."),
    (ring, "Anneau de score", "Les deux",
     "Un cercle se remplit jusqu'à un pourcentage. Une manière visuelle de montrer un résultat, toujours avec un vrai chiffre.",
     "Affiche un anneau qui se remplit jusqu'à [80] % en [1] seconde, avec « [ton texte] » en dessous."),
    (thought, "Bulle de pensée", "Facecam",
     "Une bulle de BD apparaît au-dessus de ta tête avec ce que tu penses tout bas. Apporte de l'humour et du second degré.",
     "À [0:04], fais apparaître au-dessus de ma tête une bulle de pensée avec « [ta pensée] », pendant [2] secondes."),
    (pan, "Glissement panoramique", "Faceless",
     "L'image glisse doucement d'un bord à l'autre : une simple photo devient un plan qui vit.",
     "Sur cette photo, fais un glissement lent de gauche à droite pendant toute sa durée, recadré en vertical."),
    (match_cut, "Raccord sur le geste", "Les deux",
     "On change de scène pile pendant un mouvement (une main qui passe, un objet qui tourne). Le passage devient invisible.",
     "Enchaîne le plan 1 et le plan 2 au moment exact où [ma main passe devant l'objectif], pour que le changement ne se voie pas."),
    (color_pop, "Couleur isolée", "Faceless",
     "Tout passe en noir et blanc, sauf ton produit qui garde sa couleur. Le regard va droit à l'essentiel.",
     "De [0:03] à [0:06], passe l'image en noir et blanc en ne gardant que la couleur [jaune] de mon produit."),
]
