// Changelog page (/changelog): what changes in each version of Hurbex.
// The text is not copied here: the page reads the app's own CHANGELOG.fr.md / CHANGELOG.md on
// GitHub (branch main) each time it opens. Update the changelog in the app repository, and the
// website shows it at once, with nothing to publish here.
import { useEffect, useState } from 'react';
import site from '../../content/site.json';
import Markdown from '../components/Markdown';
import { usePageTitle } from '../components/bits';
import { useT } from '../i18n/i18n';

type State = { status: 'loading' } | { status: 'ok'; text: string } | { status: 'error' };

/** Removes the "English · Français" line at the top, gives the page its own title ("Changelog")
 *  and turns relative links into GitHub links. */
function prepare(md: string, title: string): string {
  const lines = md.split(/\r?\n/);
  while (lines.length && !lines[0].startsWith('#')) lines.shift();
  if (lines.length && lines[0].startsWith('# ')) lines[0] = `# ${title}`;
  return lines.join('\n').replace(/\]\((?!https?:|#|mailto:)([^)]+)\)/g, `](${site.links.changelogPage}$1)`);
}

export default function Changelog() {
  const { d, lang } = useT();
  const t = d.changelog;
  usePageTitle(d.meta.changelog);
  const file = lang === 'fr' ? 'CHANGELOG.fr.md' : 'CHANGELOG.md';
  const [state, setState] = useState<State>({ status: 'loading' });

  useEffect(() => {
    const ctrl = new AbortController();
    setState({ status: 'loading' });
    fetch(site.links.changelogRaw + file, { signal: ctrl.signal })
      .then((res) => {
        if (!res.ok) throw new Error(`GitHub answered ${res.status}`);
        return res.text();
      })
      .then((text) => setState({ status: 'ok', text: prepare(text, t.title) }))
      .catch((e: unknown) => {
        if (!ctrl.signal.aborted) {
          console.warn('Hurbex changelog lookup failed:', e);
          setState({ status: 'error' });
        }
      });
    return () => ctrl.abort();
  }, [file, t.title]);

  return (
    <div className="narrow legal changelog">
      {state.status === 'loading' && <p className="muted page-loading">{t.loading}</p>}
      {state.status === 'ok' && <Markdown text={state.text} />}
      {state.status === 'error' && (
        <div className="col g14">
          <h1 className="ttl h-page">{t.title}</h1>
          <p className="muted">{t.error}</p>
          <a className="pill2 self-start" href={site.links.changelogPage + file}>{t.errorLink}</a>
        </div>
      )}
    </div>
  );
}
