---
name: static-site-generator
description: Lightning-fast static site generator. Convert Markdown to HTML, build blogs, documentation sites, and portfolios. SEO-optimized, zero JavaScript by default.
metadata:
  clawdbot:
    emoji: ⚡
    os: [linux, darwin, win32]
    category: webdev
    price: 20
    tags: [static-site, blog, documentation, markdown, seo]
  openclaw:
    requires: [python3, markdown]
    version: 1.0.0
---

# Static Site Generator

Build fast, SEO-friendly websites from Markdown. Zero JavaScript by default.

## Features

- ⚡ **Lightning Fast** - Pre-rendered HTML, zero JS
- 📝 **Markdown** - Write content in Markdown
- 🔍 **SEO-Optimized** - Meta tags, sitemap, RSS
- 📱 **Responsive** - Mobile-first templates
- 🎨 **Themes** - Multiple built-in themes
- 🚀 **Deploy Anywhere** - GitHub Pages, Netlify, Vercel

## Use Cases

| Use Case | Templates | Features |
|----------|-----------|----------|
| **Blog** | blog, minimal | Posts, tags, RSS feed |
| **Documentation** | docs, handbook | Navigation, search, versioning |
| **Portfolio** | portfolio, gallery | Projects, gallery, contact |
| **Landing Page** | landing, marketing | CTA, features, pricing |

## Installation

```bash
# Copy to skills folder
cp -r static-site-generator ~/.openclaw/workspace/skills/

# Run
openclaw run static-site-generator --build
```

## Usage

### Basic Usage

```bash
# Build site
openclaw run static-site-generator --build

# Output:
# ⚡ Building static site...
# 
# Processing: content/
# - index.md → index.html
# - about.md → about.html
# - blog/first-post.md → blog/first-post.html
# 
# Generated: output/
# - index.html (2.3KB)
# - about.html (1.8KB)
# - blog/first-post.html (3.1KB)
# - sitemap.xml
# - rss.xml
# - style.css
# 
# ✅ Site built successfully!
# 📁 Output: output/
```

### Create New Post

```bash
# Create new blog post
openclaw run static-site-generator --new "My First Post"

# Creates: content/blog/my-first-post.md
```

### Serve Locally

```bash
# Preview site locally
openclaw run static-site-generator --serve

# Server running at http://localhost:8080
```

### Deploy

```bash
# Deploy to GitHub Pages
openclaw run static-site-generator --deploy github

# Deploy to Netlify
openclaw run static-site-generator --deploy netlify
```

## Project Structure

```
my-site/
├── content/
│   ├── index.md          # Homepage
│   ├── about.md          # About page
│   ├── blog/
│   │   ├── first-post.md
│   │   └── second-post.md
│   └── docs/
│       └── getting-started.md
├── templates/
│   ├── base.html         # Base template
│   ├── blog.html         # Blog post template
│   └── page.html         # Page template
├── static/
│   ├── style.css
│   └── images/
├── config.json           # Site configuration
└── output/               # Generated site
```

## Markdown with Front Matter

```markdown
---
title: My First Blog Post
date: 2024-01-15
tags: [tutorial, getting-started]
author: John Doe
description: Learn how to create your first blog post
---

# My First Blog Post

This is my first blog post using Markdown!

## Introduction

Welcome to my blog. Today we'll learn about...

## Features

- Feature 1
- Feature 2
- Feature 3

## Conclusion

Thanks for reading!

---

*Published on {{ date }} by {{ author }}*
```

## Configuration

Edit `config.json`:

```json
{
  "site": {
    "name": "My Awesome Blog",
    "description": "A blog about technology and life",
    "url": "https://myblog.com",
    "author": "John Doe",
    "email": "john@myblog.com"
  },
  "build": {
    "content_dir": "content",
    "output_dir": "output",
    "template_dir": "templates",
    "static_dir": "static"
  },
  "theme": "blog",
  "features": {
    "rss": true,
    "sitemap": true,
    "search": false,
    "comments": false
  },
  "navigation": [
    {"name": "Home", "url": "/"},
    {"name": "Blog", "url": "/blog"},
    {"name": "About", "url": "/about"},
    {"name": "Contact", "url": "/contact"}
  ],
  "social": {
    "twitter": "https://twitter.com/myblog",
    "github": "https://github.com/myblog"
  }
}
```

## Templates

### Base Template

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title }} | {{ site.name }}</title>
    <meta name="description" content="{{ description }}">
    
    <!-- Open Graph -->
    <meta property="og:title" content="{{ title }}">
    <meta property="og:description" content="{{ description }}">
    <meta property="og:type" content="article">
    
    <link rel="stylesheet" href="/style.css">
</head>
<body>
    <header>
        <nav>
            <a href="/" class="logo">{{ site.name }}</a>
            <ul>
                {% for item in navigation %}
                <li><a href="{{ item.url }}">{{ item.name }}</a></li>
                {% endfor %}
            </ul>
        </nav>
    </header>
    
    <main>
        {{ content }}
    </main>
    
    <footer>
        <p>&copy; {{ year }} {{ site.name }}</p>
    </footer>
</body>
</html>
```

## Themes

| Theme | Description | Best For |
|-------|-------------|----------|
| **blog** | Clean, minimal blog | Personal blogs |
| **docs** | Documentation layout | Technical docs |
| **portfolio** | Project showcase | Creative portfolios |
| **landing** | Marketing page | Product landing |

## Python API

```python
from static_site_generator import SiteBuilder

# Create builder
builder = SiteBuilder(config="config.json")

# Build site
builder.build()

# Create new post
builder.new_post("My First Post", tags=["tutorial"])

# Serve locally
builder.serve(port=8080)
```

## Performance

- ✅ Zero JavaScript by default
- ✅ Pre-rendered HTML
- ✅ Minified CSS
- ✅ Optimized images
- ✅ Gzip ready

## Deployment

### GitHub Pages

```bash
openclaw run static-site-generator --deploy github
```

### Netlify

```bash
openclaw run static-site-generator --deploy netlify
```

### Vercel

```bash
openclaw run static-site-generator --deploy vercel
```

## Pricing

- **Free:** Basic features, local builds
- **Pro ($20):** All themes, deployment, RSS, sitemap
- **Enterprise ($50):** Custom themes, team collaboration

---

**Static sites, lightning fast.** ⚡