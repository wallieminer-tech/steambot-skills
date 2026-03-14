---
name: landing-page-builder
description: Generate professional landing pages in minutes. Templates for SaaS, portfolio, e-commerce, and more. SEO-optimized, mobile-responsive, conversion-focused.
metadata:
  clawdbot:
    emoji: 🚀
    os: [linux, darwin, win32]
    category: webdev
    price: 25
    tags: [landing-page, website, templates, html, css, responsive]
  openclaw:
    requires: [python3, jinja2]
    version: 1.0.0
---

# Landing Page Builder

Generate professional landing pages in minutes. No coding required.

## Features

- 🚀 **One-Command Generation** - Create pages instantly
- 📱 **Mobile-Responsive** - Works on all devices
- 🎨 **Modern Templates** - SaaS, Portfolio, E-commerce, Agency
- 🔍 **SEO-Optimized** - Meta tags, structured data
- ⚡ **Fast Loading** - Minified CSS/JS
- 🎯 **Conversion-Focused** - CTA placement, trust signals

## Templates Included

| Template | Use Case | Features |
|----------|----------|----------|
| **SaaS** | Software products | Pricing table, features, testimonials |
| **Portfolio** | Personal/agency | Gallery, about, contact |
| **E-commerce** | Product pages | Product grid, cart, checkout |
| **Agency** | Marketing agencies | Services, case studies, team |
| **App** | Mobile apps | Screenshots, features, download |
| **Startup** | New products | Waitlist, features, pricing |

## Installation

```bash
# Copy to skills folder
cp -r landing-page-builder ~/.openclaw/workspace/skills/

# Run
openclaw run landing-page-builder --template saas --name "MyApp"
```

## Usage

### Basic Usage

```bash
# Generate SaaS landing page
openclaw run landing-page-builder --template saas --name "CloudSync"

# Output:
# ✅ Landing page created!
# 
# Files:
# - output/CloudSync/index.html
# - output/CloudSync/style.css
# - output/CloudSync/script.js
# 
# Open: output/CloudSync/index.html
```

### With Custom Content

```bash
# Generate with custom content
openclaw run landing-page-builder \
    --template portfolio \
    --name "JohnDoe" \
    --title "John Doe - Web Developer" \
    --description "Full-stack developer with 5 years experience"
```

### Batch Generation

```bash
# Generate multiple pages
openclaw run landing-page-builder --batch templates.json

# templates.json:
{
  "pages": [
    {"template": "saas", "name": "CloudApp"},
    {"template": "portfolio", "name": "MyPortfolio"},
    {"template": "ecommerce", "name": "MyShop"}
  ]
}
```

## Templates

### SaaS Template

```html
<!-- Generated SaaS Landing Page -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{name}} - Cloud Storage Made Simple</title>
    <meta name="description" content="{{description}}">
    <!-- SEO meta tags -->
    <!-- Open Graph tags -->
    <!-- Twitter Card tags -->
</head>
<body>
    <header>
        <nav><!-- Navigation --></nav>
        <div class="hero">
            <h1>Store, Sync, Share</h1>
            <p>Cloud storage for modern teams</p>
            <a href="#pricing" class="cta">Get Started Free</a>
        </div>
    </header>
    
    <section id="features"><!-- Features grid --></section>
    <section id="pricing"><!-- Pricing table --></section>
    <section id="testimonials"><!-- Customer quotes --></section>
    <section id="faq"><!-- FAQ accordion --></section>
    
    <footer><!-- Footer links --></footer>
</body>
</html>
```

### Portfolio Template

```html
<!-- Generated Portfolio Landing Page -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{name}} - Portfolio</title>
</head>
<body>
    <header>
        <h1>{{name}}</h1>
        <p>{{title}}</p>
    </header>
    
    <section id="about"><!-- About section --></section>
    <section id="projects"><!-- Project gallery --></section>
    <section id="skills"><!-- Skills tags --></section>
    <section id="contact"><!-- Contact form --></section>
    
    <footer><!-- Social links --></footer>
</body>
</html>
```

## Configuration

Edit `config.json`:

```json
{
  "template": "saas",
  "name": "MyApp",
  "title": "MyApp - The Best Solution",
  "description": "Cloud storage for modern teams",
  "colors": {
    "primary": "#007AFF",
    "secondary": "#5856D6",
    "background": "#FFFFFF",
    "text": "#1D1D1F"
  },
  "features": [
    "Unlimited Storage",
    "End-to-End Encryption",
    "Real-time Sync",
    "Team Collaboration"
  ],
  "pricing": [
    {"name": "Free", "price": 0, "features": ["5GB", "Basic Support"]},
    {"name": "Pro", "price": 9.99, "features": ["100GB", "Priority Support"]},
    {"name": "Enterprise", "price": 49.99, "features": ["Unlimited", "24/7 Support"]}
  ],
  "testimonials": [
    {"name": "Jane Doe", "role": "CEO", "quote": "Amazing product!"}
  ],
  "social": {
    "twitter": "https://twitter.com/myapp",
    "github": "https://github.com/myapp",
    "linkedin": "https://linkedin.com/company/myapp"
  },
  "output_dir": "output"
}
```

## Python API

```python
from landing_page_builder import LandingPageBuilder

# Create builder
builder = LandingPageBuilder()

# Generate single page
page = builder.generate(
    template="saas",
    name="CloudApp",
    title="CloudApp - Cloud Storage",
    features=["Sync", "Share", "Secure"]
)

# Save to file
builder.save(page, "output/CloudApp/index.html")

# Batch generation
pages = builder.batch_generate("templates.json")
```

## Output Structure

```
output/
└── MyApp/
    ├── index.html      # Main page
    ├── style.css        # Styles
    ├── script.js        # JavaScript
    ├── images/          # Placeholder images
    │   ├── logo.png
    │   ├── hero.jpg
    │   └── favicon.ico
    └── assets/
        ├── fonts/
        └── icons/
```

## Customization

### Colors

```bash
openclaw run landing-page-builder \
    --template saas \
    --primary "#FF5733" \
    --secondary "#5856D6"
```

### Custom CSS

```bash
# Add custom CSS
openclaw run landing-page-builder \
    --template saas \
    --custom-css custom.css
```

### Sections

```bash
# Include/exclude sections
openclaw run landing-page-builder \
    --template saas \
    --sections hero,features,pricing,footer
```

## SEO Features

- ✅ Meta title & description
- ✅ Open Graph tags
- ✅ Twitter Card tags
- ✅ Structured data (JSON-LD)
- ✅ Canonical URLs
- ✅ Sitemap generation
- ✅ Robots.txt

## Performance

- ✅ Minified HTML/CSS/JS
- ✅ Lazy loading images
- ✅ Critical CSS inline
- ✅ Font preloading
- ✅ Image optimization

## Pricing

- **Free:** 1 template, basic features
- **Pro ($25):** All templates, custom CSS, SEO tools
- **Enterprise ($100):** White-label, priority support

---

**Ship faster. Convert more.** 🚀