// Languages of the site. Every displayed text lives in fr.json and en.json;
// a component asks for them with useT():  const { d } = useT();  ...  {d.home.title}
import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import fr from './fr.json';
import enJson from './en.json';

export type Lang = 'fr' | 'en';
export type Dict = typeof fr;
// Typing en.json as Dict makes the build fail if a text is missing in English.
const en: Dict = enJson;
const DICTS: Record<Lang, Dict> = { fr, en };
const KEY = 'hurbex.lang'; // remembered in the browser only (localStorage), never sent anywhere

// A choice made with the FR / EN buttons wins. Otherwise the site follows the browser:
// the first of its languages that is French or English (a Spanish browser that also lists
// French gets French); any other browser gets English.
function firstLang(): Lang {
  const saved = localStorage.getItem(KEY);
  if (saved === 'fr' || saved === 'en') return saved;
  const langs = navigator.languages?.length ? navigator.languages : [navigator.language];
  for (const l of langs) {
    const code = l.toLowerCase().slice(0, 2);
    if (code === 'fr' || code === 'en') return code;
  }
  return 'en';
}

type Ctx = { lang: Lang; d: Dict; setLang: (l: Lang) => void };
const LangContext = createContext<Ctx | null>(null);

export function LangProvider({ children }: { children: ReactNode }) {
  const [lang, setLangState] = useState<Lang>(firstLang);
  useEffect(() => {
    document.documentElement.lang = lang;
  }, [lang]);
  const setLang = (l: Lang) => {
    localStorage.setItem(KEY, l);
    setLangState(l);
  };
  return <LangContext.Provider value={{ lang, d: DICTS[lang], setLang }}>{children}</LangContext.Provider>;
}

export function useT(): Ctx {
  const ctx = useContext(LangContext);
  if (!ctx) throw new Error('useT() must be used inside <LangProvider>');
  return ctx;
}

/** Replaces {name} in a text:  fill("Sortie le {date}", { date: "5 décembre" }). */
export function fill(text: string, values: Record<string, string | number>): string {
  return text.replace(/\{(\w+)\}/g, (all, k: string) => (k in values ? String(values[k]) : all));
}

/** "2026-12-05" -> "5 décembre 2026" (or "5 December 2026"). */
export function formatDate(iso: string, lang: Lang, opts: Intl.DateTimeFormatOptions): string {
  return new Intl.DateTimeFormat(lang === 'fr' ? 'fr-FR' : 'en-GB', { timeZone: 'UTC', ...opts }).format(new Date(iso + 'T00:00:00Z'));
}

export const shortDate = (iso: string, lang: Lang) => formatDate(iso, lang, { day: 'numeric', month: 'short', year: 'numeric' });
