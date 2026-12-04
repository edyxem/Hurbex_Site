// Legal pages: legal notice (/mentions-legales), terms of use (/conditions-utilisation) and
// privacy policy (/confidentialite), written in Markdown in content/legal/<name>.<lang>.md.
// A menu on the left links the three pages (on a phone it goes above the text).
import { NavLink } from 'react-router-dom';
import Markdown from '../components/Markdown';
import { usePageTitle } from '../components/bits';
import { useT } from '../i18n/i18n';

const files = import.meta.glob('../../content/legal/*.md', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;

export type LegalName = 'mentions-legales' | 'conditions-utilisation' | 'confidentialite';

export default function Legal({ name }: { name: LegalName }) {
  const { d, lang } = useT();
  const pages: { name: LegalName; label: string; title: string }[] = [
    { name: 'mentions-legales', label: d.footer.legal, title: d.meta.legal },
    { name: 'conditions-utilisation', label: d.footer.terms, title: d.meta.terms },
    { name: 'confidentialite', label: d.footer.privacy, title: d.meta.privacy },
  ];
  usePageTitle(pages.find((p) => p.name === name)!.title);
  const text = files[`../../content/legal/${name}.${lang}.md`] ?? files[`../../content/legal/${name}.fr.md`] ?? '';
  return (
    <div className="wrap legal legal-layout">
      <nav className="legal-nav" aria-label={d.footer.legalTitle}>
        <span className="lbl">{d.footer.legalTitle}</span>
        {pages.map((p) => (
          <NavLink key={p.name} to={`/${p.name}`} className={({ isActive }) => `legal-link${isActive ? ' on' : ''}`}>
            {p.label}
          </NavLink>
        ))}
      </nav>
      <div className="legal-text">
        <Markdown text={text} />
      </div>
    </div>
  );
}
