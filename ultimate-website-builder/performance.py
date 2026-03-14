#!/usr/bin/env python3
"""
Ultimate Website Builder - Performance Module
Optimize website performance
"""

import json
from typing import Dict, List, Optional

class PerformanceOptimizer:
    """Optimize website performance"""
    
    @staticmethod
    def optimize_images(content: str) -> str:
        """Add image optimization attributes"""
        # Add loading="lazy" to all images
        content = content.replace('<img', '<img loading="lazy"')
        
        # Add decoding="async"
        content = content.replace('<img loading="lazy"', '<img loading="lazy" decoding="async"')
        
        return content
    
    @staticmethod
    def generate_preload(fonts: List[str], images: List[str]) -> str:
        """Generate preload tags"""
        preloads = []
        
        for font in fonts:
            preloads.append(f'<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>')
        
        for image in images:
            preloads.append(f'<link rel="preload" href="{image}" as="image">')
        
        return "\n".join(preloads)
    
    @staticmethod
    def generate_critical_css(css: str) -> str:
        """Extract critical CSS for above-fold content"""
        return f"""<style>
/* Critical CSS - Above the fold */
{css[:2000]} /* First 2000 chars of critical CSS */
</style>
<link rel="preload" href="/style.css" as="style" onload="this.onload=null;this.rel='stylesheet'">"""
    
    @staticmethod
    def minify_html(content: str) -> str:
        """Basic HTML minification"""
        # Remove comments
        import re
        content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
        
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content)
        
        # Remove whitespace between tags
        content = re.sub(r'>\s+<', '><', content)
        
        return content.strip()
    
    @staticmethod
    def minify_css(css: str) -> str:
        """Basic CSS minification"""
        import re
        
        # Remove comments
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.DOTALL)
        
        # Remove whitespace
        css = re.sub(r'\s+', ' ', css)
        
        # Remove unnecessary spaces
        css = re.sub(r'\s*{\s*', '{', css)
        css = re.sub(r'\s*}\s*', '}', css)
        css = re.sub(r'\s*:\s*', ':', css)
        css = re.sub(r'\s*;\s*', ';', css)
        css = re.sub(r'\s*,\s*', ',', css)
        
        return css.strip()
    
    @staticmethod
    def generate_service_worker() -> str:
        """Generate service worker for offline support"""
        return """// Service Worker for offline support
const CACHE_NAME = 'v1';
const urlsToCache = [
  '/',
  '/style.css',
  '/script.js',
  '/offline.html'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(urlsToCache))
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => response || fetch(event.request))
      .catch(() => caches.match('/offline.html'))
  );
});"""
    
    @staticmethod
    def generate_manifest(name: str, theme_color: str = "#007AFF") -> str:
        """Generate PWA manifest"""
        return json.dumps({
            "name": name,
            "short_name": name,
            "start_url": "/",
            "display": "standalone",
            "background_color": "#FFFFFF",
            "theme_color": theme_color,
            "icons": [
                {
                    "src": "/icon-192.png",
                    "sizes": "192x192",
                    "type": "image/png"
                },
                {
                    "src": "/icon-512.png",
                    "sizes": "512x512",
                    "type": "image/png"
                }
            ]
        }, indent=2)
    
    @staticmethod
    def generate_headers() -> str:
        """Generate security headers"""
        return """# Security Headers
<IfModule mod_headers.c>
  Header set X-Content-Type-Options "nosniff"
  Header set X-Frame-Options "SAMEORIGIN"
  Header set X-XSS-Protection "1; mode=block"
  Header set Referrer-Policy "strict-origin-when-cross-origin"
  Header set Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'"
</IfModule>

# Cache Headers
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/jpg "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
</IfModule>"""
    
    @staticmethod
    def lighthouse_report(url: str) -> Dict:
        """Generate Lighthouse report suggestions"""
        return {
            "performance": [
                "Use lazy loading for images below the fold",
                "Preload critical assets (fonts, hero images)",
                "Implement code splitting",
                "Use modern image formats (WebP, AVIF)",
                "Minify and compress assets"
            ],
            "accessibility": [
                "Add alt text to all images",
                "Use proper heading hierarchy",
                "Ensure sufficient color contrast",
                "Add skip links",
                "Include ARIA labels for interactive elements"
            ],
            "bestPractices": [
                "Use HTTPS everywhere",
                "Avoid console errors",
                "Use modern image aspect ratios",
                "Set proper meta viewport"
            ],
            "seo": [
                "Add meta description",
                "Use semantic HTML",
                "Add structured data",
                "Create sitemap.xml",
                "Add robots.txt"
            ]
        }