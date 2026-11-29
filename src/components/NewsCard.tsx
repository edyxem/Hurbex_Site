// One news card (date · category, title, short text) that tilts and opens the article.
import { Link } from 'react-router-dom';
import { shortDate, useT } from '../i18n/i18n';
import type { Category } from '../lib/news';
import { useTilt } from './useTilt';

type Props = { slug: string; date: string; category: string; title: string; text: string; tall?: boolean };

export default function NewsCard({ slug, date, category, title, text, tall = false }: Props) {
  const { d, lang } = useT();
  const { face, handlers } = useTilt();
  const kind = d.news.kinds[category as Category] ?? category;
  return (
    <Link to={`/news/${slug}`} className="tilt" {...handlers}>
      <div ref={face} className={`face card news-card${tall ? ' tall' : ''}`}>
        <span className="lbl pop">{shortDate(date, lang)} · {kind}</span>
        <span className={`ttl pop ${tall ? 'h-news' : 'h-news-s'}`}>{title}</span>
        <span className="pop muted lh16 f15">{text}</span>
      </div>
    </Link>
  );
}
