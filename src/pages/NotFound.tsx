// Shown for an address that does not exist.
import { Link } from 'react-router-dom';
import { usePageTitle } from '../components/bits';
import { useT } from '../i18n/i18n';

export default function NotFound() {
  const { d } = useT();
  usePageTitle(d.meta.notFound);
  return (
    <section className="wrap page-top col center-x g22 notfound">
      <h1 className="ttl h-page">{d.notFound.title}</h1>
      <p className="lead">{d.notFound.text}</p>
      <Link className="pill" to="/">{d.notFound.home}</Link>
    </section>
  );
}
