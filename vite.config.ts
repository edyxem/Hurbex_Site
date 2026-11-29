import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The site is served by GitHub Pages at https://edyxem.github.io/Hurbex_Site/,
// so every link and image starts with /Hurbex_Site/ (the repository name, case included).
export default defineConfig({
  base: '/Hurbex_Site/',
  plugins: [react()],
});
