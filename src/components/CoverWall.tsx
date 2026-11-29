// The wall of game covers that drifts slowly behind the hero (like a big shelf seen at an angle).
import covers from '../data/covers.json';
import { asset } from './bits';

type Props = { rows?: number; per?: number; offset?: number; both?: boolean };

export default function CoverWall({ rows = 6, per = 28, offset = 0, both = false }: Props) {
  const n = covers.length;
  return (
    <div className={`wall${both ? ' both' : ''}`} aria-hidden="true">
      <div className="wall-in">
        {Array.from({ length: rows }, (_, r) => {
          const ids = Array.from({ length: per }, (_, k) => covers[(offset + r * per + k) % n]);
          // Each row is drawn twice in a row: when it has slid by half, it looks exactly like the start.
          const imgs = [...ids, ...ids];
          return (
            <div key={r} className={`crow${r % 2 ? ' rev' : ''}`} style={{ animationDuration: `${260 + ((r * 37) % 120)}s` }}>
              {imgs.map((id, k) => (
                <img key={k} src={asset(`jaquettes/${id}.webp`)} alt="" width={280} height={131} loading="lazy" decoding="async" />
              ))}
            </div>
          );
        })}
      </div>
      <div className="veil" />
    </div>
  );
}
