// The list of the site's pages: which address shows which page.
import { lazy } from 'react';
import { Route, Routes } from 'react-router-dom';
import Layout from './components/Layout';
import Download from './pages/Download';
import Home from './pages/Home';
import NotFound from './pages/NotFound';
import Stats from './pages/Stats';

// The news and legal pages carry the Markdown reader and every article: they are only
// downloaded when someone opens them, so the home page stays light.
const News = lazy(() => import('./pages/News'));
const Article = lazy(() => import('./pages/Article'));
const Legal = lazy(() => import('./pages/Legal'));
const Changelog = lazy(() => import('./pages/Changelog'));

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route index element={<Home />} />
        <Route path="telecharger" element={<Download />} />
        <Route path="stats" element={<Stats />} />
        <Route path="news" element={<News />} />
        <Route path="news/:slug" element={<Article />} />
        <Route path="mentions-legales" element={<Legal name="mentions-legales" />} />
        <Route path="conditions-utilisation" element={<Legal name="conditions-utilisation" />} />
        <Route path="confidentialite" element={<Legal name="confidentialite" />} />
        <Route path="changelog" element={<Changelog />} />
        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  );
}
