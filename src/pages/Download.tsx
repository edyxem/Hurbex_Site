// Download page (mockup screen Telecharger).
import { Link } from 'react-router-dom';
import site from '../../content/site.json';
import DownloadButton from '../components/DownloadButton';
import { Rich, Tilt, TiltShot, usePageTitle } from '../components/bits';
import { fill, useT } from '../i18n/i18n';

export default function Download() {
  const { d } = useT();
  const t = d.download;
  usePageTitle(d.meta.download);
  const size = fill(t.mb, { n: site.downloadSizeMb });

  return (
    <>
      <section className="wrap page-top split">
        <div className="col g24 grow1 basis440">
          <span className="row g10">
            <span className="lbl">{t.label}</span>
            {site.beta && <span className="tag tagw">{t.betaTag}</span>}
          </span>
          <h1 className="ttl h-page"><Rich text={t.title} /></h1>
          <DownloadButton />
        </div>
        <div className="grow12 basis480 floaty">
          <TiltShot name="home" alt={t.shotAlt} hero eager />
        </div>
      </section>

      <section className="wrap sec col g28">
        <h2 className="ttl h-s">{t.stepsTitle}</h2>
        <div className="grid g20 min280">
          {t.steps.map((s, i) => (
            <Tilt key={s.t} faceClass="card p32 col g14">
              <span className="pop num48">{i + 1}</span>
              <h3 className="pop h3">{s.t}</h3>
              <p className="pop muted lh16 m0">{fill(s.d, { size })}</p>
            </Tilt>
          ))}
        </div>
      </section>

      {/* Minimum configuration (the home page links here with #configuration) */}
      <section id="configuration" className="wrap pt80 col g28">
        <h2 className="ttl h-s">{t.configTitle}</h2>
        <div className="card config">
          {t.config.map((c) => (
            <div key={c.k} className="config-item">
              <span className="lbl">{c.k}</span>
              <span className="strong17">{c.v}</span>
            </div>
          ))}
        </div>
        <p className="muted lh16 m0">{t.configNote}</p>
      </section>

      <section className="wrap pt80">
        <div className="card smart">
          <div className="col g10 grow1 basis420">
            <span className="strong18">{t.smartTitle}</span>
            <span className="muted lh16 smart-text"><Rich text={t.smartText} /></span>
          </div>
          <div className="smart-win" aria-label={t.smartAria} role="img">
            <span className="smart-win-title">{t.smartWinTitle}</span>
            <span className="smart-win-more">{t.smartWinMore}</span>
            <span className="smart-win-run">{t.smartWinRun}</span>
          </div>
        </div>
      </section>

      <section className="wrap build-note">
        <span className="muted">{t.changelog} <Link to="/changelog">{t.changelogLink}</Link></span>
        <span className="muted">{t.build} <a href={`${site.links.github}#readme`}>{t.buildLink}</a></span>
      </section>
    </>
  );
}
