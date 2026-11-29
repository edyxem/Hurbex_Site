// The list of the site's pages: which address shows which page.
import { Route, Routes } from 'react-router-dom';
import Layout from './components/Layout';
import Article from './pages/Article';
import Download from './pages/Download';
import Home from './pages/Home';
import Legal from './pages/Legal';
import News from './pages/News';
import NotFound from './pages/NotFound';
import Stats from './pages/Stats';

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
        <Route path="confidentialite" element={<Legal name="confidentialite" />} />
        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  );
}
