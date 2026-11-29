// Smooth 3D tilt that follows the mouse.
//
// How it works: while the mouse is over a card, each screen frame (about 60 per second) the card
// turns a little towards the angle that matches the mouse position (it closes 16% of the gap each
// frame). That gives a soft movement that keeps up with the mouse, with no jumps. When the mouse
// leaves, the card goes back to rest the same way. The light reflection sits exactly under the mouse.
// The values go straight to the card's style: React does not redraw anything, so it stays light.
import { useEffect, useRef, type PointerEvent } from 'react';

const MAX_DEG = 7; // strongest tilt, at the edges of the card
const LIFT_PX = 12; // the card comes 12 px towards you while hovered
const EASE = 0.16; // share of the remaining gap closed each frame

type Pose = { rx: number; ry: number; s: number; z: number };

export function useTilt<T extends HTMLElement = HTMLDivElement>(hero = false) {
  const face = useRef<T | null>(null);
  // "hero" screenshots rest tilted back (like a screen lying on a desk) and straighten on hover.
  const rest: Pose = hero ? { rx: 16, ry: 0, s: 0.96, z: 0 } : { rx: 0, ry: 0, s: 1, z: 0 };
  const cur = useRef<Pose>({ ...rest });
  const target = useRef<Pose>({ ...rest });
  const frame = useRef(0);

  useEffect(() => () => cancelAnimationFrame(frame.current), []);

  const still = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  const step = () => {
    const c = cur.current;
    const t = target.current;
    c.rx += (t.rx - c.rx) * EASE;
    c.ry += (t.ry - c.ry) * EASE;
    c.s += (t.s - c.s) * EASE;
    c.z += (t.z - c.z) * EASE;
    const done = Math.abs(t.rx - c.rx) < 0.01 && Math.abs(t.ry - c.ry) < 0.01 && Math.abs(t.s - c.s) < 0.0005 && Math.abs(t.z - c.z) < 0.05;
    if (done) Object.assign(c, t);
    if (face.current) {
      face.current.style.transform = `rotateX(${c.rx.toFixed(3)}deg) rotateY(${c.ry.toFixed(3)}deg) translateZ(${c.z.toFixed(2)}px) scale(${c.s.toFixed(4)})`;
    }
    frame.current = done ? 0 : requestAnimationFrame(step);
  };

  const run = () => {
    if (!frame.current) frame.current = requestAnimationFrame(step);
  };

  const onPointerMove = (e: PointerEvent<HTMLElement>) => {
    if (e.pointerType === 'touch' || still() || !face.current) return;
    // Position of the mouse in the card, from 0 to 1. The box of the container does not move
    // (only the face inside turns), so the reading stays stable.
    const box = e.currentTarget.getBoundingClientRect();
    const x = Math.min(1, Math.max(0, (e.clientX - box.left) / box.width));
    const y = Math.min(1, Math.max(0, (e.clientY - box.top) / box.height));
    target.current = { rx: (0.5 - y) * 2 * MAX_DEG, ry: (x - 0.5) * 2 * MAX_DEG, s: 1, z: LIFT_PX };
    face.current.style.setProperty('--gx', `${(x * 100).toFixed(1)}%`);
    face.current.style.setProperty('--gy', `${(y * 100).toFixed(1)}%`);
    run();
  };

  const onPointerLeave = () => {
    target.current = { ...rest };
    run();
  };

  return { face, handlers: { onPointerMove, onPointerLeave } };
}
