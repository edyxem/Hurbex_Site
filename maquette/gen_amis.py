# Drawn "Friends" visuals for the website (not app captures): same look as the app's
# Friends screen (design/ecrans/Amis.dc.html), 1600 x 877 like the real captures.
import pathlib

OUT = pathlib.Path(__file__).parent / "project"

LIVE = [  # name, avatar, game, cover, since, invites me
    ("Kaze", "kaze", "VALORANT", "valorant", "12 min", True),
    ("Yuna", "yuna", "ELDEN RING", "eldenring", "48 min", False),
    ("Shiro", "shiro", "Marvel Rivals", "rivals", "1 h 05", False),
    ("Nyx", "nyx", "Fortnite", "fortnite", "20 min", False),
]
OTHERS = [  # name, avatar, status, online
    ("Ryo", "ryo", "En ligne", True),
    ("Lune", "lune", "En ligne · vient de finir Hades II", True),
    ("Mika", "mika", "Hors ligne · il y a 2 h", False),
    ("Akira", "akira", "Hors ligne · hier", False),
    ("Rin", "rin", "Hors ligne · il y a 3 j", False),
]

CSS = """
body{margin:0;background:#000}
.app{--bg:#000;--s:#0b0b0b;--c:#161616;--l:#262626;--t:#f2f2f2;--m:#a3a3a3;--on:#0a0a0a;--fd:'Anybody',system-ui,sans-serif;--fb:'Rubik',system-ui,sans-serif;--fn:'Oxanium',ui-monospace,monospace;
  position:relative;width:1600px;height:877px;overflow:hidden;background:radial-gradient(ellipse 70% 60% at 62% 0%,#1c2c4d80,transparent 70%),var(--bg);color:var(--t);font-family:var(--fb);display:flex;flex-direction:column}
.disp{font-family:var(--fd);font-stretch:125%;font-weight:800;letter-spacing:-.01em}
.lab{font-family:var(--fn);font-weight:600;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--m);margin:0}
.top{display:flex;align-items:center;gap:8px;height:70px;padding:0 22px;box-sizing:border-box;flex:none}
.mark{display:flex;align-items:center;gap:10px;margin-right:18px}
.mark i{width:22px;height:22px;border-radius:6px;background:var(--t);display:block;transform:skewX(-12deg)}
.mark b{font-family:var(--fd);font-stretch:125%;font-weight:800;font-size:18px;letter-spacing:.7px}
.nl{display:flex;flex-direction:column;align-items:center;gap:4px;width:84px;padding:8px 0;color:#f2f2f2a3}
.nl small{font-size:11px;font-weight:600;opacity:0}.nl.on{color:var(--t)}.nl.on small{opacity:1}
.sp{flex:1}
.search{display:flex;align-items:center;gap:10px;height:40px;padding:0 10px 0 14px;border-radius:20px;background:var(--c);color:var(--m);font-size:13px;box-sizing:border-box}
.kbd{font-family:var(--fn);font-weight:700;font-size:10px;padding:2px 7px;border-radius:5px;background:var(--l);color:var(--m);letter-spacing:.6px}
.hib{position:relative;width:42px;height:42px;border-radius:13px;color:var(--m);display:grid;place-items:center}
.hib .bd{position:absolute;top:6px;right:6px;min-width:16px;height:16px;padding:0 4px;box-sizing:border-box;border-radius:8px;background:var(--t);color:var(--on);font:700 10px/16px var(--fn);text-align:center}
.me{width:38px;height:38px;border-radius:50%;background:#e6e6e6;color:var(--on);display:grid;place-items:center;font-weight:700;font-size:12px}
.page{flex:1;padding:18px 60px 24px;display:flex;flex-direction:column;gap:22px;min-height:0}
.ph{display:flex;align-items:flex-end;gap:20px}
.ph h1{margin:0;font-size:42px;line-height:1}
.ph p{margin:10px 0 0;color:var(--m);font-size:15px}
.btn2{margin-left:auto;display:flex;align-items:center;gap:8px;height:44px;padding:0 20px;border-radius:22px;background:var(--c);color:var(--t);font:600 14px var(--fb)}
.lay{display:flex;gap:28px;align-items:flex-start;min-height:0}
.colA{flex:1;min-width:0;display:flex;flex-direction:column;gap:20px}
.colB{width:330px;flex:none;display:flex;flex-direction:column;gap:14px}
.sec{display:flex;flex-direction:column;gap:10px}
.av{width:44px;height:44px;border-radius:50%;display:block;object-fit:cover;flex:none}
.av.on{box-shadow:0 0 0 2px #000,0 0 0 4px var(--t)}
.av.off{filter:brightness(.55) grayscale(.3)}
.req{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:18px;background:var(--s);width:330px;box-sizing:border-box}
.tx{flex:1;min-width:0;display:flex;flex-direction:column;gap:2px}
.tx b{font-weight:600;font-size:14px}.tx small{font-size:12px;color:var(--m);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.cb{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;flex:none;color:var(--m)}
.cb.ok{background:var(--t);color:var(--on)}
.lives{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.live{position:relative;display:flex;flex-direction:column;gap:12px;padding:16px;border-radius:22px;overflow:hidden;isolation:isolate;min-height:148px;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1);box-sizing:border-box}
.live .bgx{position:absolute;inset:-20px;width:calc(100% + 40px);height:calc(100% + 40px);object-fit:cover;z-index:-2;filter:blur(18px) brightness(.5);transform:scale(1.1)}
.live .bgs{position:absolute;inset:0;z-index:-1;background:linear-gradient(transparent,rgba(0,0,0,.55))}
.who{display:flex;align-items:center;gap:12px}
.who b{display:block;font-size:15px}.who small{font-size:12.5px;color:#d6d6d6}
.cvb{margin-left:auto;width:44px;height:62px;border-radius:7px;object-fit:cover;box-shadow:0 8px 20px rgba(0,0,0,.5),inset 0 0 0 1px rgba(255,255,255,.2);flex:none}
.tag{align-self:flex-start;font-family:var(--fn);font-weight:700;font-size:10px;letter-spacing:.12em;padding:4px 8px;border-radius:7px;background:var(--t);color:var(--on)}
.acts{display:flex;gap:8px;margin-top:auto}
.bt{display:inline-flex;align-items:center;gap:8px;height:34px;padding:0 14px;border-radius:17px;font:600 13px var(--fb);background:rgba(255,255,255,.14);color:var(--t)}
.bt.p{background:var(--t);color:var(--on)}
.fgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.fc{display:flex;align-items:center;gap:12px;padding:10px 12px;border-radius:18px;background:var(--s)}
.box{padding:16px;border-radius:20px;background:var(--s);display:flex;flex-direction:column;gap:12px}
.pl{display:flex;align-items:center;gap:12px;font-size:13.5px}
.when{width:52px;flex:none;text-align:center;padding:6px 0;border-radius:10px;background:var(--c);font-family:var(--fn);font-weight:700;font-size:11px;line-height:1.25}
.pl small{display:block;color:var(--m);font-size:12px}
.stack{display:flex;margin-left:auto}.stack img{width:24px;height:24px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 2px var(--s);margin-left:-6px}
.cv{width:30px;height:42px;border-radius:6px;object-fit:cover;flex:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.14)}
.fe{display:flex;gap:10px;align-items:center;font-size:13px;line-height:1.4}.fe small{display:block;font-size:11.5px;color:var(--m)}
.av2{width:28px;height:28px;border-radius:50%;object-fit:cover;flex:none}
/* friend drawer */
.ov{position:absolute;inset:0;z-index:50;background:rgba(0,0,0,.6);backdrop-filter:blur(3px)}
.drawer{position:absolute;top:0;right:0;bottom:0;z-index:51;width:460px;background:#0e0e0e;box-shadow:-30px 0 80px rgba(0,0,0,.6),inset 1px 0 0 rgba(255,255,255,.08);display:flex;flex-direction:column}
.dh{display:flex;align-items:center;gap:14px;padding:20px 20px 14px}
.dh .av{width:56px;height:56px}
.dh b{font-size:18px}
.xb{margin-left:auto;width:40px;height:40px;border-radius:50%;color:var(--m);display:grid;place-items:center}
.accs{display:flex;gap:6px;padding:0 20px 12px}
.acc{display:flex;align-items:center;gap:8px;height:28px;padding:0 12px;border-radius:14px;background:var(--c);font-size:12px}
.acc b{font-family:var(--fn);font-size:9.5px;letter-spacing:.12em;color:var(--m)}
.tabs{display:flex;gap:4px;padding:0 20px;border-bottom:1px solid var(--c)}
.tabs span{position:relative;height:42px;line-height:42px;color:var(--m);font:600 14px/42px var(--fb);padding:0 12px}
.tabs span.on{color:var(--t)}.tabs span.on::after{content:"";position:absolute;left:10px;right:10px;bottom:-1px;height:2px;border-radius:2px;background:var(--t)}
.th{flex:1;display:flex;flex-direction:column;gap:8px;padding:18px 20px;justify-content:flex-end}
.time{align-self:center;font-family:var(--fn);font-size:11px;color:var(--m);letter-spacing:.08em;margin:6px 0}
.msg{max-width:80%;padding:10px 14px;border-radius:18px 18px 18px 6px;background:var(--c);font-size:14px;line-height:1.45;align-self:flex-start}
.msg.mine{align-self:flex-end;background:var(--t);color:var(--on);border-radius:18px 18px 6px 18px}
.inv{align-self:flex-start;display:flex;gap:14px;align-items:center;padding:12px 16px 12px 12px;border-radius:18px;background:var(--c);box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}
.inv .cvi{width:50px;height:70px;border-radius:8px;object-fit:cover}
.inv b{font-family:var(--fd);font-stretch:118%;font-weight:800;font-size:18px;display:block}
.inv small{font-size:12px;color:var(--m);display:block;margin-bottom:8px}
.cp{display:flex;align-items:center;gap:8px;padding:12px 16px 16px;border-top:1px solid var(--c)}
.cp span{flex:1;height:46px;border-radius:23px;background:var(--c);color:var(--m);padding:0 18px;font-size:14px;line-height:46px}
.ib{width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:var(--t);color:var(--on);flex:none}
"""

ICON_HOME = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11l9-8 9 8v10H3z"></path></svg>'
ICON_STATS = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2"></path></svg>'
ICON_FRIENDS = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11a4 4 0 100-8 4 4 0 000 8zM2 21v-1a6 6 0 0112 0v1M17 11a3 3 0 100-6M22 21v-1a5 5 0 00-4-5"></path></svg>'
PLAY = '<svg width="12" height="12" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l13 8-13 8z"></path></svg>'


def av(key, cls=""):
    return f'<img class="av {cls}" src="amis/av/{key}.jpg" alt="">'


def header():
    return f"""<header class="top">
    <div class="mark"><img src="brand/hurbex-logo.png" alt="Hurbex" style="display: block; height: 20px; width: auto"></div>
    <span class="nl">{ICON_HOME}<small>Accueil</small></span>
    <span class="nl">{ICON_STATS}<small>Statistiques</small></span>
    <span class="nl on">{ICON_FRIENDS}<small>Amis</small></span>
    <div class="sp"></div>
    <span class="search"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2L4 14h7l-1 8 9-12h-7z"></path></svg><span>Rechercher</span><span class="kbd">CTRL K</span></span>
    <span class="hib"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h9M17 6h3M15 4v4M4 12h3M11 12h9M9 10v4M4 18h11M19 18h1M17 16v4"></path></svg></span>
    <span class="hib"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 17V11a6 6 0 0112 0v6l2 2H4zM10 21h4"></path></svg><span class="bd">2</span></span>
    <span class="me">ED</span>
  </header>"""


def live_card(n, a, game, cov, since, invited):
    tag = '<span class="tag">T\'INVITE</span>' if invited else ""
    return f"""<div class="live"><img class="bgx" src="amis/cv/{cov}.jpg" alt=""><span class="bgs"></span>
          <div class="who">{av(a, "on")}<span><b>{n}</b><small>{game} · depuis {since}</small></span><img class="cvb" src="amis/cv/{cov}.jpg" alt="{game}"></div>
          {tag}<div class="acts"><span class="bt p">{PLAY}Rejoindre</span><span class="bt">Message</span><span class="bt">Profil</span></div></div>"""


def hub():
    lives = "\n          ".join(live_card(*f) for f in LIVE)
    all_f = [(n, a, f"Joue à {g}", True) for n, a, g, *_ in LIVE] + OTHERS
    chips = "\n          ".join(
        f'<div class="fc">{av(a, "on" if on else "off")}<span class="tx"><b>{n}</b><small>{s}</small></span></div>'
        for n, a, s, on in all_f[:9])
    return f"""<main class="page">
    <div class="ph"><div><h1 class="disp">Amis</h1><p>4 en jeu · 9 amis</p></div>
      <span class="btn2"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"></path></svg>Ajouter un ami</span></div>
    <div class="lay">
      <div class="colA">
        <section class="sec"><h2 class="lab">En jeu maintenant · 4</h2>
          <div class="lives">
          {lives}
          </div>
        </section>
        <section class="sec"><h2 class="lab">Tous tes amis · 9</h2>
          <div class="fgrid">
          {chips}
          </div>
        </section>
      </div>
      <div class="colB">
        <section class="sec"><h2 class="lab">Demande d'ami</h2>
          <div class="req">{av("mari", "off")}<span class="tx"><b>Mari</b><small>2 amis en commun · via Discord</small></span><span class="cb ok"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg></span><span class="cb"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></span></div>
        </section>
        <div class="box"><h2 class="lab">Parties prévues</h2>
          <div class="pl"><span class="when">CE<br>SOIR</span><img class="cv" src="amis/cv/valorant.jpg" alt=""><span>VALORANT · 21:00<small>Classée à 3</small></span><span class="stack"><img src="amis/av/kaze.jpg" alt=""><img src="amis/av/nyx.jpg" alt=""></span></div>
          <div class="pl"><span class="when">SAM.<br>15:00</span><img class="cv" src="amis/cv/helldivers.jpg" alt=""><span>HELLDIVERS 2<small>Opération à 4</small></span><span class="stack"><img src="amis/av/shiro.jpg" alt=""><img src="amis/av/ryo.jpg" alt=""><img src="amis/av/lune.jpg" alt=""></span></div>
        </div>
        <div class="box"><h2 class="lab">Activité des amis</h2>
          <div class="fe"><img class="av2" src="amis/av/yuna.jpg" alt=""><span>Yuna a débloqué <b>Marathonien</b><small>ELDEN RING · il y a 20 min</small></span></div>
          <div class="fe"><img class="av2" src="amis/av/lune.jpg" alt=""><span>Lune a fini <b>Hades II</b><small>42 h de jeu · il y a 1 h</small></span></div>
          <div class="fe"><img class="av2" src="amis/av/mika.jpg" alt=""><span>Mika a ajouté <b>Silksong</b> à sa wishlist<small>il y a 3 h</small></span></div>
        </div>
      </div>
    </div>
  </main>"""


def drawer():
    return f"""<div class="ov"></div>
  <aside class="drawer">
    <div class="dh">{av("nyx", "on")}<span class="tx"><b>Nyx</b><small>Joue à Fortnite · depuis 20 min</small></span><span class="xb"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg></span></div>
    <div class="accs"><span class="acc"><b>DISCORD</b>nyx.exe</span><span class="acc"><b>STEAM</b>Nyx</span><span class="acc"><b>NIV.</b>27</span></div>
    <div class="tabs"><span>Profil</span><span class="on">Messages</span><span>En commun</span></div>
    <div class="th">
      <span class="time">AUJOURD'HUI · 20:41</span>
      <div class="msg">t'es dispo ce soir ? on monte en classée ?</div>
      <div class="msg mine">grave, je finis ma partie de Red Dead et j'arrive</div>
      <div class="msg">parfait, Kaze est chaud aussi</div>
      <span class="time">20:58</span>
      <div class="inv"><img class="cvi" src="amis/cv/fortnite.jpg" alt=""><span><small>NYX T'INVITE</small><b>Fortnite</b><small>Escouade · 2 places libres</small><span style="display: flex; gap: 8px"><span class="bt p">{PLAY}Rejoindre</span><span class="bt">Plus tard</span></span></span></div>
    </div>
    <div class="cp"><span>Écris à Nyx…</span><span class="ib"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></span></div>
  </aside>"""


def page(title, body):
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Anybody:wdth,wght@50..150,100..900&amp;family=Oxanium:wght@400;600;700&amp;family=Rubik:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>{CSS}</style>
</helmet>
<div class="app">
  {header()}
  {body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1600,"height":877}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""


(OUT / "Amis.dc.html").write_text(page("Hurbex — Amis", hub()), encoding="utf-8")
(OUT / "AmisDiscussion.dc.html").write_text(page("Hurbex — Amis, discussion", hub() + "\n  " + drawer()), encoding="utf-8")
print("ok")
