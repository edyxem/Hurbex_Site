// Legal notice (/mentions-legales) and privacy policy (/confidentialite),
// written in Markdown in content/legal/<name>.<lang>.md.
import Markdown from '../components/Markdown';
import { usePageTitle } from '../components/bits';
import { useT } from '../i18n/i18n';

const files = import.meta.glob('../../content/legal/*.md', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;

export default function Legal({ name }: { name: 'mentions-legales' | 'confidentialite' }) {
  const { d, lang } = useT();
  usePageTitle(name === 'mentions-legales' ? d.meta.legal : d.meta.privacy);
  const text = files[`../../content/legal/${name}.${lang}.md`] ?? files[`../../content/legal/${name}.fr.md`] ?? '';
  return (
    <div className="narrow legal">
      <Markdown text={text} />
    </div>
  );
}
