// The download block of the Download page: text, button, hint and tags.
// Before the release: "Available on 5 December" (disabled) and a link to follow the project.
import site from '../../content/site.json';
import { fill, formatDate, useT } from '../i18n/i18n';

export default function DownloadButton() {
  const { d, lang } = useT();
  const t = d.download;
  const date = formatDate(site.releaseDate, lang, { day: 'numeric', month: 'long' });
  const version = site.version;
  const size = fill(t.mb, { n: site.downloadSizeMb });

  return (
    <>
      <p className="lead max480">{fill(t.textBefore, { version, date })}</p>
      <div className="btns">
        <span className="pill off" aria-disabled="true">{fill(t.soon, { date })}</span>
        <a className="pill2" href={site.links.github}>{t.follow}</a>
      </div>
      <span className="muted f14">{t.hintBefore}</span>
      <div className="tags">
        <span className="tag">{fill(site.beta ? t.tagBeta : t.tagVersion, { version })}</span>
        {t.tags.map((tag) => (
          <span key={tag} className="tag">{fill(tag, { size })}</span>
        ))}
      </div>
    </>
  );
}
