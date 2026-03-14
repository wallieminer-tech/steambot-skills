---
name: seo-optimizer
description: Analyze and optimize websites for search engines. Meta tags, structured data, performance, accessibility. Get higher rankings.
metadata:
  clawdbot:
    emoji: 🔍
    os: [linux, darwin, win32]
    category: webdev
    price: 15
    tags: [seo, optimization, search, meta, structured-data]
  openclaw:
    requires: [python3, beautifulsoup4]
    version: 1.0.0
---

# SEO Optimizer

Analyze and optimize your website for search engines. Get higher rankings.

## Features

- 🔍 **SEO Audit** - Full website analysis
- 📊 **Score Report** - 0-100 SEO score
- 🏷️ **Meta Tags** - Title, description, keywords
- 📝 **Structured Data** - Schema.org markup
- ⚡ **Performance** - Core Web Vitals check
- ♿ **Accessibility** - WCAG compliance

## Analysis Categories

| Category | Weight | Checks |
|----------|--------|--------|
| **Meta Tags** | 25% | Title, description, robots |
| **Content** | 20% | Headings, keywords, readability |
| **Technical** | 20% | HTTPS, mobile, sitemap |
| **Performance** | 15% | Speed, Core Web Vitals |
| **Links** | 10% | Internal, external, broken |
| **Accessibility** | 10% | Alt text, ARIA, contrast |

## Installation

```bash
# Copy to skills folder
cp -r seo-optimizer ~/.openclaw/workspace/skills/

# Run
openclaw run seo-optimizer --url https://example.com
```

## Usage

### Basic Audit

```bash
# Analyze a URL
openclaw run seo-optimizer --url https://example.com

# Output:
# 🔍 SEO Audit Report
# 
# URL: https://example.com
# Score: 78/100
# 
# ✅ Meta Tags (22/25)
#   - Title: Present (60 chars)
#   - Description: Present (155 chars)
#   - Keywords: Missing
# 
# ⚠️ Content (15/20)
#   - H1: Present
#   - H2: 5 found
#   - Keyword density: Low (0.5%)
# 
# ✅ Technical (18/20)
#   - HTTPS: Yes
#   - Mobile-friendly: Yes
#   - Sitemap: Found
# 
# ⚠️ Performance (10/15)
#   - Load time: 2.3s
#   - Core Web Vitals: Needs improvement
# 
# ✅ Links (8/10)
#   - Internal: 25
#   - External: 12
#   - Broken: 0
# 
# ❌ Accessibility (5/10)
#   - Images without alt: 8
#   - Low contrast: 3
# 
# 💡 Recommendations:
# 1. Add meta keywords tag
# 2. Increase keyword density to 1-2%
# 3. Optimize Core Web Vitals
# 4. Add alt text to 8 images
# 5. Fix 3 contrast issues
```

### Generate Meta Tags

```bash
# Generate optimized meta tags
openclaw run seo-optimizer --generate-meta \
    --title "My Awesome Website" \
    --description "The best website ever" \
    --keywords "awesome, website, best"
```

### Add Structured Data

```bash
# Generate Schema.org markup
openclaw run seo-optimizer --schema Article \
    --title "My Article" \
    --author "John Doe" \
    --date "2024-01-15"
```

## Configuration

Edit `config.json`:

```json
{
  "site_url": "https://example.com",
  "pages": [
    "/",
    "/about",
    "/blog",
    "/contact"
  ],
  "keywords": ["example", "website", "demo"],
  "social": {
    "twitter": "@example",
    "facebook": "example"
  },
  "checks": {
    "meta_tags": true,
    "content": true,
    "technical": true,
    "performance": true,
    "links": true,
    "accessibility": true
  },
  "output": {
    "report": "seo-report.html",
    "sitemap": "sitemap.xml",
    "robots": "robots.txt"
  }
}
```

## Checks Performed

### Meta Tags (25 points)

| Check | Points | Description |
|-------|--------|-------------|
| Title tag | 10 | Present, length 50-60 chars |
| Meta description | 10 | Present, length 150-160 chars |
| Meta keywords | 5 | Optional but recommended |

### Content (20 points)

| Check | Points | Description |
|-------|--------|-------------|
| H1 heading | 8 | Single H1, descriptive |
| H2-H6 hierarchy | 6 | Proper heading structure |
| Keyword density | 6 | 1-2% keyword usage |

### Technical (20 points)

| Check | Points | Description |
|-------|--------|-------------|
| HTTPS | 5 | SSL certificate |
| Mobile-friendly | 5 | Responsive design |
| Sitemap.xml | 5 | XML sitemap present |
| Robots.txt | 3 | Proper robots.txt |
| Canonical URLs | 2 | Correct canonical tags |

### Performance (15 points)

| Check | Points | Description |
|-------|--------|-------------|
| Page speed | 5 | Load time < 3s |
| Core Web Vitals | 5 | LCP, FID, CLS |
| Image optimization | 3 | Compressed images |
| Minified CSS/JS | 2 | Minified assets |

### Links (10 points)

| Check | Points | Description |
|-------|--------|-------------|
| Internal links | 4 | Navigation structure |
| External links | 3 | Quality outbound links |
| No broken links | 3 | All links working |

### Accessibility (10 points)

| Check | Points | Description |
|-------|--------|-------------|
| Alt text | 4 | Images have alt |
| ARIA labels | 3 | Proper ARIA usage |
| Color contrast | 3 | WCAG contrast ratio |

## Generated Reports

### HTML Report

```html
<!DOCTYPE html>
<html>
<head>
    <title>SEO Audit Report - example.com</title>
    <style>
        .score { font-size: 48px; font-weight: bold; }
        .pass { color: green; }
        .fail { color: red; }
        .warning { color: orange; }
    </style>
</head>
<body>
    <h1>SEO Audit Report</h1>
    <div class="score">78/100</div>
    
    <h2>Meta Tags (22/25)</h2>
    <ul>
        <li class="pass">Title: Present (60 chars)</li>
        <li class="pass">Description: Present (155 chars)</li>
        <li class="fail">Keywords: Missing</li>
    </ul>
    
    <!-- More sections -->
</body>
</html>
```

## Structured Data

### Article Schema

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "My Article Title",
  "author": {
    "@type": "Person",
    "name": "John Doe"
  },
  "datePublished": "2024-01-15",
  "image": "https://example.com/image.jpg"
}
```

### Product Schema

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "My Product",
  "description": "Product description",
  "offers": {
    "@type": "Offer",
    "price": "29.99",
    "priceCurrency": "USD"
  }
}
```

## Python API

```python
from seo_optimizer import SEOOptimizer

# Create optimizer
optimizer = SEOOptimizer(url="https://example.com")

# Run audit
report = optimizer.audit()
print(f"SEO Score: {report.score}/100")

# Get recommendations
for rec in report.recommendations:
    print(f"- {rec}")

# Generate meta tags
meta = optimizer.generate_meta(
    title="My Page",
    description="Page description",
    keywords=["example", "demo"]
)
```

## Output

```
seo-report/
├── index.html           # Full report
├── score.json           # JSON scores
├── recommendations.md   # Action items
├── sitemap.xml          # Generated sitemap
├── robots.txt           # Generated robots.txt
└── structured-data/
    ├── article.json
    ├── product.json
    └── organization.json
```

## Pricing

- **Free:** 1 page audit
- **Pro ($15):** Unlimited pages, reports, structured data
- **Enterprise ($50):** Multi-site, API access, white-label

---

**Higher rankings, more traffic.** 🔍