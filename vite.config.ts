import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The site is served by GitHub Pages on its own domain, https://hurbex.games/,
// so every link and image starts at the root: /
export default defineConfig({
  base: '/',
  plugins: [react()],
});
