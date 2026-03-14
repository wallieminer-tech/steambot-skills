# Website Building Skill

## Purpose
Build fast, accessible, and SEO-friendly websites with modern best practices.

## Core Principles

### 🚀 Performance
- Images are the #1 cause of slow sites — use WebP/AVIF, lazy-load below-the-fold
- Set explicit width/height to prevent layout shift
- Inline critical CSS in `<head>`, defer the rest
- Third-party scripts (analytics, chat) — load with `async` or `defer`
- Use `font-display: swap` and preload critical fonts
- Measure with Lighthouse in incognito mode

### 📱 Mobile First
- Start CSS with mobile styles, add complexity with `min-width` media queries
- Touch targets need 44x44px minimum
- Test on real devices, not just DevTools
- Test every page at 320px width minimum
- Always include: `<meta name="viewport" content="width=device-width, initial-scale=1">`

### ♿ Accessibility
- Every `<img>` needs `alt` text
- Color contrast ratio 4.5:1 minimum
- Form inputs must have associated `<label>` elements
- Keyboard navigation must work — test with Tab key
- Use H1-H6 in logical order, never skip levels

## Best Practices

### HTML Structure
- One `<h1>` per page only
- Use semantic elements: `<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`
- `<button>` for actions, `<a>` for navigation
- External links: `rel="noopener"` with `target="_blank"`
- Validate HTML — broken markup causes unpredictable rendering

### CSS Patterns
- Avoid `!important` — fix specificity instead
- Use relative units (`rem`, `em`, `%`) over fixed `px`
- CSS custom properties reduce repetition
- Flexbox for 1D, Grid for 2D layouts
- Test without CSS — content should still be readable

### Common Mistakes
- Missing favicon causes 404 spam
- Set `<html lang="en">` for screen readers
- Use `https://` or protocol-relative `//`
- Core content should work without JS
- Add `@media print` styles for printable pages

## Tech Stack

### Static Sites
- **HTML/CSS/JS** — Pure, no build step
- **Hugo** — Fast static site generator
- **Eleventy** — Simple, flexible
- **Jekyll** — GitHub Pages compatible

### Modern Frameworks
- **Next.js** — React with SSR/SSG
- **Nuxt.js** — Vue with SSR/SSG
- **Astro** — Multi-framework, islands architecture
- **SvelteKit** — Svelte with SSR

### Styling
- **Tailwind CSS** — Utility-first
- **CSS Modules** — Scoped styles
- **Styled Components** — CSS-in-JS
- **SCSS** — CSS with superpowers

## Quick Start

### 1. Create Project
```bash
# Pure HTML
mkdir my-site && cd my-site
echo '<!DOCTYPE html><html><head><title>My Site</title></head><body><h1>Hello</h1></body></html>' > index.html

# With framework
npx create-next-app@latest my-site
npx create-astro@latest my-site
```

### 2. Add Styling
```html
<!-- Inline critical CSS -->
<style>
  body { font-family: system-ui, sans-serif; }
  .container { max-width: 1200px; margin: 0 auto; }
</style>
```

### 3. Optimize Images
```html
<picture>
  <source srcset="image.avif" type="image/avif">
  <source srcset="image.webp" type="image/webp">
  <img src="image.jpg" alt="Description" loading="lazy" width="800" height="600">
</picture>
```

### 4. Add SEO
```html
<meta name="description" content="Page description">
<meta property="og:title" content="Title">
<meta property="og:description" content="Description">
<meta property="og:image" content="/image.jpg">
<meta name="twitter:card" content="summary_large_image">
```

## Hosting Options

| Platform | Best For |
|----------|----------|
| **Netlify** | Static sites, functions |
| **Vercel** | Next.js, React |
| **Cloudflare Pages** | Fast global CDN |
| **GitHub Pages** | Free, simple |
| **Railway** | Full-stack apps |

## Tools

### Performance Testing
- Lighthouse (Chrome DevTools)
- WebPageTest.org
- GTmetrix.com
- PageSpeed Insights

### Accessibility Testing
- axe DevTools
- WAVE evaluation tool
- screen reader testing

### SEO Tools
- Google Search Console
- Bing Webmaster Tools
- sitemap.xml generator
- robots.txt generator