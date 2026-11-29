// Small building blocks shared by every page.
import { Fragment, useEffect, type ReactNode } from 'react';
import { useT } from '../i18n/i18n';

const BASE = import.meta.env.BASE_URL; // "/Hurbex_Site/"

/** Address of a file of public/, e.g. asset("brand/hurbex-logo.png"). */
export const asset = (path: string) => BASE + path;

/** Text with line breaks (\n) and **bold** parts, as written in fr.json / en.json. */
export function Rich({ text }: { text: string }) {
  return (
    <>
      {text.split('\n').map((line, i) => (
        <Fragment key={i}>
          {i > 0 && <br />}
          {line.split(/\*\*(.+?)\*\*/g).map((part, j) => (j % 2 ? <b key={j}>{part}</b> : part))}
        </Fragment>
      ))}
    </>
  );
}

/** Sets the browser tab title. */
export function usePageTitle(title: string) {
  useEffect(() => {
    document.title = title;
  }, [title]);
}

/** 3D tilt: 9 invisible zones over the card; the zone under the mouse decides the rotation (pure CSS). */
export function Tilt({ className = '', faceClass = '', children }: { className?: string; faceClass?: string; children: ReactNode }) {
  return (
    <div className={`tilt ${className}`}>
      <Zones />
      <div className={`face ${faceClass}`}>{children}</div>
    </div>
  );
}

export function Zones() {
  return (
    <>
      {[1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => (
        <span key={i} className={`z z${i}`} />
      ))}
    </>
  );
}

export type ShotName = 'home' | 'game' | 'stats' | 'session' | 'profile' | 'palette' | 'settings' | 'settings-appearance' | 'platforms' | 'recap';

/** A real screenshot of the app, in the visitor's language, light (WebP) and loaded only when needed. */
export function Shot({ name, alt, eager = false, className = 'shot' }: { name: ShotName; alt: string; eager?: boolean; className?: string }) {
  const { lang } = useT();
  const src = (w: number) => asset(`captures/${lang}/${name}-${w}.webp`);
  return (
    <img
      className={className}
      src={src(1600)}
      srcSet={`${src(960)} 960w, ${src(1600)} 1600w`}
      sizes="(max-width: 1000px) 100vw, 1200px"
      width={1600}
      height={877}
      alt={alt}
      loading={eager ? 'eager' : 'lazy'}
      decoding="async"
      fetchPriority={eager ? 'high' : 'auto'}
    />
  );
}

/** A screenshot that tilts in 3D under the mouse. */
export function TiltShot({ name, alt, hero = false, eager = false }: { name: ShotName; alt: string; hero?: boolean; eager?: boolean }) {
  return (
    <Tilt className={hero ? 'hero3d' : ''} faceClass="r18">
      <Shot name={name} alt={alt} eager={eager} />
    </Tilt>
  );
}

export function Icon({ children }: { children: ReactNode }) {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#F2F2F2" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" className="icon">
      {children}
    </svg>
  );
}

export function PlayIcon({ size = 12 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 12 12" aria-hidden="true">
      <path d="M2 1l9 5-9 5z" fill="#0B0B0B" />
    </svg>
  );
}

export function GitHubIcon() {
  return (
    <svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">
      <path
        d="M12 .5a11.5 11.5 0 0 0-3.6 22.4c.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.5-3.9-1.5-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.3-1.3-5.3-5.7 0-1.3.4-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.7.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.2v3.2c0 .3.2.7.8.6A11.5 11.5 0 0 0 12 .5z"
        fill="#F2F2F2"
      />
    </svg>
  );
}
