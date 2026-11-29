# Builds the five mockup pages into project/.
import pathlib
from gen_common import GH, PLAY, GHICON, IMG, ZONES, page, tilt_shot

OUT = pathlib.Path(__file__).parent / "project"
W = "max-width: 1200px; margin: 0 auto"


_ALL = sorted(f.stem for f in (pathlib.Path(__file__).parent / "project" / "covers").glob("*.jpg"))
_ONLINE = [s for s in _ALL if s.startswith("x-") or s in {"2767030", "1203220", "2507950", "2074920", "236390", "291550", "444090", "594650", "1172620", "548430", "582660", "1063730", "761890", "2429640", "306130", "1962663", "2669320", "2437170"}]
_REST = [s for s in _ALL if s not in _ONLINE]
# Mix: one online game every 4 tiles, so Fortnite, Genshin, Marvel Rivals… show up everywhere.
COVERS = []
while _ONLINE or _REST:
    if _ONLINE:
        COVERS.append(_ONLINE.pop(0))
    COVERS.extend(_REST[:4]); _REST = _REST[4:]


def wall(rows=6, extra="", per=28, offset=0):
    """Popular game covers drifting in the background, like a big shelf."""
    out = []
    n = len(COVERS)
    for r in range(rows):
        ids = [COVERS[(offset + r * per + k) % n] for k in range(per)]
        imgs = "".join(f'<img src="covers/{i}.jpg" alt="" loading="lazy">' for i in ids)
        rev = " rev" if r % 2 else ""
        out.append(f'<div class="crow{rev}" style="animation-duration: {260 + (r * 37) % 120}s">{imgs}{imgs}</div>')
    return f'<div class="wall {extra}" aria-hidden="true"><div class="wall-in">{"".join(out)}</div><div class="veil"></div></div>'
PLATFORMS = ["Steam", "Epic Games", "GOG", "Ubisoft Connect", "EA app", "Battle.net",
             "Xbox", "Riot", "HoYoPlay", "Rockstar", "Tes dossiers"]


def marquee():
    tags = "".join(f'<span class="tag" style="font-size: 13px; padding: 9px 14px">{p}</span>' for p in PLATFORMS)
    return (f'<div style="overflow: hidden; mask-image: linear-gradient(90deg, transparent, #000 12%, #000 88%, transparent)">'
            f'<div class="marquee">{tags}{tags}</div></div>')


def feature(img, alt, title, text):
    return f"""<div class="tilt">{ZONES}<div class="face card" style="padding: 20px 20px 28px; display: flex; flex-direction: column; gap: 18px">
          <img class="shot pop" src="{img}" alt="{alt}" style="border-radius: 14px">
          <div class="pop" style="display: flex; flex-direction: column; gap: 8px; padding: 0 8px">
            <h3 class="ttl" style="font-size: 24px; line-height: 1.15">{title}</h3>
            <p style="margin: 0; color: #A3A3A3; line-height: 1.6; font-size: 16px">{text}</p>
          </div>
        </div></div>"""


def friend(avatar, cover, name, game, since, invite=False):
    """One friend playing now: blurred cover behind, avatar with a white ring, the real cover."""
    badge = '<span class="tag tagw" style="font-size: 10px; padding: 3px 7px">T\'invite</span>' if invite else ""
    return f"""<div style="position: relative; display: flex; align-items: center; gap: 14px; padding: 12px; border-radius: 18px; overflow: hidden; isolation: isolate; box-shadow: inset 0 0 0 1px #ffffff1a">
            <img src="amis/cv/{cover}.jpg" alt="" style="position: absolute; left: -20px; top: -20px; width: calc(100% + 40px); height: calc(100% + 40px); object-fit: cover; z-index: -2; filter: blur(16px) brightness(.45)">
            <img src="amis/av/{avatar}.jpg" alt="" style="flex: 0 0 46px; width: 46px; height: 46px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 2px #000, 0 0 0 4px #F2F2F2">
            <span style="flex: 1; display: flex; flex-direction: column; gap: 3px; min-width: 0"><span style="display: flex; gap: 8px; align-items: center; font-weight: 600">{name} {badge}</span><span style="color: #D6D6D6; font-size: 14px">{game} · {since}</span></span>
            <img src="amis/cv/{cover}.jpg" alt="{game}" style="width: 38px; height: 54px; border-radius: 6px; object-fit: cover; box-shadow: 0 8px 18px #00000080, inset 0 0 0 1px #ffffff33">
            <span style="height: 34px; padding: 0 14px; border-radius: 999px; background: #F2F2F2; color: #0B0B0B; font-weight: 600; font-size: 14px; display: inline-flex; align-items: center">Rejoindre</span>
          </div>"""


def icon(path):
    return f'<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F2F2F2" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{path}</svg>'


def news_card(href, date, kind, title, text):
    return f"""<a href="{href}" class="tilt">{ZONES}<div class="face card" style="padding: 28px; display: flex; flex-direction: column; gap: 14px">
          <span class="lbl pop">{date} · {kind}</span>
          <span class="ttl pop" style="font-size: 22px; line-height: 1.2">{title}</span>
          <span class="pop" style="color: #A3A3A3; line-height: 1.6; font-size: 15px">{text}</span>
        </div></a>"""


# ---------------------------------------------------------------- Accueil
main_body = f"""  <!-- Hero -->
  <div style="position: relative">
  {wall(6)}
  <section class="above" style="{W}; padding: 96px 32px 0; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 28px">
    <span style="display: inline-flex; align-items: center; gap: 10px; background: #0B0B0B; border: 1px solid #262626; border-radius: 999px; padding: 8px 16px 8px 12px">
      <span style="width: 8px; height: 8px; border-radius: 50%; background: #F2F2F2"></span>
      <span class="lbl" style="color: #F2F2F2">Sortie le 5 décembre 2026</span>
    </span>
    <h1 class="ttl" style="font-size: clamp(48px, 7.4vw, 96px); line-height: 1.0; max-width: 1050px">Tous tes jeux.<br>Un seul endroit.</h1>
    <p style="margin: 0; max-width: 640px; font-size: 20px; line-height: 1.55; color: #A3A3A3">Steam, Epic, GOG, Battle.net… Hurbex réunit tous tes jeux dans une seule bibliothèque. Un clic, et tu joues.</p>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; margin-top: 4px">
      <a class="pill" href="Telecharger.dc.html">{PLAY.format(s=14)}Télécharger gratuitement</a>
      <a class="pill2" href="{GH}">{GHICON}Voir sur GitHub</a>
    </div>
    <span class="lbl">Windows 10 et 11 · Gratuit · Open source</span>
  </section>

  <section class="above" style="{W}; padding: 56px 32px 0">
    <div class="floaty" style="filter: drop-shadow(0 60px 90px #3a4a8a55)">
      {tilt_shot(IMG['main'], "La bibliothèque d'Hurbex : carrousel 3D des jaquettes et bouton Jouer", "hero3d")}
    </div>
  </section>
  </div>

  <!-- Le principe -->
  <section style="{W}; padding: 120px 32px 0; display: flex; flex-wrap: wrap; gap: 56px; align-items: center">
    <div style="flex: 1 1 380px; display: flex; flex-direction: column; gap: 20px">
      <span class="lbl">Le principe</span>
      <h2 class="ttl" style="font-size: clamp(36px, 4.6vw, 58px); line-height: 1.04">Un clic.<br>Le jeu démarre.</h2>
      <p style="margin: 0; font-size: 18px; line-height: 1.65; color: #A3A3A3; max-width: 460px">Fini de passer d'un launcher à l'autre. Choisis ton jeu dans Hurbex : il se lance directement, peu importe la boutique, sans ouvrir son launcher.</p>
      <div class="card" style="padding: 20px 22px; display: flex; gap: 16px; align-items: flex-start; max-width: 460px; margin-top: 6px">
        {icon('<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path><path d="M10 11l4 2.5-4 2.5z"></path>')}
        <span style="display: flex; flex-direction: column; gap: 6px"><span style="font-weight: 600; font-size: 17px">Tes jeux dans un simple dossier ?</span><span style="color: #A3A3A3; line-height: 1.6">Jeux indé, itch.io, installateurs GOG… Hurbex les regroupe avec tous les autres et les lance pour toi. Il devient leur launcher.</span></span>
      </div>
    </div>
    <div style="flex: 1.4 1 520px; min-width: 0">
      {tilt_shot(IMG['session'], "Hurbex pendant une partie")}
    </div>
  </section>
  <section style="padding: 64px 0 0; display: flex; flex-direction: column; align-items: center; gap: 20px">
    <span class="lbl">Tes jeux, d'où qu'ils viennent</span>
    <div style="width: 100%; max-width: 1200px">{marquee()}</div>
  </section>

  <!-- Fonctionnalités -->
  <section id="fonctionnalites" style="{W}; padding: 120px 32px 0; display: flex; flex-direction: column; gap: 40px">
    <div style="display: flex; flex-direction: column; gap: 14px; max-width: 700px">
      <span class="lbl">Fonctionnalités</span>
      <h2 class="ttl" style="font-size: clamp(34px, 4.4vw, 54px); line-height: 1.06">Pensé pour le plaisir de jouer.</h2>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 24px">
      {feature(IMG['fiche'], "Fiche d'un jeu", "Une bibliothèque qui claque", "Jaquettes, descriptions et genres ajoutés tout seuls. Ta collection n'a jamais été aussi belle.")}
      {feature(IMG['commande'], "Recherche rapide", "Trouve tout, tout de suite", "Trois lettres et ton jeu est là. Au clavier comme à la manette.")}
      {feature(IMG['stats'], "Statistiques de jeu", "Ton année de jeu", "Heures jouées, séries, jeux favoris : tes stats, toujours à jour.")}
      {feature(IMG['profil'], "Profil du joueur", "Monte de niveau", "Gagne de l'XP en jouant, débloque des badges et montre ta carte de joueur.")}
    </div>
  </section>

  <!-- Amis -->
  <section id="amis" style="{W}; padding: 120px 32px 0">
    <div class="card" style="padding: 56px; display: flex; flex-wrap: wrap; gap: 56px; align-items: center; background: radial-gradient(circle at 85% 20%, #5865f222, transparent 50%), #0B0B0B">
      <div style="flex: 1 1 380px; display: flex; flex-direction: column; gap: 22px">
        <span class="tag" style="align-self: flex-start">Inclus dès la v1</span>
        <h2 class="ttl" style="font-size: clamp(36px, 4.6vw, 58px); line-height: 1.04">Joue avec<br>tes potes.</h2>
        <p style="margin: 0; font-size: 18px; line-height: 1.65; color: #A3A3A3; max-width: 460px">Connecte-toi en un clic avec Discord, ou avec ton e-mail. Retrouve tes amis dans Hurbex, vois à quoi ils jouent et rejoins-les en un clic.</p>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 18px 24px; margin-top: 6px">
          <div style="display: flex; gap: 12px; align-items: center">{icon('<path d="M16 11a4 4 0 1 0-8 0"></path><rect x="3" y="11" width="18" height="10" rx="3"></rect>')}<span>Discord ou e-mail</span></div>
          <div style="display: flex; gap: 12px; align-items: center">{icon('<circle cx="12" cy="12" r="3"></circle><path d="M5 12a7 7 0 0 1 14 0"></path><path d="M2 12a10 10 0 0 1 20 0"></path>')}<span>Qui joue, en direct</span></div>
          <div style="display: flex; gap: 12px; align-items: center">{icon('<path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path>')}<span>Rejoins en un clic</span></div>
          <div style="display: flex; gap: 12px; align-items: center">{icon('<path d="M4 5h16v11H8l-4 4z"></path>')}<span>Discute et invite</span></div>
        </div>
        <span style="color: #A3A3A3; font-size: 14px; margin-top: 4px">Le compte sert seulement aux amis : tout le reste marche sans compte.</span>
      </div>
      <div style="flex: 1 1 420px; min-width: 0; padding: 30px 10px">
        <div class="tilt">{ZONES}<div class="face" style="border-radius: 24px">
          <div class="card" style="padding: 22px; display: flex; flex-direction: column; gap: 10px; background: #0B0B0B; box-shadow: 0 40px 100px -30px #000">
            <div style="display: flex; justify-content: space-between; align-items: center; padding: 2px 4px 8px"><span class="lbl" style="color: #F2F2F2">En jeu maintenant</span><span class="tag">3</span></div>
            {friend("kaze", "valorant", "Kaze", "VALORANT", "depuis 12 min", True)}
            {friend("yuna", "eldenring", "Yuna", "ELDEN RING", "depuis 48 min")}
            {friend("shiro", "rivals", "Shiro", "Marvel Rivals", "depuis 1 h")}
          </div>
          <div class="pop2" style="position: absolute; left: -24px; bottom: -40px; width: 320px; padding: 14px 16px 14px 14px; border-radius: 18px; background: #161616; border: 1px solid #ffffff26; box-shadow: 0 30px 60px -20px #000; display: flex; gap: 14px; align-items: center">
            <img src="amis/cv/fortnite.jpg" alt="Fortnite" style="width: 50px; height: 70px; border-radius: 8px; object-fit: cover; flex: none">
            <span style="display: flex; flex-direction: column; gap: 10px">
            <span style="display: flex; align-items: center; gap: 8px; font-size: 15px"><img src="amis/av/nyx.jpg" alt="" style="width: 24px; height: 24px; border-radius: 50%; object-fit: cover"><span><b>Nyx</b> t'invite sur <b>Fortnite</b></span></span>
            <div style="display: flex; gap: 8px"><span style="height: 32px; padding: 0 14px; border-radius: 999px; background: #F2F2F2; color: #0B0B0B; font-weight: 600; font-size: 14px; display: inline-flex; align-items: center">Rejoindre</span><span style="height: 32px; padding: 0 14px; border-radius: 999px; background: #262626; font-size: 14px; display: inline-flex; align-items: center">Plus tard</span></div>
            </span>
          </div>
        </div></div>
      </div>
    </div>
  </section>

  <!-- Léger -->
  <section style="{W}; padding: 120px 32px 0; display: flex; flex-direction: column; gap: 36px">
    <div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 20px">
      <div style="display: flex; flex-direction: column; gap: 14px">
        <span class="lbl">Léger, gratuit, open source</span>
        <h2 class="ttl" style="font-size: clamp(34px, 4.4vw, 54px); line-height: 1.06">Il se fait oublier<br>quand tu joues.</h2>
      </div>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px">
      {''.join(f'''<div class="tilt">{ZONES}<div class="face card" style="padding: 32px; display: flex; flex-direction: column; gap: 8px"><span class="pop" style="font-family: Oxanium, monospace; font-weight: 700; font-size: 56px; line-height: 1">{n} <span style="font-size: 24px">{u}</span></span><span class="pop" style="color: #A3A3A3; font-size: 16px">{t}</span></div></div>''' for n, u, t in [("5", "Mo", "à télécharger"), ("96", "Mo", "de mémoire, c'est tout"), ("0", "%", "de processeur au repos"), ("0", "€", "gratuit, pour de vrai")])}
    </div>
  </section>

  <!-- News -->
  <section style="{W}; padding: 120px 32px 0; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap">
      <div style="display: flex; flex-direction: column; gap: 12px">
        <span class="lbl">News</span>
        <h2 class="ttl" style="font-size: clamp(30px, 3.6vw, 44px)">Les dernières nouvelles</h2>
      </div>
      <a href="News.dc.html" style="color: #A3A3A3; font-size: 15px">Toutes les news →</a>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 20px">
      {news_card("Article.dc.html", "27 nov. 2026", "Version", "Hurbex sort le 5 décembre", "La v1 arrive dans une semaine. Voici tout ce qu'elle contient.")}
      {news_card("News.dc.html", "26 nov. 2026", "Nouveauté", "Joue avec tes amis", "Connexion avec Discord ou par e-mail, amis en ligne, invitations : tout est là dès la v1.")}
      {news_card("News.dc.html", "25 nov. 2026", "À venir", "Tes jeux rétro dans Hurbex", "Bientôt, tes jeux d'émulateur rejoignent ta bibliothèque.")}
    </div>
  </section>

  <!-- Appel final -->
  <div style="position: relative; margin-top: 60px">
  {wall(3, "both", 28, 84)}
  <section class="above" style="{W}; padding: 160px 32px 160px; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 24px">
    <h2 class="ttl" style="font-size: clamp(40px, 5.6vw, 72px); line-height: 1.02">Range tes launchers.<br>Garde tes jeux.</h2>
    <a class="pill" href="Telecharger.dc.html" style="margin-top: 12px">{PLAY.format(s=14)}Télécharger Hurbex</a>
    <span class="lbl">Gratuit · Windows 10 et 11</span>
  </section>
  </div>
"""

# ---------------------------------------------------------------- Télécharger
dl_body = f"""  <section style="{W}; padding: 96px 32px 0; display: flex; flex-wrap: wrap; gap: 56px; align-items: center">
    <div style="flex: 1 1 440px; display: flex; flex-direction: column; gap: 24px">
      <span style="display: flex; gap: 10px; align-items: center"><span class="lbl">Télécharger</span><span class="tag tagw">Bêta ouverte</span></span>
      <h1 class="ttl" style="font-size: clamp(44px, 6vw, 80px); line-height: 1.0">Prêt en<br>une minute.</h1>
      <p style="margin: 0; font-size: 19px; line-height: 1.6; color: #A3A3A3; max-width: 480px">Hurbex 1.0 arrive en bêta ouverte le 5 décembre. Installe-le, il trouve tes jeux tout seul. Pas de compte, pas de configuration.</p>
      <div style="display: flex; flex-wrap: wrap; gap: 14px; align-items: center">
        <span class="pill" aria-disabled="true" style="background: #262626; color: #F2F2F2; cursor: default">Disponible le 5 décembre</span>
        <a class="pill2" href="{GH}">Suivre le projet sur GitHub</a>
      </div>
      <span style="color: #A3A3A3; font-size: 14px">Le bouton de téléchargement apparaîtra ici le jour de la sortie.</span>
      <div style="display: flex; flex-wrap: wrap; gap: 8px">
        <span class="tag">Bêta 1.0</span><span class="tag">Windows 10 / 11</span><span class="tag">5 Mo</span><span class="tag">Gratuit</span><span class="tag">FR · EN</span>
      </div>
    </div>
    <div style="flex: 1.2 1 480px; min-width: 0" class="floaty">
      {tilt_shot(IMG['main'], "La bibliothèque d'Hurbex", "hero3d")}
    </div>
  </section>

  <section style="{W}; padding: 120px 32px 0; display: flex; flex-direction: column; gap: 28px">
    <h2 class="ttl" style="font-size: clamp(30px, 3.6vw, 44px)">Trois étapes, c'est tout</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 20px">
      {''.join(f'''<div class="tilt">{ZONES}<div class="face card" style="padding: 32px; display: flex; flex-direction: column; gap: 14px"><span class="pop" style="font-family: Oxanium, monospace; font-weight: 700; font-size: 48px; line-height: 1">{n}</span><h3 class="pop" style="margin: 0; font-size: 20px; font-weight: 600">{t}</h3><p class="pop" style="margin: 0; color: #A3A3A3; line-height: 1.6">{d}</p></div></div>''' for n, t, d in [("1", "Télécharge", "Un seul petit fichier de 5 Mo."), ("2", "Installe", "Double-clic, et c'est installé. Pas besoin d'être administrateur."), ("3", "Joue", "Hurbex trouve tes jeux tout seul. Choisis-en un, clique sur Jouer.")])}
    </div>
  </section>

  <section style="{W}; padding: 80px 32px 0">
    <div class="card" style="padding: 36px 40px; display: flex; flex-wrap: wrap; gap: 32px; align-items: center">
      <div style="flex: 1 1 420px; display: flex; flex-direction: column; gap: 10px">
        <span style="font-weight: 600; font-size: 18px">Windows affiche « Windows a protégé votre ordinateur » ?</span>
        <span style="color: #A3A3A3; line-height: 1.6">C'est normal pour un nouveau logiciel indépendant. Clique sur <b style="color: #F2F2F2">Informations complémentaires</b>, puis <b style="color: #F2F2F2">Exécuter quand même</b>. Le code est public sur GitHub.</span>
      </div>
      <div style="flex: 0 1 320px; background: #1a2b4c; border-radius: 12px; padding: 18px 20px; display: flex; flex-direction: column; gap: 10px; font-family: 'Segoe UI', Rubik, sans-serif; color: #ffffff" aria-label="Illustration de la fenêtre Windows SmartScreen">
        <span style="font-size: 16px; font-weight: 600">Windows a protégé votre ordinateur</span>
        <span style="font-size: 13px; text-decoration: underline">Informations complémentaires</span>
        <span style="align-self: flex-end; font-size: 13px; padding: 6px 12px; background: #ffffff; color: #1a2b4c; outline: 2px solid #F2F2F2; outline-offset: 3px">Exécuter quand même</span>
      </div>
    </div>
  </section>

  <section style="{W}; padding: 56px 32px 120px; text-align: center">
    <span class="muted">Tu préfères compiler toi-même ? <a href="{GH}#readme">Tout est sur GitHub →</a></span>
  </section>
"""

# ---------------------------------------------------------------- Stats
BADGES = ["Noctambule", "Marathonien", "Série de 7 jours", "Fidèle", "Touche-à-tout", "Centenaire"]
stats_body = f"""  <section style="{W}; padding: 96px 32px 0; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 22px">
    <span class="lbl">Stats</span>
    <h1 class="ttl" style="font-size: clamp(44px, 6.4vw, 84px); line-height: 1.0">Ta vie de joueur,<br>en chiffres.</h1>
    <p style="margin: 0; font-size: 19px; line-height: 1.6; color: #A3A3A3; max-width: 620px">Hurbex garde la trace de chaque partie, tout seul. Tu n'as rien à faire, juste à jouer.</p>
  </section>

  <section style="{W}; padding: 56px 32px 0">
    <div class="floaty" style="filter: drop-shadow(0 60px 90px #3a4a8a44)">{tilt_shot(IMG['stats'], "Écran des statistiques d'Hurbex", "hero3d")}</div>
  </section>

  <section style="{W}; padding: 120px 32px 0; display: flex; flex-direction: column; gap: 36px">
    <h2 class="ttl" style="font-size: clamp(32px, 4vw, 50px); line-height: 1.06">Tout ce que tu vas découvrir</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 20px">
      {''.join(f'''<div class="tilt">{ZONES}<div class="face card" style="padding: 30px; display: flex; flex-direction: column; gap: 14px; min-height: 200px"><span class="pop">{icon(p)}</span><h3 class="pop ttl" style="font-size: 22px">{t}</h3><p class="pop" style="margin: 0; color: #A3A3A3; line-height: 1.6">{d}</p></div></div>''' for p, t, d in [
        ('<circle cx="12" cy="12" r="9"></circle><path d="M12 7v5l3 2"></path>', "Ton temps de jeu", "Par jeu et au total. Tu sauras enfin combien d'heures tu as mis dans ton jeu préféré."),
        ('<rect x="3" y="5" width="18" height="16" rx="2"></rect><path d="M3 10h18"></path><path d="M8 3v4M16 3v4"></path>', "Tes séries", "Ton calendrier de jeu, tes jours d'affilée, ton jour et ton heure préférés."),
        ('<path d="M4 20V10"></path><path d="M10 20V4"></path><path d="M16 20v-7"></path><path d="M22 20H2"></path>', "Ton top", "Le classement de tes jeux les plus joués, mis à jour après chaque partie."),
        ('<path d="M3 17l5-6 4 4 8-9"></path><path d="M3 21h18"></path>', "Tes FPS", "Les images par seconde de chaque partie, mesurées sans toucher au jeu.")])}
    </div>
  </section>

  <section style="{W}; padding: 120px 32px 0; display: flex; flex-wrap: wrap; gap: 56px; align-items: center">
    <div style="flex: 1 1 380px; display: flex; flex-direction: column; gap: 20px">
      <span class="lbl">Profil</span>
      <h2 class="ttl" style="font-size: clamp(32px, 4vw, 50px); line-height: 1.06">Joue, gagne de l'XP,<br>collectionne.</h2>
      <p style="margin: 0; font-size: 18px; line-height: 1.65; color: #A3A3A3">Chaque heure de jeu te fait monter de niveau. Tes habitudes débloquent des badges. Partage ta carte de joueur en image.</p>
      <div style="display: flex; flex-wrap: wrap; gap: 8px">{''.join(f'<span class="tag">{b}</span>' for b in BADGES)}<span class="tag" style="color: #A3A3A3">…</span></div>
    </div>
    <div style="flex: 1.3 1 480px; min-width: 0">{tilt_shot(IMG['profil'], "Profil du joueur avec niveau et badges")}</div>
  </section>

  <section style="{W}; padding: 100px 32px 120px">
    <div class="card" style="padding: 36px 40px; display: flex; flex-wrap: wrap; gap: 20px; align-items: center; justify-content: space-between">
      <div style="display: flex; gap: 16px; align-items: center">{icon('<rect x="4" y="10" width="16" height="11" rx="2"></rect><path d="M8 10V7a4 4 0 0 1 8 0v3"></path>')}<span style="font-size: 18px"><b>Tes stats restent sur ton PC.</b> <span class="muted">Personne d'autre ne les voit, sauf si tu les partages.</span></span></div>
      <a class="pill2" href="Telecharger.dc.html" style="height: 48px">Essayer Hurbex</a>
    </div>
  </section>
"""

# ---------------------------------------------------------------- News
news_body = f"""  <section style="{W}; padding: 96px 32px 0; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px">
    <div style="display: flex; flex-direction: column; gap: 18px">
      <span class="lbl">News</span>
      <h1 class="ttl" style="font-size: clamp(44px, 6vw, 80px); line-height: 1.0">Quoi de neuf ?</h1>
      <p style="margin: 0; font-size: 18px; line-height: 1.6; color: #A3A3A3; max-width: 560px">Les sorties, les nouveautés et ce qui arrive bientôt dans Hurbex.</p>
    </div>
    <div style="display: flex; flex-wrap: wrap; background: #0B0B0B; border: 1px solid #262626; border-radius: 999px; padding: 5px; gap: 2px" role="group" aria-label="Filtrer les news">
      <sc-for list="{{{{ filters }}}}" as="f" hint-placeholder-count="5">
        <button aria-pressed="{{{{ f.sel }}}}" onClick="{{{{ f.pick }}}}" style="border: 0; cursor: pointer; border-radius: 999px; padding: 10px 18px; font-family: Rubik, sans-serif; font-weight: 500; font-size: 15px; background: {{{{ f.bg }}}}; color: {{{{ f.fg }}}}">{{{{ f.label }}}}</button>
      </sc-for>
    </div>
  </section>

  <section style="{W}; padding: 48px 32px 0">
    <a href="Article.dc.html" class="tilt">{ZONES}<div class="face card" style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 16px">
      <div class="pop" style="flex: 1.3 1 480px; min-width: 0; position: relative">
        <img class="shot" src="{IMG['main']}" alt="La bibliothèque d'Hurbex">
      </div>
      <div class="pop" style="flex: 1 1 340px; padding: 28px; display: flex; flex-direction: column; gap: 16px">
        <div style="display: flex; gap: 8px; align-items: center"><span class="tag tagw">À la une</span><span class="lbl">27 nov. 2026 · Version</span></div>
        <span class="ttl" style="font-size: 38px; line-height: 1.06">La bêta ouverte démarre le 5 décembre</span>
        <span style="color: #A3A3A3; line-height: 1.65; font-size: 17px">Hurbex 1.0 arrive en bêta ouverte : tous tes jeux réunis, tes stats, ton profil. Gratuit, et tes retours façonnent la suite.</span>
        <span style="font-size: 15px; margin-top: 6px">Lire la suite →</span>
      </div>
    </div></a>
  </section>

  <section style="{W}; padding: 28px 32px 120px">
    <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 20px">
      <sc-for list="{{{{ items }}}}" as="n" hint-placeholder-count="5">
        <a href="Article.dc.html" class="tilt">{ZONES}<div class="face card" style="padding: 28px; display: flex; flex-direction: column; gap: 14px; min-height: 190px">
          <span class="lbl pop">{{{{ n.date }}}} · {{{{ n.kind }}}}</span>
          <span class="ttl pop" style="font-size: 23px; line-height: 1.2">{{{{ n.title }}}}</span>
          <span class="pop" style="color: #A3A3A3; line-height: 1.6; font-size: 15px">{{{{ n.text }}}}</span>
        </div></a>
      </sc-for>
    </div>
    <sc-if value="{{{{ empty }}}}" hint-placeholder-val="{{{{ false }}}}">
      <p style="color: #A3A3A3; text-align: center; padding: 48px 0; margin: 0">Pas encore de news dans cette catégorie.</p>
    </sc-if>
  </section>
"""

news_script = """class Component extends DCLogic {
  constructor(props) {
    super(props);
    this.state = { filter: 'all' };
  }
  renderVals() {
    const all = [
      { k: 'avenir', kind: 'À venir', date: '26 nov. 2026', title: 'Bientôt : joue avec tes amis', text: "Connexion avec Discord ou par e-mail, amis en ligne, invitations et chat : la partie amis arrive bientôt dans Hurbex." },
      { k: 'version', kind: 'Version', date: '27 nov. 2026', title: 'Pourquoi une bêta ouverte ?', text: "La 1.0 est gratuite et ouverte à tous, mais encore jeune. Tes retours nous aident à la rendre solide avant la suite." },
      { k: 'avenir', kind: 'À venir', date: '27 nov. 2026', title: 'Ton Hurbex, à ton style', text: "Bientôt, une personnalisation plus poussée : des thèmes variés pour changer les couleurs et l'ambiance de ton launcher." },
      { k: 'avenir', kind: 'À venir', date: '25 nov. 2026', title: 'Tes jeux rétro dans Hurbex', text: "Dolphin, RetroArch, PCSX2… Bientôt, tes jeux d'émulateur rejoignent ta bibliothèque et se lancent en un clic." },
      { k: 'nouveaute', kind: 'Nouveauté', date: '27 nov. 2026', title: 'Hurbex s\\'adapte à ta télé', text: "Agrandis l'interface et profite de ta bibliothèque depuis ton canapé, sur grand écran ou en 4K." },
      { k: 'nouveaute', kind: 'Nouveauté', date: '20 nov. 2026', title: 'Montre ta carte de joueur', text: "Ton niveau, tes badges et tes jeux favoris sur une belle carte à partager avec tes amis." },
      { k: 'correctif', kind: 'Correctif', date: '27 nov. 2026', title: 'Les jeux exigeants se lancent', text: "Les jeux qui demandent les droits administrateur démarrent maintenant sans souci depuis Hurbex." },
      { k: 'coulisses', kind: 'Coulisses', date: '24 nov. 2026', title: 'Pourquoi on a créé Hurbex', text: "Cinq launchers ouverts pour jouer à un seul jeu ? On a voulu faire plus simple." }
    ];
    const defs = [
      { id: 'all', label: 'Tout' },
      { id: 'version', label: 'Versions' },
      { id: 'nouveaute', label: 'Nouveautés' },
      { id: 'avenir', label: 'À venir' },
      { id: 'correctif', label: 'Correctifs' },
      { id: 'coulisses', label: 'Coulisses' }
    ];
    const cur = this.state.filter;
    const filters = defs.map((d) => ({
      label: d.label,
      sel: d.id === cur ? 'true' : 'false',
      bg: d.id === cur ? '#F2F2F2' : 'transparent',
      fg: d.id === cur ? '#0B0B0B' : '#A3A3A3',
      pick: () => this.setState({ filter: d.id })
    }));
    const items = cur === 'all' ? all : all.filter((n) => n.k === cur);
    return { filters, items, empty: items.length === 0 };
  }
}"""

# ---------------------------------------------------------------- Article
art_body = f"""  <article style="max-width: 760px; margin: 0 auto; padding: 72px 32px 0; display: flex; flex-direction: column; gap: 22px">
    <a href="News.dc.html" style="color: #A3A3A3; text-decoration: none; font-size: 15px">← Toutes les news</a>
    <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap"><span class="tag">Version</span><span class="lbl">27 nov. 2026 · 2 min de lecture</span></div>
    <h1 class="ttl" style="font-size: clamp(38px, 5.4vw, 64px); line-height: 1.02">La bêta ouverte démarre le 5 décembre</h1>
    <p style="margin: 0; font-size: 21px; line-height: 1.6; color: #A3A3A3">Le 5 décembre, Hurbex 1.0 arrive en bêta ouverte : gratuite pour tout le monde, et construite avec tes retours.</p>
  </article>

  <div style="max-width: 1040px; margin: 0 auto; padding: 40px 32px 0">{tilt_shot(IMG['main'], "La bibliothèque d'Hurbex", "hero3d")}</div>

  <div class="prose" style="max-width: 760px; margin: 0 auto; padding: 48px 32px 0; display: flex; flex-direction: column; gap: 18px">
    <h2>Ce qu'il y a dans la bêta</h2>
    <ul style="margin: 0; padding-left: 22px; display: flex; flex-direction: column; gap: 8px">
      <li><b>Tous tes jeux au même endroit</b> : Steam, Epic, GOG, Ubisoft, EA, Battle.net, Xbox et plus.</li>
      <li><b>Un clic pour jouer</b>, sans ouvrir le launcher de la boutique.</li>
      <li><b>Tes stats et ton profil</b> : temps de jeu, séries, niveau et badges.</li>
      <li><b>Une recherche instantanée</b>, au clavier ou à la manette.</li>
      <li><b>En français et en anglais.</b></li>
    </ul>
    <h2>Une bêta, c'est quoi ?</h2>
    <p style="margin: 0">Hurbex marche déjà au quotidien, mais il est encore jeune : tu peux croiser un bug ou un jeu mal reconnu. Chaque retour nous aide à le rendre solide. Un clic sur « Donner mon avis » suffit.</p>
    <h2>Et après ?</h2>
    <p style="margin: 0">Bientôt : <b>la partie amis</b> (connexion avec Discord ou par e-mail, qui joue en direct, invitations et chat). Ensuite : <b>des thèmes variés</b> pour personnaliser Hurbex à ton style, et <b>tes jeux d'émulateur</b> (Dolphin, RetroArch, PCSX2…) qui rejoindront ta bibliothèque et se lanceront en un clic, comme les autres.</p>
  </div>

  <section style="max-width: 760px; margin: 0 auto; padding: 56px 32px 0; display: flex; flex-direction: column; gap: 20px">
    <div class="card" style="padding: 28px; display: flex; flex-wrap: wrap; gap: 16px; align-items: center; justify-content: space-between">
      <div style="display: flex; flex-direction: column; gap: 6px">
        <span style="font-weight: 600; font-size: 17px">Une idée, un souci ?</span>
        <span style="color: #A3A3A3; font-size: 15px">Dis-le sur GitHub, chaque retour est lu.</span>
      </div>
      <a href="{GH}/issues/new" style="display: inline-flex; align-items: center; height: 44px; padding: 0 20px; border-radius: 999px; background: #161616; border: 1px solid #262626; color: #F2F2F2; text-decoration: none; font-weight: 500">Donner mon avis</a>
    </div>
    <div style="display: flex; flex-wrap: wrap; gap: 20px; padding: 8px 0 120px">
      <a href="News.dc.html" class="card" style="flex: 1 1 260px; padding: 22px 24px; text-decoration: none; color: #F2F2F2; display: flex; flex-direction: column; gap: 8px">
        <span class="lbl">← Précédente</span>
        <span style="font-weight: 600">Bientôt : joue avec tes amis</span>
      </a>
      <a href="Telecharger.dc.html" class="card" style="flex: 1 1 260px; padding: 22px 24px; text-decoration: none; color: #0B0B0B; background: #F2F2F2; display: flex; flex-direction: column; gap: 8px">
        <span class="lbl" style="color: #404040">Essayer</span>
        <span style="font-weight: 600">Rejoindre la bêta →</span>
      </a>
    </div>
  </section>
"""

pages = {
    "Main.dc.html": ("Hurbex — Tous tes jeux. Un seul endroit.", "home", main_body, 5200, None),
    "Telecharger.dc.html": ("Hurbex — Télécharger", "dl", dl_body, 1900, None),
    "Stats.dc.html": ("Hurbex — Stats", "stats", stats_body, 3300, None),
    "News.dc.html": ("Hurbex — News", "news", news_body, 1900, news_script),
    "Article.dc.html": ("Hurbex — La bêta ouverte démarre le 5 décembre", "news", art_body, 2300, None),
}
for name, (title, active, body, h, script) in pages.items():
    (OUT / name).write_text(page(title, active, body, h, script), encoding="utf-8")
    print(name, len(body))
