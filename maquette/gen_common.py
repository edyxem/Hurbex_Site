# Shared pieces for the Hurbex site mockup pages (header, footer, styles, 3D tilt).
GH = "https://github.com/edyxem/Hurbex_Launcher"
LOGO = '<svg width="{w}" height="{h}" viewBox="0 0 24 20" aria-hidden="true"><path d="M6.2 0h15a2.8 2.8 0 0 1 2.7 3.6l-3.7 13.3A4.2 4.2 0 0 1 16.2 20H2.8A2.8 2.8 0 0 1 .1 16.4L3.8 3.1A4.2 4.2 0 0 1 6.2 0z" fill="#F2F2F2"></path></svg>'
PLAY = '<svg width="{s}" height="{s}" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z" fill="#0B0B0B"></path></svg>'
GHICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.6 22.4c.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7 0-1.3.4-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.7.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.2c0 .3.2.7.8.6A11.5 11.5 0 0 0 12 .5z" fill="#F2F2F2"></path></svg>'

IMG = {  # real captures of the app (hurbex.exe --showcase, French), see hurbex-site/captures
    "main": "shots/home.jpg",
    "fiche": "shots/game.jpg",
    "stats": "shots/stats.jpg",
    "session": "shots/session.jpg",
    "profil": "shots/profile.jpg",
    "commande": "shots/palette.jpg",
    "parametres": "shots/settings-appearance.jpg",
    "platforms": "shots/platforms.jpg",
    "recap": "shots/recap.jpg",
}

# 3D tilt without JavaScript: 9 invisible hover zones over each card; the zone under
# the mouse decides the rotation and where the light reflection sits.
_zones = [(r, c) for r in range(3) for c in range(3)]
_tilt_rules = []
for i, (r, c) in enumerate(_zones, start=1):
    rx = (1 - r) * 7      # top row tilts back, bottom row forward
    ry = (c - 1) * 7      # left column / right column
    gx, gy = 15 + c * 35, 15 + r * 35
    _tilt_rules.append(
        f".z{i}{{left:{c*33.333:.3f}%;top:{r*33.333:.3f}%}}"
        f".tilt:has(.z{i}:hover) .face{{transform:rotateX({rx}deg) rotateY({ry}deg) translateZ(12px);--gx:{gx}%;--gy:{gy}%}}"
    )
TILT_CSS = "\n".join(_tilt_rules)

STYLE = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,100..900&amp;family=Oxanium:wght@400;500;600;700&amp;family=Rubik:wght@400;500;600&amp;display=swap" rel="stylesheet">
<style>
body{margin:0;background:#000000}
a{color:#F2F2F2}a:hover{color:#FFFFFF}
.ttl{font-family:Anybody,sans-serif;font-stretch:125%;font-weight:800;letter-spacing:-0.01em;margin:0}
.lbl{font-family:Oxanium,monospace;font-size:12px;font-weight:600;letter-spacing:0.18em;text-transform:uppercase;color:#A3A3A3}
.tag{font-family:Oxanium,monospace;font-size:11px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;color:#F2F2F2;background:#161616;border:1px solid #262626;border-radius:6px;padding:5px 9px;white-space:nowrap}
.tagw{background:#F2F2F2;color:#0B0B0B;border-color:#F2F2F2}
.pill{display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 30px;border-radius:999px;background:#F2F2F2;color:#0B0B0B;font-family:Rubik,sans-serif;font-weight:600;font-size:18px;text-decoration:none;transition:transform 140ms ease,background 140ms ease}
.pill:hover{color:#000000;background:#FFFFFF;transform:translateY(-1px)}
.pill2{display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 26px;border-radius:999px;background:#161616;border:1px solid #262626;color:#F2F2F2;font-family:Rubik,sans-serif;font-weight:500;font-size:16px;text-decoration:none;transition:background 140ms ease}
.pill2:hover{background:#262626}
.nav{color:#A3A3A3;text-decoration:none;font-size:15px;padding:10px 4px;transition:color 140ms ease}
.nav:hover,.nav.on{color:#F2F2F2}
.card{background:#0B0B0B;border:1px solid #ffffff1a;border-radius:24px}
.shot{display:block;width:100%;height:auto;border-radius:18px;border:1px solid #ffffff1a}
.flink{color:#A3A3A3;text-decoration:none;font-size:15px}
.flink:hover{color:#F2F2F2}
.muted{color:#A3A3A3}
.prose p,.prose li{font-size:18px;line-height:1.75;color:#D4D4D4}
.prose h2{font-family:Anybody,sans-serif;font-stretch:125%;font-weight:800;font-size:28px;margin:24px 0 0}
/* 3D */
.tilt{position:relative;display:block;perspective:1200px;text-decoration:none;color:#F2F2F2}
.tilt .face{position:relative;height:100%;box-sizing:border-box;transform-style:preserve-3d;transition:transform 600ms cubic-bezier(.2,.8,.2,1),box-shadow 600ms ease;--gx:50%;--gy:30%}
.tilt .face::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:radial-gradient(circle at var(--gx) var(--gy),#ffffff26,transparent 55%);opacity:0;transition:opacity 260ms ease}
.tilt:hover .face{box-shadow:0 40px 80px -30px #000000,0 0 0 1px #ffffff26}
.tilt:hover .face::after{opacity:1}
.tilt .z{position:absolute;z-index:5;width:33.4%;height:33.4%}
.pop{transform:translateZ(40px)}
.pop2{transform:translateZ(80px)}
""" + TILT_CSS + """
.wall{position:absolute;left:0;right:0;top:-90px;height:1150px;z-index:0;pointer-events:none;overflow:hidden;perspective:1600px;-webkit-mask-image:linear-gradient(180deg,#000 0%,#000 55%,transparent 98%);mask-image:linear-gradient(180deg,#000 0%,#000 55%,transparent 98%)}
.wall.both{top:0;height:100%;-webkit-mask-image:linear-gradient(180deg,transparent,#000 25%,#000 75%,transparent);mask-image:linear-gradient(180deg,transparent,#000 25%,#000 75%,transparent)}
.wall-in{display:flex;flex-direction:column;gap:16px;margin-left:-20%;transform:rotateX(18deg) rotateZ(-6deg) scale(1.15);transform-origin:50% 0;opacity:.55}
.crow{display:flex;gap:16px;width:max-content;animation:slide 300s linear infinite}
.crow.rev{animation-direction:reverse}
.crow img{width:280px;height:131px;object-fit:cover;border-radius:10px;flex:none;box-shadow:0 18px 36px -12px #000000}
.veil{position:absolute;inset:0;background:radial-gradient(ellipse 50% 45% at 50% 38%,#000000f2,#000000b3 60%,#00000066)}
.above{position:relative;z-index:1}
.hero3d .face{transform:rotateX(16deg) scale(.96)}
@keyframes float{0%,100%{translate:0 0}50%{translate:0 -10px}}
.floaty{animation:float 6s ease-in-out infinite}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-50%)}}
.marquee{display:flex;gap:10px;width:max-content;animation:slide 40s linear infinite}
@media (prefers-reduced-motion: reduce){*{transition:none !important;animation:none !important}.tilt .face{transform:none !important}}
</style>"""

ZONES = "".join(f'<span class="z z{i}"></span>' for i in range(1, 10))


def nav(active):
    items = [("Fonctionnalités", "Main.dc.html#fonctionnalites", "feat"),
             ("Amis", "Main.dc.html#amis", "amis"),
             ("Stats", "Stats.dc.html", "stats"),
             ("News", "News.dc.html", "news"),
             ("GitHub", GH, "gh")]
    links = "\n        ".join(
        f'<a class="nav{" on" if k == active else ""}" href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>'
        for t, h, k in items)
    return f"""  <header style="position: sticky; top: 0; z-index: 20; background: #000000d9; backdrop-filter: blur(12px); border-bottom: 1px solid #ffffff12">
    <div style="max-width: 1200px; margin: 0 auto; padding: 14px 32px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 32px">
      <a href="Main.dc.html" style="display: flex; align-items: center; gap: 10px; text-decoration: none" aria-label="Hurbex, accueil">
        <img src="brand/hurbex-logo.png" alt="Hurbex" style="display: block; height: 22px; width: auto">
      </a>
      <nav style="display: flex; flex-wrap: wrap; gap: 4px 24px; flex: 1 1 auto" aria-label="Navigation principale">
        {links}
      </nav>
      <div style="display: flex; align-items: center; gap: 12px">
        <div style="display: flex; background: #161616; border-radius: 999px; padding: 4px" role="group" aria-label="Langue">
          <button style="border: 0; background: #F2F2F2; color: #0B0B0B; border-radius: 999px; padding: 6px 12px; font-family: Oxanium, monospace; font-weight: 700; font-size: 12px; letter-spacing: 0.1em; cursor: pointer">FR</button>
          <button style="border: 0; background: transparent; color: #A3A3A3; border-radius: 999px; padding: 6px 12px; font-family: Oxanium, monospace; font-weight: 700; font-size: 12px; letter-spacing: 0.1em; cursor: pointer">EN</button>
        </div>
        <a href="Telecharger.dc.html" style="display: inline-flex; align-items: center; gap: 8px; height: 44px; padding: 0 20px; border-radius: 999px; background: #F2F2F2; color: #0B0B0B; font-weight: 600; font-size: 15px; text-decoration: none">
          {PLAY.format(s=12)}Télécharger
        </a>
      </div>
    </div>
  </header>
"""


FOOTER = f"""  <footer style="border-top: 1px solid #262626; background: #0B0B0B">
    <div style="max-width: 1200px; margin: 0 auto; padding: 56px 32px 32px; display: flex; flex-direction: column; gap: 48px">
      <div style="display: flex; flex-wrap: wrap; gap: 40px 64px">
        <div style="flex: 2 1 280px; display: flex; flex-direction: column; gap: 14px">
          <div style="display: flex; align-items: center; gap: 10px">
            <img src="brand/hurbex-logo.png" alt="Hurbex" style="display: block; height: 24px; width: auto">
          </div>
          <p style="margin: 0; color: #A3A3A3; line-height: 1.6; font-size: 15px; max-width: 320px">Tous tes jeux PC dans un seul launcher. Gratuit et open source.</p>
        </div>
        <div style="flex: 1 1 140px; display: flex; flex-direction: column; gap: 12px">
          <span class="lbl" style="margin-bottom: 4px">Site</span>
          <a class="flink" href="Telecharger.dc.html">Télécharger</a>
          <a class="flink" href="Stats.dc.html">Stats</a>
          <a class="flink" href="News.dc.html">News</a>
          <a class="flink" href="{GH}">Code source</a>
        </div>
        <div style="flex: 1 1 220px; display: flex; flex-direction: column; gap: 12px">
          <span class="lbl" style="margin-bottom: 4px">Tes retours</span>
          <a class="flink" href="{GH}/issues/new">Signaler un bug</a>
          <a class="flink" href="{GH}/issues/new">Proposer une idée</a>
          <span style="color: #A3A3A3; font-size: 13px; line-height: 1.5">Sur GitHub, en français ou en anglais.</span>
        </div>
        <div style="flex: 1 1 200px; display: flex; flex-direction: column; gap: 12px">
          <span class="lbl" style="margin-bottom: 4px">Suivre le projet</span>
          <div style="display: flex; flex-wrap: wrap; gap: 8px">
            <a href="{GH}" class="tag" style="text-decoration: none">GitHub</a>
            <a href="#" class="tag" style="text-decoration: none">[Réseau 1]</a>
            <a href="#" class="tag" style="text-decoration: none">[Réseau 2]</a>
            <a href="#" class="tag" style="text-decoration: none">[Réseau 3]</a>
          </div>
        </div>
      </div>
      <div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; border-top: 1px solid #262626; padding-top: 24px">
        <span style="color: #A3A3A3; font-size: 13px">© 2026 Hurbex · Licence MIT</span>
        <span style="color: #A3A3A3; font-size: 13px">Français · English</span>
      </div>
    </div>
  </footer>
"""


def page(title, active, body, height, script=None):
    script = script or "class Component extends DCLogic {\n  renderVals() { return {}; }\n}"
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{STYLE}
</helmet>
<div style="background: #000000; color: #F2F2F2; font-family: Rubik, system-ui, sans-serif; min-height: 100vh; overflow-x: hidden">

{nav(active)}
{body}
{FOOTER}</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{height}}}}}'>
{script}
</script>
</body>
</html>
"""


def tilt_shot(img, alt, extra_cls="", face_style="", tag=False):
    """A screenshot that tilts in 3D under the mouse."""
    t = '<span class="tag pop" style="position: absolute; top: 14px; right: 14px; background: #000000cc">Maquette</span>' if tag else ""
    return (f'<div class="tilt {extra_cls}">{ZONES}<div class="face" style="border-radius: 18px; {face_style}">'
            f'<img class="shot" src="{img}" alt="{alt}">{t}</div></div>')
