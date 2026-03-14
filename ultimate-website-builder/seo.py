#!/usr/bin/env python3
"""
Ultimate Website Builder - SEO Module
Complete SEO optimization
"""

import json
from datetime import datetime
from typing import Dict, List, Optional

class SEOOptimizer:
    """Optimize website for search engines"""
    
    def __init__(self, config: Dict):
        self.config = config
    
    def generate_meta_tags(self) -> str:
        """Generate complete meta tags"""
        return f"""<!-- Primary Meta Tags -->
<title>{self.config.get('title', 'Website')}</title>
<meta name="title" content="{self.config.get('title', '')}">
<meta name="description" content="{self.config.get('description', '')}">
<meta name="keywords" content="{', '.join(self.config.get('keywords', []))}">
<meta name="author" content="{self.config.get('author', '')}">
<meta name="robots" content="index, follow">

<!-- Open Graph / Facebook -->
<meta property="og:type" content="website">
<meta property="og:url" content="{self.config.get('url', '')}">
<meta property="og:title" content="{self.config.get('title', '')}">
<meta property="og:description" content="{self.config.get('description', '')}">
<meta property="og:image" content="{self.config.get('og_image', '')}">

<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:url" content="{self.config.get('url', '')}">
<meta name="twitter:title" content="{self.config.get('title', '')}">
<meta name="twitter:description" content="{self.config.get('description', '')}">
<meta name="twitter:image" content="{self.config.get('og_image', '')}">

<!-- Favicon -->
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">

<!-- Canonical -->
<link rel="canonical" href="{self.config.get('url', '')}">"""
    
    def generate_structured_data(self, schema_type: str = "WebSite") -> str:
        """Generate JSON-LD structured data"""
        schemas = {
            "WebSite": {
                "@context": "https://schema.org",
                "@type": "WebSite",
                "name": self.config.get('name', ''),
                "url": self.config.get('url', ''),
                "description": self.config.get('description', ''),
                "potentialAction": {
                    "@type": "SearchAction",
                    "target": f"{self.config.get('url', '')}/search?q={{search_term_string}}",
                    "query-input": "required name=search_term_string"
                }
            },
            "Organization": {
                "@context": "https://schema.org",
                "@type": "Organization",
                "name": self.config.get('name', ''),
                "url": self.config.get('url', ''),
                "logo": self.config.get('logo', ''),
                "sameAs": [
                    self.config.get('social', {}).get('twitter', ''),
                    self.config.get('social', {}).get('linkedin', ''),
                    self.config.get('social', {}).get('github', '')
                ]
            },
            "Product": {
                "@context": "https://schema.org",
                "@type": "Product",
                "name": self.config.get('name', ''),
                "description": self.config.get('description', ''),
                "image": self.config.get('images', []),
                "offers": {
                    "@type": "Offer",
                    "price": self.config.get('price', '0'),
                    "priceCurrency": self.config.get('currency', 'USD'),
                    "availability": "https://schema.org/InStock"
                }
            },
            "Article": {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": self.config.get('title', ''),
                "description": self.config.get('description', ''),
                "author": {
                    "@type": "Person",
                    "name": self.config.get('author', '')
                },
                "datePublished": self.config.get('date', datetime.now().isoformat()),
                "image": self.config.get('og_image', '')
            }
        }
        
        schema = schemas.get(schema_type, schemas["WebSite"])
        return f"""<script type="application/ld+json">
{json.dumps(schema, indent=2)}
</script>"""
    
    def generate_sitemap(self, pages: List[Dict]) -> str:
        """Generate sitemap.xml"""
        urls = []
        for page in pages:
            urls.append(f"""  <url>
    <loc>{page['url']}</loc>
    <lastmod>{page.get('lastmod', datetime.now().strftime('%Y-%m-%d'))}</lastmod>
    <changefreq>{page.get('changefreq', 'weekly')}</changefreq>
    <priority>{page.get('priority', '0.8')}</priority>
  </url>""")
        
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{chr(10).join(urls)}
</urlset>"""
    
    def generate_robots_txt(self) -> str:
        """Generate robots.txt"""
        return f"""User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin/
Disallow: /private/

Sitemap: {self.config.get('url', '')}/sitemap.xml

# Crawl-delay: 10
# Request-rate: 1/10s"""
    
    def analyze_seo(self, content: str) -> Dict:
        """Analyze content for SEO"""
        issues = []
        score = 100
        
        # Check title
        if "<title>" not in content:
            issues.append("Missing <title> tag")
            score -= 20
        
        # Check meta description
        if "name=\"description\"" not in content:
            issues.append("Missing meta description")
            score -= 15
        
        # Check H1
        if "<h1" not in content:
            issues.append("Missing H1 tag")
            score -= 10
        
        # Check images alt
        if "<img" in content and "alt=" not in content:
            issues.append("Images missing alt attributes")
            score -= 10
        
        # Check canonical
        if "rel=\"canonical\"" not in content:
            issues.append("Missing canonical URL")
            score -= 5
        
        # Check Open Graph
        if "og:" not in content:
            issues.append("Missing Open Graph tags")
            score -= 10
        
        # Check structured data
        if "application/ld+json" not in content:
            issues.append("Missing structured data")
            score -= 10
        
        return {
            "score": max(0, score),
            "issues": issues,
            "passed": len(issues) == 0
        }