"""Page web du kit copier-coller : un bouton « Copier » sur chaque phrase.
Écrit kit-web/index.html à partir des données de kit.py."""
import json
from pathlib import Path

import kit as K

HERE = Path(__file__).parent

data = []
for n, title, intro, items in K.all_sections():
    sec = {"id": ("bonus-" + n[1]) if n.startswith("B") else "s" + n,
           "label": ("Bonus " + n[1]) if n.startswith("B") else n,
           "title": title, "intro": intro, "items": []}
    for it in items:
        note = it["note"]
        pour = lvl = ""
        if " · " in note and note.split(" · ")[0] in ("Facecam", "Faceless", "Les deux"):
            pour, rest = note.split(" · ", 1)
            lvl, note = rest.split(". ", 1)
        sec["items"].append({"t": it["t"], "n": note, "p": it["p"], "hook": it.get("hook", ""),
                             "pour": pour, "lvl": lvl})
    data.append(sec)

payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
tpl = (HERE / "kit_web.tpl.html").read_text()
out = HERE / "kit-web"
out.mkdir(exist_ok=True)
(out / "index.html").write_text(tpl.replace("/*DATA*/[]", payload).replace("{{VERSION}}", K.VERSION))
print("ok", sum(len(s["items"]) for s in data))
