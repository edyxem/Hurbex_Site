// Shows a Markdown text (news article, legal page) as HTML.
// Links that start with "/" stay inside the site; the others open normally.
import ReactMarkdown, { type Components } from 'react-markdown';
import { Link } from 'react-router-dom';

const components: Components = {
  a: ({ href = '', children }) => (href.startsWith('/') ? <Link to={href}>{children}</Link> : <a href={href}>{children}</a>),
};

export default function Markdown({ text }: { text: string }) {
  return (
    <div className="prose">
      <ReactMarkdown components={components}>{text}</ReactMarkdown>
    </div>
  );
}
