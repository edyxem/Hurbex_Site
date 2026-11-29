// One news article (mockup screen Article), at /news/<slug>.
import { Link, useParams } from 'react-router-dom';
import site from '../../content/site.json';
import Markdown from '../components/Markdown';
import { TiltShot, usePageTitle, type ShotName } from '../components/bits';
import { fill, shortDate, useT } from '../i18n/i18n';
import { allNews, readMinutes } from '../lib/news';
import NotFound from './NotFound';

export default function Article() {
  const { slug = '' } = useParams();
  const { d, lang } = useT();
  const t = d.article;
  const news = allNews(lang);
  const i = news.findIndex((n) => n.slug === slug);
  const n = news[i];
  usePageTitle(n ? `Hurbex — ${n.title}` : d.meta.notFound);
  if (!n) return <NotFound />;
  const previous = news[i + 1]; // the list is newest first, so the next one is older

  return (
    <>
      <article className="narrow article-head">
        <Link to="/news" className="muted-link">{t.back}</Link>
        <div className="row g10 center-y wrap-row">
          <span className="tag">{d.news.kinds[n.category]}</span>
          <span className="lbl">{shortDate(n.date, lang)} · {fill(t.readTime, { n: readMinutes(n) })}</span>
        </div>
        <h1 className="ttl h-article">{n.title}</h1>
        <p className="lead-article">{n.lead ?? n.summary}</p>
      </article>

      {n.image && (
        <div className="article-img">
          <TiltShot name={n.image as ShotName} alt={n.title} hero eager />
        </div>
      )}

      {n.body && (
        <div className="narrow article-body">
          <Markdown text={n.body} />
        </div>
      )}

      <section className="narrow article-foot">
        <div className="card feedback">
          <div className="col g6">
            <span className="strong17">{t.feedbackTitle}</span>
            <span className="muted f15">{t.feedbackText}</span>
          </div>
          <a href={site.links.issues} className="btn-dark">{t.feedbackButton}</a>
        </div>
        <div className="prev-next">
          {previous && (
            <Link to={`/news/${previous.slug}`} className="card pn">
              <span className="lbl">{t.previous}</span>
              <span className="strong">{previous.title}</span>
            </Link>
          )}
          <Link to="/telecharger" className="card pn light">
            <span className="lbl">{t.tryLabel}</span>
            <span className="strong">{site.beta ? t.tryBeta : t.tryStable}</span>
          </Link>
        </div>
      </section>
    </>
  );
}
