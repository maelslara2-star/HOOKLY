"""Story de lancement v2 : fond quadrillé + étoiles, 4 palettes."""
from pathlib import Path
HERE = Path(__file__).parent
PAL = {
 "rose":  dict(bg="#F6D9E4", grid="rgba(255,255,255,.55)", ink="#2A1520", acc="#E0247A", card="#fff"),
 "peche": dict(bg="#FCEEE6", grid="rgba(232,160,170,.35)", ink="#2A1520", acc="#E0247A", card="#fff"),
 "lilas": dict(bg="#ECE3F6", grid="rgba(255,255,255,.6)", ink="#241A33", acc="#7B3FE4", card="#fff"),
 "corail":dict(bg="#FFE6DA", grid="rgba(255,255,255,.6)", ink="#2B1A14", acc="#EF5A3C", card="#fff"),
}
STAR = '<svg viewBox="0 0 40 40"><path d="M20 0C21.5 13 27 18.5 40 20C27 21.5 21.5 27 20 40C18.5 27 13 21.5 0 20C13 18.5 18.5 13 20 0Z" fill="{acc}"/></svg>'
HTML = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@1,800;1,900&family=Anton&family=Poppins:wght@600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;position:relative;color:{ink};font-family:Poppins;
 background-color:{bg};background-image:linear-gradient({grid} 2px,transparent 2px),linear-gradient(90deg,{grid} 2px,transparent 2px);background-size:64px 64px;background-position:-2px -2px}
.st{position:absolute}.st svg{width:100%;height:100%;display:block}
.k{position:absolute;top:150px;left:0;right:0;text-align:center}
.k span{display:inline-block;border:3px solid {ink};border-radius:50px;padding:10px 30px;font-weight:700;font-size:30px;background:{card}}
.t1{position:absolute;top:250px;left:0;right:0;text-align:center;font-family:"Playfair Display";font-style:italic;font-weight:900;font-size:120px;line-height:1}
.t2{position:absolute;top:370px;left:0;right:0;text-align:center;font-family:Anton;font-size:230px;line-height:1;color:{acc};letter-spacing:.01em}
.t3{position:absolute;top:625px;left:0;right:0;text-align:center;font-family:"Playfair Display";font-style:italic;font-weight:800;font-size:84px;line-height:1}
.ph{position:absolute;width:300px;height:540px;border-radius:40px;border:10px solid {card};overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.25)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.p1{left:60px;top:860px;transform:rotate(-10deg)}
.p2{right:60px;top:860px;transform:rotate(10deg)}
.pol{position:absolute;left:300px;top:800px;width:480px;background:{card};padding:22px 22px 0;box-shadow:0 30px 60px rgba(0,0,0,.25);transform:rotate(-2deg);z-index:3}
.pol img{width:100%;height:520px;object-fit:cover;object-position:50% 25%;display:block}
.pol p{font-family:"Playfair Display";font-style:italic;font-weight:900;font-size:58px;text-align:center;padding:10px 0 16px}
.stk{position:absolute;right:80px;top:1440px;z-index:4;background:{card};border:3px solid {ink};border-radius:24px;padding:16px 26px;font-weight:700;font-size:34px;transform:rotate(5deg)}
.stk b{color:{acc}}
.cta{position:absolute;left:0;right:0;top:1600px;text-align:center}
.cta span{display:inline-block;background:{acc};color:#fff;font-weight:700;font-size:46px;padding:24px 60px;border-radius:70px}
.who{position:absolute;left:0;right:0;top:1740px;text-align:center;font-weight:700;font-size:34px}
.who small{display:block;font-weight:600;font-size:24px;opacity:.65;margin-top:2px}
</style></head><body>
<div class="st" style="left:80px;top:110px;width:46px;height:46px">{STAR}</div>
<div class="st" style="right:90px;top:220px;width:30px;height:30px">{STAR}</div>
<div class="st" style="left:70px;top:760px;width:28px;height:28px">{STAR}</div>
<div class="st" style="right:70px;top:1380px;width:52px;height:52px">{STAR}</div>
<div class="st" style="left:110px;top:1500px;width:34px;height:34px">{STAR}</div>
<div class="k"><span>Mon guide est enfin là</span></div>
<div class="t1">Montage</div>
<div class="t2">EXPRESS</div>
<div class="t3">avec Claude.</div>
<div class="ph p1"><img src="m1.jpg"></div>
<div class="ph p2"><img src="m2.jpg"></div>
<div class="pol"><img src="selfie2.jpg"><p>Brenda</p></div>
<div class="stk">ta 1re vidéo en <b>15 min</b></div>
<div class="cta"><span>Lien en bio »</span></div>
<div class="who">Brenda | produit digitaux<small>Breyn Digital</small></div>
</body></html>"""
for k, p in PAL.items():
    h = HTML.replace("{STAR}", STAR)
    for a, b in p.items(): h = h.replace("{" + a + "}", b)
    (HERE / f"story-{k}.html").write_text(h)
