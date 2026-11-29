// News page (mockup screen News): the featured article, then every news, with category filters.
import { useState } from 'react';
import { Link } from 'react-router-dom';
import NewsCard from '../components/NewsCard';
import { Shot, usePageTitle, type ShotName } from '../components/bits';
import { useTilt } from '../components/useTilt';
import { shortDate, useT } from '../i18n/i18n';
import { allNews, CATEGORIES, type Category } from '../lib/news';

type Filter = 'all' | Category;

export default function News() {
  const { d, lang } = useT();
  const t = d.news;
  usePageTitle(d.meta.news);
  const [filter, setFilter] = useState<Filter>('all');
  const tilt = useTilt();

  const news = allNews(lang);
  const featured = news.find((n) => n.featured);
  const rest = news.filter((n) => n !== featured && (filter === 'all' || n.category === filter));
  const filters: Filter[] = ['all', ...CATEGORIES];

  return (
    <>
      <section className="wrap page-top row-between end">
        <div className="col g18">
          <span className="lbl">{t.label}</span>
          <h1 className="ttl h-page">{t.title}</h1>
          <p className="body max560 m0">{t.text}</p>
        </div>
        <div className="filters" role="group" aria-label={t.filterAria}>
          {filters.map((f) => (
            <button key={f} type="button" className={`filter${f === filter ? ' on' : ''}`} aria-pressed={f === filter} onClick={() => setFilter(f)}>
              {t.filters[f]}
            </button>
          ))}
        </div>
      </section>

      {featured && (filter === 'all' || featured.category === filter) && (
        <section className="wrap pt48">
          <Link to={`/news/${featured.slug}`} className="tilt" {...tilt.handlers}>
            <div ref={tilt.face} className="face card featured">
              {featured.image && (
                <div className="pop featured-img">
                  <Shot name={featured.image as ShotName} alt={featured.title} />
                </div>
              )}
              <div className="pop featured-txt">
                <div className="row g8 center-y">
                  <span className="tag tagw">{t.featured}</span>
                  <span className="lbl">{shortDate(featured.date, lang)} · {t.kinds[featured.category]}</span>
                </div>
                <span className="ttl h-featured">{featured.title}</span>
                <span className="muted lh165 f17">{featured.summary}</span>
                <span className="f15 mt6">{t.readMore}</span>
              </div>
            </div>
          </Link>
        </section>
      )}

      <section className="wrap news-list">
        <div className="grid g20 fill340">
          {rest.map((n) => (
            <NewsCard key={n.slug} slug={n.slug} date={n.date} category={n.category} title={n.title} text={n.summary} tall />
          ))}
        </div>
        {rest.length === 0 && !(featured && featured.category === filter) && <p className="muted empty">{t.empty}</p>}
      </section>
    </>
  );
}
