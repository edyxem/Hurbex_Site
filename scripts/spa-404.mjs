// GitHub Pages only knows files. When someone opens /Hurbex_Site/news/some-article directly,
// there is no such file, so Pages serves 404.html. Making 404.html a copy of index.html lets
// React start anyway and show the right page.
import { copyFileSync } from 'node:fs';

copyFileSync('dist/index.html', 'dist/404.html');
console.log('dist/404.html written (copy of index.html)');
