---
name: ultimate-website-builder
description: The complete website creation toolkit. Generate any website from scratch - landing pages, portfolios, blogs, dashboards, e-commerce. React, Next.js, Vue, Astro templates. SEO, performance, forms, API docs all included.
metadata:
  clawdbot:
    emoji: 🌐
    os: [linux, darwin, win32]
    category: webdev
    price: 50
    tags: [website, builder, generator, react, nextjs, vue, astro, seo, performance]
  openclaw:
    requires: [python3, node, npm]
    version: 1.0.0
---

# Ultimate Website Builder

Build ANY website in minutes. The complete toolkit.

## What You Can Build

| Type | Templates | Features |
|------|-----------|----------|
| **Landing Page** | SaaS, Marketing, App, Startup | CTA, pricing, testimonials |
| **Portfolio** | Developer, Designer, Agency | Projects, about, contact |
| **Blog** | Personal, Tech, News | Posts, categories, RSS |
| **Dashboard** | Admin, Analytics, E-commerce | Charts, tables, CRUD |
| **E-commerce** | Shop, Marketplace, Single Product | Cart, checkout, inventory |
| **Documentation** | API docs, Handbook, Wiki | Search, navigation, versioning |

## Frameworks

| Framework | Use Case | Output |
|-----------|----------|--------|
| **Next.js** | Production apps | React + SSR + API routes |
| **Astro** | Static sites | Zero JS, maximum performance |
| **Vue 3** | Interactive apps | Composition API + Vite |
| **React** | SPAs | Components + TypeScript |
| **Plain HTML** | Simple sites | No build step needed |

## Features

- 🚀 **One Command** - Generate complete website
- 📱 **Responsive** - Mobile-first design
- 🔍 **SEO Ready** - Meta tags, sitemap, structured data
- ⚡ **Fast** - Performance optimized
- 🎨 **Beautiful** - Modern, clean design
- 🔧 **Customizable** - Easy to modify
- 📦 **Complete** - Everything included

## Installation

```bash
# Copy to skills folder
cp -r ultimate-website-builder ~/.openclaw/workspace/skills/

# Run
openclaw run ultimate-website-builder
```

## Quick Start

### Interactive Mode

```bash
# Interactive website builder
openclaw run ultimate-website-builder

# Output:
# 🌐 Ultimate Website Builder
# 
# What type of website?
# 1. Landing Page
# 2. Portfolio
# 3. Blog
# 4. Dashboard
# 5. E-commerce
# 6. Documentation
# 
# Choose [1-6]: 1
# 
# Which framework?
# 1. Next.js (recommended)
# 2. Astro (static)
# 3. Vue 3
# 4. React
# 5. Plain HTML
# 
# Choose [1-5]: 1
# 
# Website name: MyApp
# Description: The best app ever
# Author: John Doe
# 
# ✅ Generating...
# 
# Created:
# - myapp/
#   - package.json
#   - next.config.js
#   - app/
#     - layout.tsx
#     - page.tsx
#     - globals.css
#   - components/
#     - Hero.tsx
#     - Features.tsx
#     - Pricing.tsx
#     - Testimonials.tsx
#     - Footer.tsx
#   - public/
#     - favicon.ico
#     - og-image.png
# 
# 🚀 Ready!
# 
# cd myapp && npm install && npm run dev
```

### Command Line Mode

```bash
# Generate landing page with Next.js
openclaw run ultimate-website-builder \
    --type landing \
    --framework nextjs \
    --name "MyApp" \
    --description "The best app" \
    --author "John Doe"

# Generate portfolio with Astro
openclaw run ultimate-website-builder \
    --type portfolio \
    --framework astro \
    --name "JohnDoe" \
    --theme dark

# Generate blog with Vue
openclaw run ultimate-website-builder \
    --type blog \
    --framework vue \
    --name "TechBlog"
```

## Website Types

### 1. Landing Page

```bash
openclaw run ultimate-website-builder --type landing
```

**Includes:**
- Hero section with CTA
- Features grid
- Pricing table
- Testimonials
- FAQ accordion
- Contact form
- Footer

**Output:**
```
landing/
├── app/
│   ├── page.tsx         # Homepage
│   ├── layout.tsx       # Root layout
│   └── globals.css      # Global styles
├── components/
│   ├── Hero.tsx
│   ├── Features.tsx
│   ├── Pricing.tsx
│   ├── Testimonials.tsx
│   ├── FAQ.tsx
│   └── Footer.tsx
└── public/
    └── images/
```

### 2. Portfolio

```bash
openclaw run ultimate-website-builder --type portfolio
```

**Includes:**
- Hero with photo
- About section
- Project gallery
- Skills & technologies
- Experience timeline
- Contact form

### 3. Blog

```bash
openclaw run ultimate-website-builder --type blog
```

**Includes:**
- Post listing
- Single post page
- Categories/tags
- RSS feed
- Search
- Newsletter signup

### 4. Dashboard

```bash
openclaw run ultimate-website-builder --type dashboard
```

**Includes:**
- Sidebar navigation
- Header with user menu
- Dashboard cards
- Data tables
- Charts (using Recharts)
- Settings page

### 5. E-commerce

```bash
openclaw run ultimate-website-builder --type ecommerce
```

**Includes:**
- Product grid
- Product detail page
- Shopping cart
- Checkout flow
- Order confirmation
- Inventory management

### 6. Documentation

```bash
openclaw run ultimate-website-builder --type docs
```

**Includes:**
- Sidebar navigation
- Search
- Code blocks with syntax highlighting
- API reference
- Versioning
- Edit on GitHub link

## Frameworks

### Next.js (Recommended)

```bash
openclaw run ultimate-website-builder --framework nextjs
```

**Features:**
- App Router
- Server Components
- API Routes
- Image Optimization
- Font Optimization
- TypeScript

### Astro (Static)

```bash
openclaw run ultimate-website-builder --framework astro
```

**Features:**
- Zero JavaScript by default
- Maximum performance
- Markdown support
- Content collections
- Image optimization

### Vue 3

```bash
openclaw run ultimate-website-builder --framework vue
```

**Features:**
- Composition API
- Vite build
- TypeScript
- Pinia state
- Vue Router

### React SPA

```bash
openclaw run ultimate-website-builder --framework react
```

**Features:**
- Vite build
- TypeScript
- React Router
- Context API

### Plain HTML

```bash
openclaw run ultimate-website-builder --framework html
```

**Features:**
- No build step
- Zero dependencies
- Maximum compatibility
- Easy deployment

## Complete Example

```bash
# Generate complete SaaS landing page
openclaw run ultimate-website-builder \
    --type landing \
    --framework nextjs \
    --name "CloudSync" \
    --description "Cloud storage for modern teams" \
    --features "Unlimited Storage,End-to-End Encryption,Real-time Sync,Team Collaboration" \
    --pricing "Free,0,5GB,Basic;Pro,29,100GB,Priority;Enterprise,99,Unlimited,24/7" \
    --theme dark \
    --seo \
    --analytics \
    --output ./cloudsync

# Output:
# 🌐 Generating CloudSync...
# 
# ✅ Created Next.js project
# ✅ Added components
# ✅ Configured SEO
# ✅ Added analytics
# ✅ Generated sitemap
# ✅ Added robots.txt
# 
# 📁 Output: ./cloudsync/
# 
# 🚀 Next steps:
# cd cloudsync
# npm install
# npm run dev
# 
# 🌐 Open: http://localhost:3000
```

## SEO Features

```bash
openclaw run ultimate-website-builder --seo
```

**Includes:**
- Meta tags (title, description, keywords)
- Open Graph tags
- Twitter Card tags
- Canonical URLs
- Sitemap.xml
- Robots.txt
- Structured data (JSON-LD)
- Favicon
- OG image

## Analytics

```bash
openclaw run ultimate-website-builder --analytics
```

**Supports:**
- Google Analytics 4
- Plausible
- Fathom
- Umami
- Custom events

## Configuration

Edit `config.json`:

```json
{
  "type": "landing",
  "framework": "nextjs",
  "name": "MyApp",
  "description": "The best app ever",
  "author": "John Doe",
  "theme": "dark",
  "colors": {
    "primary": "#007AFF",
    "secondary": "#5856D6",
    "background": "#FFFFFF",
    "text": "#1D1D1F"
  },
  "features": [
    "Feature 1",
    "Feature 2",
    "Feature 3"
  ],
  "pricing": [
    {"name": "Free", "price": 0, "features": ["5GB"]},
    {"name": "Pro", "price": 29, "features": ["100GB"]}
  ],
  "seo": {
    "title": "MyApp - The Best App",
    "description": "Description for SEO",
    "keywords": ["app", "saas", "software"],
    "ogImage": "/og-image.png"
  },
  "analytics": {
    "provider": "google",
    "trackingId": "G-XXXXXXXXXX"
  },
  "social": {
    "twitter": "https://twitter.com/myapp",
    "github": "https://github.com/myapp"
  }
}
```

## Python API

```python
from ultimate_website_builder import WebsiteBuilder

# Create builder
builder = WebsiteBuilder()

# Generate landing page
site = builder.generate(
    type="landing",
    framework="nextjs",
    name="MyApp",
    description="The best app",
    features=["Fast", "Secure", "Easy"]
)

# Save to directory
builder.save(site, output_dir="./myapp")

# Get next steps
print(builder.get_next_steps(site))
```

## Deployment

### Vercel

```bash
cd myapp
vercel
```

### Netlify

```bash
cd myapp
netlify deploy --prod
```

### GitHub Pages

```bash
cd myapp
npm run build
# Push to gh-pages branch
```

## Output Structure

```
myapp/
├── package.json
├── next.config.js
├── tailwind.config.js
├── tsconfig.json
├── app/
│   ├── layout.tsx
│   ├── page.tsx
│   ├── globals.css
│   └── api/
│       └── contact.ts
├── components/
│   ├── Hero.tsx
│   ├── Features.tsx
│   ├── Pricing.tsx
│   ├── Testimonials.tsx
│   ├── FAQ.tsx
│   ├── Contact.tsx
│   └── Footer.tsx
├── lib/
│   └── utils.ts
├── public/
│   ├── favicon.ico
│   ├── og-image.png
│   └── images/
├── sitemap.xml
└── robots.txt
```

## Pricing

- **Free:** Basic templates, no customization
- **Pro ($50):** All templates, all frameworks, SEO, analytics
- **Enterprise ($200):** White-label, priority support, custom features

---

**Build anything. Ship faster.** 🌐