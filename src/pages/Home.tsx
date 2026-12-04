// Home page (mockup screen Main).
import { Link } from 'react-router-dom';
import site from '../../content/site.json';
import CoverWall from '../components/CoverWall';
import NewsCard from '../components/NewsCard';
import { asset, GitHubIcon, Icon, PlayIcon, Rich, Shot, Tilt, TiltShot, usePageTitle, type ShotName } from '../components/bits';
import { fill, formatDate, useT } from '../i18n/i18n';

const STORES = ['Steam', 'Epic Games', 'GOG', 'Ubisoft Connect', 'EA app', 'Battle.net', 'Xbox', 'Riot', 'HoYoPlay', 'Rockstar'];
const FEATURE_SHOTS: ShotName[] = ['game', 'palette', 'stats', 'profile'];

const FRIEND_ICONS = [
  <><path d="M16 11a4 4 0 1 0-8 0" /><rect x="3" y="11" width="18" height="10" rx="3" /></>,
  <><circle cx="12" cy="12" r="3" /><path d="M5 12a7 7 0 0 1 14 0" /><path d="M2 12a10 10 0 0 1 20 0" /></>,
  <><path d="M5 12h14" /><path d="M13 6l6 6-6 6" /></>,
  <path d="M4 5h16v11H8l-4 4z" />,
];

/** One friend playing now: blurred cover behind, avatar with a white ring, the real cover. */
function Friend({ avatar, cover, name, game, since, invite }: { avatar: string; cover: string; name: string; game: string; since: string; invite?: boolean }) {
  const { d } = useT();
  return (
    <div className="friend">
      <img className="friend-bg" src={asset(`amis/cv/${cover}.webp`)} alt="" loading="lazy" />
      <img className="friend-av" src={asset(`amis/av/${avatar}.webp`)} alt="" loading="lazy" />
      <span className="friend-txt">
        <span className="friend-name">{name} {invite && <span className="tag tagw mini">{d.home.friends.invites}</span>}</span>
        <span className="friend-game">{game} · {since}</span>
      </span>
      <img className="friend-cv" src={asset(`amis/cv/${cover}.webp`)} alt={game} loading="lazy" />
      <span className="chip">{d.home.friends.join}</span>
    </div>
  );
}

export default function Home() {
  const { d, lang } = useT();
  const h = d.home;
  usePageTitle(d.meta.home);
  const dateYear = formatDate(site.releaseDate, lang, { day: 'numeric', month: 'long', year: 'numeric' });
  // Before the release date: "Out on 5 December 2026". From that day on: "Version 1.0 out now".
  const released = Date.now() >= Date.parse(site.releaseDate + 'T00:00:00Z');

  return (
    <>
      {/* Hero */}
      <div className="rel">
        <CoverWall rows={6} />
        <section className="wrap above hero">
          <span className="badge">
            <span className="dot" />
            <span className="lbl white">{released ? fill(h.badgeOut, { version: site.version }) : fill(h.badge, { dateYear })}</span>
          </span>
          <h1 className="ttl h-hero"><Rich text={h.title} /></h1>
          <p className="lead hero-text">{h.text}</p>
          <div className="btns center">
            <Link className="pill" to="/telecharger"><PlayIcon size={14} />{h.download}</Link>
            <a className="pill2" href={site.links.github}><GitHubIcon />{h.github}</a>
          </div>
          <span className="lbl">{h.note}</span>
        </section>
        <section className="wrap above hero-shot">
          <div className="floaty glow">
            <TiltShot name="home" alt={h.heroAlt} hero eager />
          </div>
        </section>
      </div>

      {/* Stores: right under the top, so a visitor sees at once that their games are covered */}
      <section className="stores">
        <span className="lbl">{h.stores.label}</span>
        <div className="marquee-box">
          <div className="marquee">
            {[0, 1].map((copy) =>
              [...STORES, h.stores.folders].map((s) => (
                <span key={`${copy}-${s}`} className="tag big" aria-hidden={copy === 1 || undefined}>{s}</span>
              )),
            )}
          </div>
        </div>
      </section>

      {/* The idea */}
      <section className="wrap sec split">
        <div className="col g20 grow1 basis380">
          <span className="lbl">{h.principle.label}</span>
          <h2 className="ttl h-l"><Rich text={h.principle.title} /></h2>
          <p className="body max460">{h.principle.text}</p>
          <div className="card note-card max460">
            <Icon><path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z" /><path d="M10 11l4 2.5-4 2.5z" /></Icon>
            <span className="col g6">
              <span className="strong17">{h.principle.folderTitle}</span>
              <span className="muted lh16">{h.principle.folderText}</span>
            </span>
          </div>
        </div>
        <div className="grow14 basis520">
          <TiltShot name="session" alt={h.principle.shotAlt} />
        </div>
      </section>

      {/* Features */}
      <section id="fonctionnalites" className="wrap sec col g40">
        <div className="col g14 max700">
          <span className="lbl">{h.features.label}</span>
          <h2 className="ttl h-m">{h.features.title}</h2>
        </div>
        <div className="grid g24 min420">
          {h.features.items.map((f, i) => (
            <Tilt key={f.title} faceClass="card feature">
              <Shot name={FEATURE_SHOTS[i]} alt={f.alt} className="shot pop r14" />
              <div className="pop col g8 px8">
                <h3 className="ttl h-card">{f.title}</h3>
                <p className="muted lh16 m0 f16">{f.text}</p>
              </div>
            </Tilt>
          ))}
        </div>
      </section>

      {/* Light: runs on a modest PC. The full minimum configuration is on the Download page. */}
      <section id="leger" className="wrap sec col g36">
        <div className="col g14">
          <span className="lbl">{h.light.label}</span>
          <h2 className="ttl h-m"><Rich text={h.light.title} /></h2>
          <p className="body max560 m0">{h.light.text}</p>
        </div>
        <div className="grid g20 min240">
          {h.light.items.map((s) => (
            <Tilt key={s.t} faceClass="card p32 col g8">
              <span className="pop num56">{s.n} <span className="num-unit">{s.u}</span></span>
              <span className="pop muted f16">{s.t}</span>
            </Tilt>
          ))}
        </div>
        <div className="card min-config">
          <span className="col g6">
            <span className="lbl">{h.light.minTitle}</span>
            <span className="f16">{h.light.min}</span>
          </span>
          <Link to={{ pathname: '/telecharger', hash: '#configuration' }} className="muted-link">{h.light.more}</Link>
        </div>
      </section>

      {/* Friends */}
      <section id="amis" className="wrap sec">
        <div className="card friends-box">
          <div className="col g22 grow1 basis380">
            <span className="tag tagw self-start">{h.friends.soon}</span>
            <h2 className="ttl h-l"><Rich text={h.friends.title} /></h2>
            <p className="body max460">{h.friends.text}</p>
            <div className="points">
              {h.friends.points.map((p, i) => (
                <div key={p} className="point"><Icon>{FRIEND_ICONS[i]}</Icon><span>{p}</span></div>
              ))}
            </div>
          </div>
          <div className="friends-demo">
            <Tilt faceClass="r24">
              <div className="card live">
                <div className="live-head"><span className="lbl white">{h.friends.live}</span><span className="tag">3</span></div>
                <Friend avatar="kaze" cover="valorant" name="Kaze" game="VALORANT" since={h.friends.since[0]} invite />
                <Friend avatar="yuna" cover="eldenring" name="Yuna" game="ELDEN RING" since={h.friends.since[1]} />
                <Friend avatar="shiro" cover="rivals" name="Shiro" game="Marvel Rivals" since={h.friends.since[2]} />
              </div>
              <div className="pop2 invite">
                <img src={asset('amis/cv/fortnite.webp')} alt="Fortnite" className="invite-cv" loading="lazy" />
                <span className="col g10">
                  <span className="invite-who">
                    <img src={asset('amis/av/nyx.webp')} alt="" loading="lazy" />
                    <span><Rich text={h.friends.invite} /></span>
                  </span>
                  <span className="row g8">
                    <span className="chip">{h.friends.join}</span>
                    <span className="chip dark">{h.friends.later}</span>
                  </span>
                </span>
              </div>
            </Tilt>
          </div>
        </div>
      </section>

      {/* News */}
      <section className="wrap sec col g28">
        <div className="row-between">
          <div className="col g12">
            <span className="lbl">{h.news.label}</span>
            <h2 className="ttl h-s">{h.news.title}</h2>
          </div>
          <Link to="/news" className="muted-link">{h.news.all}</Link>
        </div>
        <div className="grid g20 min300">
          {h.news.cards.map((c) => (
            <NewsCard key={c.slug} slug={c.slug} date={c.date} category={c.category} title={c.title} text={c.text} />
          ))}
        </div>
      </section>

      {/* Final call */}
      <div className="rel final">
        <CoverWall rows={3} per={28} offset={84} both />
        <section className="wrap above cta">
          <h2 className="ttl h-cta"><Rich text={h.cta.title} /></h2>
          <Link className="pill mt12" to="/telecharger"><PlayIcon size={14} />{h.cta.button}</Link>
          <span className="lbl">{h.cta.note}</span>
        </section>
      </div>
    </>
  );
}
