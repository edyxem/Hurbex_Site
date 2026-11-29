// Finds the newest Hurbex release on GitHub, for the download button.
// The visitor's browser asks GitHub's public API; the answer is kept for 10 minutes in
// sessionStorage (forgotten when the tab closes) so GitHub is not asked again on every page.
import { useEffect, useState } from 'react';
import site from '../../content/site.json';

export type Release = {
  version: string; // "1.0.0"
  url: string; // link to Hurbex-<version>-setup.exe
  size: number; // in bytes
  prerelease: boolean; // GitHub's "pre-release" box
};

export type ReleaseState =
  | { status: 'loading' }
  | { status: 'none' } // no release yet: "Available on 5 December"
  | { status: 'found'; release: Release }
  | { status: 'error' }; // GitHub unreachable: link to the releases page

type GitHubRelease = {
  tag_name: string;
  draft: boolean;
  prerelease: boolean;
  published_at: string | null;
  assets: { name: string; size: number; browser_download_url: string }[];
};

const CACHE_KEY = 'hurbex.release';
const CACHE_MS = 10 * 60 * 1000;

/** Newest published (non-draft) release that has a Hurbex-<version>-setup.exe file, or null. */
export function pickRelease(list: GitHubRelease[]): Release | null {
  const sorted = list
    .filter((r) => !r.draft)
    .sort((a, b) => (b.published_at ?? '').localeCompare(a.published_at ?? ''));
  for (const r of sorted) {
    const setup = r.assets.find((a) => /^Hurbex-.+-setup\.exe$/i.test(a.name));
    if (setup) {
      return { version: r.tag_name.replace(/^v/i, ''), url: setup.browser_download_url, size: setup.size, prerelease: r.prerelease };
    }
  }
  return null;
}

function readCache(): ReleaseState | null {
  try {
    const raw = sessionStorage.getItem(CACHE_KEY);
    if (!raw) return null;
    const { at, release } = JSON.parse(raw) as { at: number; release: Release | null };
    if (Date.now() - at > CACHE_MS) return null;
    return release ? { status: 'found', release } : { status: 'none' };
  } catch {
    return null;
  }
}

export function useLatestRelease(): ReleaseState {
  const [state, setState] = useState<ReleaseState>(() => readCache() ?? { status: 'loading' });

  useEffect(() => {
    if (state.status !== 'loading') return;
    const ctrl = new AbortController();
    fetch(site.links.releasesApi, { headers: { Accept: 'application/vnd.github+json' }, signal: ctrl.signal })
      .then((res) => {
        if (!res.ok) throw new Error(`GitHub answered ${res.status}`);
        return res.json() as Promise<GitHubRelease[]>;
      })
      .then((list) => {
        const release = pickRelease(list);
        sessionStorage.setItem(CACHE_KEY, JSON.stringify({ at: Date.now(), release }));
        setState(release ? { status: 'found', release } : { status: 'none' });
      })
      .catch((e: unknown) => {
        if (!ctrl.signal.aborted) {
          console.warn('Hurbex release lookup failed:', e);
          setState({ status: 'error' });
        }
      });
    return () => ctrl.abort();
  }, [state.status]);

  return state;
}
