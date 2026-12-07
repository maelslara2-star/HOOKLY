"""Story de lancement (1080 × 1920) en plusieurs palettes."""
import sys
from pathlib import Path
HERE = Path(__file__).parent
PAL = {
 "creme":  dict(bg="#FBF8F2", bg2="#F3E9D6", ink="#161215", acc="#E9B949", acc2="#E0603F", em="#E0603F", soft="#6A6266", card="#fff", btn="#161215", btnink="#FBF8F2"),
 "moka":   dict(bg="#3B2A22", bg2="#7A5C48", ink="#F3E9DC", acc="#C89B6D", acc2="#6B1E2B", em="#E7A98F", soft="#D9C6B0", card="#F3E9DC", btn="#C89B6D", btnink="#2A1D17"),
 "soleil": dict(bg="#F6E7C8", bg2="#EFCF94", ink="#2F241E", acc="#C4673F", acc2="#7A7F4E", em="#7A7F4E", soft="#6B5646", card="#fff", btn="#C4673F", btnink="#FFF8EC"),
}
HTML = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,900;1,9..144,600&family=Inter:wght@500;600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;font-family:Inter;color:{ink};position:relative;
 background:radial-gradient(1200px 900px at 80% 62%,{bg2},{bg} 70%)}
.dots{position:absolute;inset:0;background-image:radial-gradient({ink} 1.6px,transparent 1.6px);background-size:44px 44px;opacity:.07}
.top{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center}
.brand{font-weight:700;font-size:28px;letter-spacing:.14em;text-transform:uppercase;color:{soft}}
.new{background:{acc2};color:#fff;font-weight:700;font-size:28px;padding:12px 26px;border-radius:40px}
h1{position:absolute;top:250px;left:86px;font-family:Fraunces;font-weight:900;font-size:168px;line-height:.9;letter-spacing:-.04em}
h1 span{background:linear-gradient(transparent 58%,{acc} 58%,{acc} 90%,transparent 90%)}
h1 em{display:block;font-style:italic;font-weight:600;font-size:96px;letter-spacing:-.02em;margin-top:14px;color:{em}}
.ph{position:absolute;width:330px;height:600px;border-radius:44px;border:12px solid {card};overflow:hidden;box-shadow:0 40px 80px rgba(0,0,0,.35);background:#000}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.p1{left:70px;top:850px;transform:rotate(-9deg)}
.p2{right:70px;top:820px;transform:rotate(8deg)}
.p3{left:340px;top:760px;width:400px;height:720px;z-index:3;transform:rotate(-1deg)}
.p3 img{object-position:50% 30%}
.lab{position:absolute;bottom:22px;left:50%;transform:translateX(-50%);background:{card};color:#161215;font-weight:700;font-size:22px;padding:8px 18px;border-radius:30px;white-space:nowrap}
.stk{position:absolute;right:90px;top:1440px;z-index:4;background:{card};color:#161215;border-radius:28px;padding:22px 30px;font-family:Fraunces;font-weight:900;font-size:44px;line-height:1.05;transform:rotate(4deg);box-shadow:8px 8px 0 {acc2}}
.stk small{display:block;font-family:Inter;font-weight:600;font-size:24px;color:#6A6266;margin-bottom:4px}
.cta{position:absolute;left:90px;top:1560px;background:{btn};color:{btnink};font-weight:700;font-size:40px;padding:26px 46px;border-radius:60px}
.who{position:absolute;left:90px;top:1690px;font-size:32px;font-weight:700}
.who span{display:block;font-size:24px;font-weight:500;color:{soft};margin-top:4px}
</style></head><body><div class="dots"></div>
<div class="top"><span class="brand">Breyn Digital</span><span class="new">Le guide est là</span></div>
<h1>Montage<br><span>express</span><em>avec Claude.</em></h1>
<div class="ph p1"><img src="m1.jpg"></div>
<div class="ph p2"><img src="m2.jpg"></div>
<div class="ph p3"><img src="selfie.jpg"></div>
<div class="stk"><small>ta 1re vidéo</small>en 15 min</div>
<div class="cta">Lien en bio →</div>
<div class="who">Brenda | produit digitaux<span>sur TikTok</span></div>
</body></html>"""
for k, p in PAL.items():
    h = HTML
    for a, b in p.items(): h = h.replace("{" + a + "}", b)
    (HERE / f"story-{k}.html").write_text(h)
