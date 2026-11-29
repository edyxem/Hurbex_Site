// Stats page (mockup screen Stats).
import { Link } from 'react-router-dom';
import { Icon, Rich, Tilt, TiltShot, usePageTitle } from '../components/bits';
import { useT } from '../i18n/i18n';

const ICONS = [
  <><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>,
  <><rect x="3" y="5" width="18" height="16" rx="2" /><path d="M3 10h18" /><path d="M8 3v4M16 3v4" /></>,
  <><path d="M4 20V10" /><path d="M10 20V4" /><path d="M16 20v-7" /><path d="M22 20H2" /></>,
  <><path d="M3 17l5-6 4 4 8-9" /><path d="M3 21h18" /></>,
];

export default function Stats() {
  const { d } = useT();
  const s = d.stats;
  usePageTitle(d.meta.stats);

  return (
    <>
      <section className="wrap page-top col center-x g22">
        <span className="lbl">{s.label}</span>
        <h1 className="ttl h-page2"><Rich text={s.title} /></h1>
        <p className="lead max620">{s.text}</p>
      </section>

      <section className="wrap pt56">
        <div className="floaty glow2"><TiltShot name="stats" alt={s.shotAlt} hero eager /></div>
      </section>

      <section className="wrap sec col g36">
        <h2 className="ttl h-m2">{s.discover}</h2>
        <div className="grid g20 min250">
          {s.items.map((it, i) => (
            <Tilt key={it.t} faceClass="card p30 col g14 minh200">
              <span className="pop"><Icon>{ICONS[i]}</Icon></span>
              <h3 className="pop ttl h-news-s">{it.t}</h3>
              <p className="pop muted lh16 m0">{it.d}</p>
            </Tilt>
          ))}
        </div>
      </section>

      <section className="wrap sec split">
        <div className="col g20 grow1 basis380">
          <span className="lbl">{s.profileLabel}</span>
          <h2 className="ttl h-m2"><Rich text={s.profileTitle} /></h2>
          <p className="body m0">{s.profileText}</p>
          <div className="tags">
            {s.badges.map((b) => <span key={b} className="tag">{b}</span>)}
            <span className="tag muted">…</span>
          </div>
        </div>
        <div className="grow13 basis480"><TiltShot name="profile" alt={s.profileAlt} /></div>
      </section>

      <section className="wrap private-sec">
        <div className="card private">
          <div className="row g16 center-y">
            <Icon><rect x="4" y="10" width="16" height="11" rx="2" /><path d="M8 10V7a4 4 0 0 1 8 0v3" /></Icon>
            <span className="f18"><b>{s.privateStrong}</b> <span className="muted">{s.privateText}</span></span>
          </div>
          <Link className="pill2 h48" to="/telecharger">{s.try}</Link>
        </div>
      </section>
    </>
  );
}
