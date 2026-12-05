// The download block of the Download page: text, button, hint and tags.
// - no release on GitHub yet: "Available on 5 December" (disabled) + "Follow the project on GitHub";
// - release found: "Download" (the version tag next to it still says "Beta 1.0" while content/site.json says "beta": true),
//   linking the Hurbex-<version>-setup.exe file, with its version and size;
// - GitHub unreachable: a link to the releases page.
import site from '../../content/site.json';
import { fill, formatDate, useT } from '../i18n/i18n';
import { useLatestRelease } from '../lib/release';
import { PlayIcon } from './bits';

export default function DownloadButton() {
  const { d, lang } = useT();
  const t = d.download;
  const state = useLatestRelease();
  const date = formatDate(site.releaseDate, lang, { day: 'numeric', month: 'long' });
  const mb = (bytes: number) =>
    fill(t.mb, { n: new Intl.NumberFormat(lang === 'fr' ? 'fr-FR' : 'en-GB', { maximumFractionDigits: 1 }).format(bytes / 1048576) });

  const release = state.status === 'found' ? state.release : null;
  // The beta wording comes from site.json; GitHub's "pre-release" box also counts.
  const beta = site.beta || (release?.prerelease ?? false);
  const version = release ? release.version : site.version;
  const size = release ? mb(release.size) : fill(t.mb, { n: site.downloadSizeMb });
  const released = state.status === 'found' || (state.status === 'error' && new Date().toISOString().slice(0, 10) >= site.releaseDate);

  return (
    <>
      <p className="lead max480">
        {fill(released ? (beta ? t.textAfter : t.textAfterStable) : t.textBefore, { version: site.version, date })}
      </p>
      <div className="btns">
        {state.status === 'loading' && <span className="pill off" aria-disabled="true">{t.loading}</span>}
        {state.status === 'none' && <span className="pill off" aria-disabled="true">{fill(t.soon, { date })}</span>}
        {release && (
          <a className="pill" href={release.url}>
            <PlayIcon size={14} />
            {t.button}
          </a>
        )}
        {state.status === 'error' && <a className="pill" href={site.links.releases}>{t.errorLink}</a>}
        <a className="pill2" href={site.links.github}>{t.follow}</a>
      </div>
      <span className="muted f14" aria-live="polite">
        {release && fill(t.hintAfter, { version: release.version, size })}
        {state.status === 'none' && t.hintBefore}
        {state.status === 'error' && t.error}
      </span>
      <div className="tags">
        <span className="tag">{fill(beta ? t.tagBeta : t.tagVersion, { version: release ? version : site.version })}</span>
        {t.tags.map((tag) => (
          <span key={tag} className="tag">{fill(tag, { size })}</span>
        ))}
      </div>
    </>
  );
}
