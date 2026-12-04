// What every page shares: the header on top, the footer at the bottom, the page in between.
import { Suspense, useEffect } from 'react';
import { Link, NavLink, Outlet, useLocation } from 'react-router-dom';
import site from '../../content/site.json';
import { useT, type Lang } from '../i18n/i18n';
import { asset, PlayIcon } from './bits';

function LangSwitch() {
  const { lang, setLang, d } = useT();
  const btn = (l: Lang) => (
    <button type="button" className={`lang${lang === l ? ' on' : ''}`} aria-pressed={lang === l} onClick={() => setLang(l)}>
      {l.toUpperCase()}
    </button>
  );
  return (
    <div className="langs" role="group" aria-label={d.nav.langAria}>
      {btn('fr')}
      {btn('en')}
    </div>
  );
}

function Header() {
  const { d } = useT();
  const navClass = ({ isActive }: { isActive: boolean }) => `nav${isActive ? ' on' : ''}`;
  return (
    <header className="top">
      <div className="top-in">
        <Link to="/" className="brand" aria-label={d.nav.homeAria}>
          <img src={asset('brand/hurbex-logo.png')} alt="Hurbex" width={129} height={22} />
        </Link>
        <nav className="navs" aria-label={d.nav.mainAria}>
          <Link className="nav" to={{ pathname: '/', hash: '#fonctionnalites' }}>{d.nav.features}</Link>
          <Link className="nav" to={{ pathname: '/', hash: '#amis' }}>{d.nav.friends}</Link>
          <NavLink className={navClass} to="/stats">{d.nav.stats}</NavLink>
          <NavLink className={navClass} to="/news">{d.nav.news}</NavLink>
          <a className="nav" href={site.links.github}>{d.nav.github}</a>
        </nav>
        <LangSwitch />
        <Link to="/telecharger" className="pill small top-dl"><PlayIcon />{d.nav.download}</Link>
      </div>
    </header>
  );
}

function Footer() {
  const { d, setLang } = useT();
  return (
    <footer className="foot">
      <div className="foot-in">
        <div className="foot-cols">
          <div className="foot-brand">
            <img src={asset('brand/hurbex-logo.png')} alt="Hurbex" width={140} height={24} loading="lazy" />
            <p>{d.footer.tagline}</p>
          </div>
          <div className="foot-col">
            <span className="lbl">{d.footer.site}</span>
            <Link className="flink" to="/telecharger">{d.footer.download}</Link>
            <Link className="flink" to="/stats">{d.footer.stats}</Link>
            <Link className="flink" to="/news">{d.footer.news}</Link>
            <Link className="flink" to="/changelog">{d.footer.changelog}</Link>
            <a className="flink" href={site.links.github}>{d.footer.source}</a>
          </div>
          <div className="foot-col wide">
            <span className="lbl">{d.footer.feedback}</span>
            <a className="flink" href={site.links.issues}>{d.footer.bug}</a>
            <a className="flink" href={site.links.issues}>{d.footer.idea}</a>
            <span className="small-note">{d.footer.feedbackNote}</span>
          </div>
          <div className="foot-col">
            <span className="lbl">{d.footer.legalTitle}</span>
            <Link className="flink" to="/mentions-legales">{d.footer.legal}</Link>
            <Link className="flink" to="/conditions-utilisation">{d.footer.terms}</Link>
            <Link className="flink" to="/confidentialite">{d.footer.privacy}</Link>
          </div>
          <div className="foot-col">
            <span className="lbl">{d.footer.follow}</span>
            <div className="tags">
              <a href={site.links.github} className="tag">GitHub</a>
              {/* Social networks: add them in content/site.json -> "social": [{ "name": "…", "url": "…" }] */}
              {(site.social as { name: string; url: string }[]).map((s) => (
                <a key={s.url} href={s.url} className="tag">{s.name}</a>
              ))}
            </div>
          </div>
        </div>
        <div className="foot-bottom">
          <span>{d.footer.copyright}</span>
          <span className="foot-links">
            <span>
              <button type="button" className="textbtn" onClick={() => setLang('fr')}>Français</button> ·{' '}
              <button type="button" className="textbtn" onClick={() => setLang('en')}>English</button>
            </span>
          </span>
        </div>
      </div>
    </footer>
  );
}

/** Goes back to the top on each new page, or to #amis / #fonctionnalites when the link asks for it. */
function ScrollManager() {
  const { pathname, hash } = useLocation();
  useEffect(() => {
    if (hash) {
      document.getElementById(hash.slice(1))?.scrollIntoView();
    } else {
      window.scrollTo(0, 0);
    }
  }, [pathname, hash]);
  return null;
}

export default function Layout() {
  return (
    <div className="site">
      <ScrollManager />
      <Header />
      <main>
        {/* While a page that loads on demand (news, legal) arrives: an empty space, the header stays. */}
        <Suspense fallback={<div className="page-loading" />}>
          <Outlet />
        </Suspense>
      </main>
      <Footer />
    </div>
  );
}
