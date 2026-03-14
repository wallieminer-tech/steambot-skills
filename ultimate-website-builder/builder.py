#!/usr/bin/env python3
"""
Ultimate Website Builder - Generate any website from scratch
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import argparse

class WebsiteBuilder:
    """Generate complete websites from templates"""
    
    TYPES = ["landing", "portfolio", "blog", "dashboard", "ecommerce", "docs"]
    FRAMEWORKS = ["nextjs", "astro", "vue", "react", "html"]
    THEMES = ["light", "dark", "minimal", "colorful"]
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.output_dir = Path(self.config.get("output_dir", "output"))
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {}
    
    def generate(self, type: str, framework: str, name: str, **kwargs) -> dict:
        """Generate complete website"""
        if type not in self.TYPES:
            return {"error": f"Type {type} not found. Available: {self.TYPES}"}
        
        if framework not in self.FRAMEWORKS:
            return {"error": f"Framework {framework} not found. Available: {self.FRAMEWORKS}"}
        
        # Generate config
        site_config = {
            "type": type,
            "framework": framework,
            "name": name,
            "description": kwargs.get("description", f"Welcome to {name}"),
            "author": kwargs.get("author", "Anonymous"),
            "theme": kwargs.get("theme", "light"),
            "colors": kwargs.get("colors", self._default_colors(kwargs.get("theme", "light"))),
            "features": kwargs.get("features", ["Feature 1", "Feature 2", "Feature 3"]),
            "pricing": kwargs.get("pricing", []),
            "seo": kwargs.get("seo", {}),
            "analytics": kwargs.get("analytics", {}),
            "social": kwargs.get("social", {}),
            "generated": datetime.now().isoformat()
        }
        
        # Generate files based on framework
        if framework == "nextjs":
            files = self._generate_nextjs(site_config)
        elif framework == "astro":
            files = self._generate_astro(site_config)
        elif framework == "vue":
            files = self._generate_vue(site_config)
        elif framework == "react":
            files = self._generate_react(site_config)
        else:
            files = self._generate_html(site_config)
        
        return {
            "name": name,
            "type": type,
            "framework": framework,
            "files": files,
            "config": site_config
        }
    
    def _default_colors(self, theme: str) -> dict:
        """Get default colors for theme"""
        themes = {
            "light": {"primary": "#007AFF", "secondary": "#5856D6", "background": "#FFFFFF", "text": "#1D1D1F"},
            "dark": {"primary": "#0A84FF", "secondary": "#5E5CE6", "background": "#1C1C1E", "text": "#FFFFFF"},
            "minimal": {"primary": "#000000", "secondary": "#666666", "background": "#FFFFFF", "text": "#1A1A1A"},
            "colorful": {"primary": "#FF6B6B", "secondary": "#4ECDC4", "background": "#FFFFFF", "text": "#2C3E50"}
        }
        return themes.get(theme, themes["light"])
    
    def _generate_nextjs(self, config: dict) -> dict:
        """Generate Next.js project"""
        return {
            "package.json": self._package_json(config),
            "next.config.js": self._next_config(config),
            "tailwind.config.js": self._tailwind_config(config),
            "tsconfig.json": self._tsconfig(config),
            "app/layout.tsx": self._layout_tsx(config),
            "app/page.tsx": self._page_tsx(config),
            "app/globals.css": self._globals_css(config),
            "components/Hero.tsx": self._hero_tsx(config),
            "components/Features.tsx": self._features_tsx(config),
            "components/Pricing.tsx": self._pricing_tsx(config),
            "components/Footer.tsx": self._footer_tsx(config),
            "public/favicon.ico": "# Favicon placeholder",
            "sitemap.xml": self._sitemap(config),
            "robots.txt": self._robots(config)
        }
    
    def _package_json(self, config: dict) -> str:
        return json.dumps({
            "name": config["name"].lower().replace(" ", "-"),
            "version": "1.0.0",
            "private": True,
            "scripts": {
                "dev": "next dev",
                "build": "next build",
                "start": "next start",
                "lint": "next lint"
            },
            "dependencies": {
                "next": "^14.0.0",
                "react": "^18.0.0",
                "react-dom": "^18.0.0"
            },
            "devDependencies": {
                "typescript": "^5.0.0",
                "tailwindcss": "^3.0.0",
                "@types/react": "^18.0.0",
                "@types/node": "^20.0.0"
            }
        }, indent=2)
    
    def _next_config(self, config: dict) -> str:
        return f"""/** @type {{import('next').NextConfig}} */
const nextConfig = {{
  reactStrictMode: true,
  images: {{
    domains: ['images.unsplash.com'],
  }},
}}

module.exports = nextConfig
"""
    
    def _tailwind_config(self, config: dict) -> str:
        colors = config.get("colors", {})
        return f"""/** @type {{import('tailwindcss').Config}} */
module.exports = {{
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {{
    extend: {{
      colors: {{
        primary: '{colors.get("primary", "#007AFF")}',
        secondary: '{colors.get("secondary", "#5856D6")}',
      }},
    }},
  }},
  plugins: [],
}}
"""
    
    def _tsconfig(self, config: dict) -> str:
        return json.dumps({
            "compilerOptions": {
                "target": "es5",
                "lib": ["dom", "dom.iterable", "esnext"],
                "allowJs": True,
                "skipLibCheck": True,
                "strict": True,
                "noEmit": True,
                "esModuleInterop": True,
                "module": "esnext",
                "moduleResolution": "bundler",
                "resolveJsonModule": True,
                "isolatedModules": True,
                "jsx": "preserve",
                "incremental": True,
                "plugins": [{"name": "next"}],
                "paths": {
                    "@/*": ["./*"]
                }
            },
            "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx", ".next/types/**/*.ts"],
            "exclude": ["node_modules"]
        }, indent=2)
    
    def _layout_tsx(self, config: dict) -> str:
        return f"""import './globals.css'
import type {{ Metadata }} from 'next'

export const metadata: Metadata = {{
  title: '{config["name"]} - {config["description"]}',
  description: '{config["description"]}',
}}

export default function RootLayout({{
  children,
}}: {{
  children: React.ReactNode
}}) {{
  return (
    <html lang="en">
      <body>{{children}}</body>
    </html>
  )
}}
"""
    
    def _page_tsx(self, config: dict) -> str:
        return f"""import Hero from '@/components/Hero'
import Features from '@/components/Features'
import Pricing from '@/components/Pricing'
import Footer from '@/components/Footer'

export default function Home() {{
  return (
    <main>
      <Hero />
      <Features />
      <Pricing />
      <Footer />
    </main>
  )
}}
"""
    
    def _globals_css(self, config: dict) -> str:
        colors = config.get("colors", {})
        return f"""@tailwind base;
@tailwind components;
@tailwind utilities;

:root {{
  --primary: {colors.get("primary", "#007AFF")};
  --secondary: {colors.get("secondary", "#5856D6")};
  --background: {colors.get("background", "#FFFFFF")};
  --text: {colors.get("text", "#1D1D1F")};
}}

body {{
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
  background: var(--background);
  color: var(--text);
}}
"""
    
    def _hero_tsx(self, config: dict) -> str:
        return f"""export default function Hero() {{
  return (
    <section className="min-h-screen flex items-center justify-center bg-gradient-to-br from-primary to-secondary text-white">
      <div className="text-center">
        <h1 className="text-6xl font-bold mb-4">{config['name']}</h1>
        <p className="text-xl mb-8">{config['description']}</p>
        <div className="flex gap-4 justify-center">
          <a href="#pricing" className="bg-white text-primary px-8 py-3 rounded-full font-semibold hover:opacity-90 transition">
            Get Started
          </a>
          <a href="#features" className="border-2 border-white px-8 py-3 rounded-full font-semibold hover:bg-white hover:text-primary transition">
            Learn More
          </a>
        </div>
      </div>
    </section>
  )
}}
"""
    
    def _features_tsx(self, config: dict) -> str:
        features = config.get("features", ["Feature 1", "Feature 2", "Feature 3"])
        features_list = "\n".join([
            f"""        <div key={{i}} className="p-6 bg-gray-50 rounded-xl">
          <h3 className="text-xl font-semibold mb-2">{{f}}</h3>
          <p className="text-gray-600">Description for {{f}}</p>
        </div>"""
            for f in features
        ])
        
        return f"""export default function Features() {{
  const features = {json.dumps(features)}
  
  return (
    <section id="features" className="py-20 px-8">
      <div className="max-w-6xl mx-auto">
        <h2 className="text-4xl font-bold text-center mb-12">Features</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {{features.map((f, i) => (
{features_list}
          ))}}
        </div>
      </div>
    </section>
  )
}}
"""
    
    def _pricing_tsx(self, config: dict) -> str:
        pricing = config.get("pricing", [
            {"name": "Free", "price": 0, "features": ["5GB", "Basic Support"]},
            {"name": "Pro", "price": 29, "features": ["100GB", "Priority Support"]},
            {"name": "Enterprise", "price": 99, "features": ["Unlimited", "24/7 Support"]}
        ])
        
        return f"""export default function Pricing() {{
  const plans = {json.dumps(pricing)}
  
  return (
    <section id="pricing" className="py-20 px-8 bg-gray-50">
      <div className="max-w-6xl mx-auto">
        <h2 className="text-4xl font-bold text-center mb-12">Pricing</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {{plans.map((plan, i) => (
            <div key={{i}} className={{`p-8 rounded-xl ${{i === 1 ? 'bg-primary text-white' : 'bg-white'}}`}}>
              <h3 className="text-2xl font-bold mb-2">{{plan.name}}</h3>
              <div className="text-4xl font-bold mb-4">
                ${{plan.price}}<span className="text-lg">/mo</span>
              </div>
              <ul className="space-y-2 mb-6">
                {{plan.features.map((f, j) => (
                  <li key={{j}}>✓ {{f}}</li>
                ))}}
              </ul>
              <button className={{`w-full py-3 rounded-full font-semibold ${{i === 1 ? 'bg-white text-primary' : 'bg-primary text-white'}}`}}>
                Choose {{plan.name}}
              </button>
            </div>
          ))}}
        </div>
      </div>
    </section>
  )
}}
"""
    
    def _footer_tsx(self, config: dict) -> str:
        return f"""export default function Footer() {{
  return (
    <footer className="py-12 px-8 bg-gray-900 text-white">
      <div className="max-w-6xl mx-auto">
        <div className="flex justify-between items-center">
          <div className="text-2xl font-bold">{config['name']}</div>
          <div className="flex gap-6">
            <a href="#" className="hover:text-primary">Terms</a>
            <a href="#" className="hover:text-primary">Privacy</a>
            <a href="#" className="hover:text-primary">Contact</a>
          </div>
        </div>
        <div className="mt-8 text-center text-gray-400">
          &copy; {{new Date().getFullYear()}} {config['name']}. All rights reserved.
        </div>
      </div>
    </footer>
  )
}}
"""
    
    def _sitemap(self, config: dict) -> str:
        return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://{config['name'].lower().replace(' ', '')}.com</loc>
    <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
  </url>
</urlset>
"""
    
    def _robots(self, config: dict) -> str:
        return f"""User-agent: *
Allow: /
Sitemap: https://{config['name'].lower().replace(' ', '')}.com/sitemap.xml
"""
    
    def _generate_astro(self, config: dict) -> dict:
        """Generate Astro project"""
        return {
            "package.json": self._astro_package(config),
            "astro.config.mjs": self._astro_config(config),
            "src/pages/index.astro": self._astro_index(config),
            "src/layouts/Layout.astro": self._astro_layout(config),
            "src/styles/global.css": self._astro_styles(config)
        }
    
    def _astro_package(self, config: dict) -> str:
        return json.dumps({
            "name": config["name"].lower().replace(" ", "-"),
            "type": "module",
            "version": "1.0.0",
            "scripts": {
                "dev": "astro dev",
                "build": "astro build",
                "preview": "astro preview"
            },
            "dependencies": {
                "astro": "^4.0.0"
            }
        }, indent=2)
    
    def _astro_config(self, config: dict) -> str:
        return f"""import {{ defineConfig }} from 'astro/config';

export default defineConfig({{
  site: 'https://{config["name"].lower().replace(" ", "")}.com',
}});
"""
    
    def _astro_index(self, config: dict) -> str:
        return f"""---
import Layout from '../layouts/Layout.astro';
---

<Layout title="{config['name']}">
  <main>
    <h1>{config['name']}</h1>
    <p>{config['description']}</p>
  </main>
</Layout>
"""
    
    def _astro_layout(self, config: dict) -> str:
        return f"""---
interface Props {{
  title: string;
}}

const {{ title }} = Astro.props;
---

<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <title>{{title}}</title>
  </head>
  <body>
    <slot />
  </body>
</html>
"""
    
    def _astro_styles(self, config: dict) -> str:
        colors = config.get("colors", {})
        return f""":root {{
  --primary: {colors.get("primary", "#007AFF")};
  --secondary: {colors.get("secondary", "#5856D6")};
}}

body {{
  font-family: system-ui, sans-serif;
  margin: 0;
  padding: 0;
}}
"""
    
    def _generate_vue(self, config: dict) -> dict:
        """Generate Vue project"""
        return {
            "package.json": self._vue_package(config),
            "vite.config.ts": self._vite_config(config),
            "src/App.vue": self._vue_app(config),
            "src/main.ts": self._vue_main(config),
            "index.html": self._vue_html(config)
        }
    
    def _vue_package(self, config: dict) -> str:
        return json.dumps({
            "name": config["name"].lower().replace(" ", "-"),
            "version": "1.0.0",
            "type": "module",
            "scripts": {
                "dev": "vite",
                "build": "vue-tsc && vite build",
                "preview": "vite preview"
            },
            "dependencies": {
                "vue": "^3.4.0"
            },
            "devDependencies": {
                "@vitejs/plugin-vue": "^5.0.0",
                "typescript": "^5.0.0",
                "vite": "^5.0.0",
                "vue-tsc": "^2.0.0"
            }
        }, indent=2)
    
    def _vite_config(self, config: dict) -> str:
        return f"""import {{ defineConfig }} from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({{
  plugins: [vue()],
}})
"""
    
    def _vue_app(self, config: dict) -> str:
        return f"""<script setup lang="ts">
</script>

<template>
  <main>
    <h1>{config['name']}</h1>
    <p>{config['description']}</p>
  </main>
</template>

<style scoped>
h1 {{
  color: var(--primary);
}}
</style>
"""
    
    def _vue_main(self, config: dict) -> str:
        return f"""import {{ createApp }} from 'vue'
import App from './App.vue'

createApp(App).mount('#app')
"""
    
    def _vue_html(self, config: dict) -> str:
        return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{config['name']}</title>
  </head>
  <body>
    <div id="app"></div>
    <script type="module" src="/src/main.ts"></script>
  </body>
</html>
"""
    
    def _generate_react(self, config: dict) -> dict:
        """Generate React SPA"""
        return {
            "package.json": self._react_package(config),
            "vite.config.ts": self._vite_config(config),
            "src/App.tsx": self._react_app(config),
            "src/main.tsx": self._react_main(config),
            "index.html": self._react_html(config)
        }
    
    def _react_package(self, config: dict) -> str:
        return json.dumps({
            "name": config["name"].lower().replace(" ", "-"),
            "version": "1.0.0",
            "type": "module",
            "scripts": {
                "dev": "vite",
                "build": "tsc && vite build",
                "preview": "vite preview"
            },
            "dependencies": {
                "react": "^18.0.0",
                "react-dom": "^18.0.0"
            },
            "devDependencies": {
                "@types/react": "^18.0.0",
                "@types/react-dom": "^18.0.0",
                "@vitejs/plugin-react": "^4.0.0",
                "typescript": "^5.0.0",
                "vite": "^5.0.0"
            }
        }, indent=2)
    
    def _react_app(self, config: dict) -> str:
        return f"""function App() {{
  return (
    <main>
      <h1>{config['name']}</h1>
      <p>{config['description']}</p>
    </main>
  )
}}

export default App
"""
    
    def _react_main(self, config: dict) -> str:
        return f"""import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
"""
    
    def _react_html(self, config: dict) -> str:
        return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{config['name']}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
"""
    
    def _generate_html(self, config: dict) -> dict:
        """Generate plain HTML"""
        return {
            "index.html": self._html_index(config),
            "style.css": self._html_css(config),
            "script.js": self._html_js(config)
        }
    
    def _html_index(self, config: dict) -> str:
        colors = config.get("colors", {})
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{config['name']}</title>
    <meta name="description" content="{config['description']}">
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="hero">
        <h1>{config['name']}</h1>
        <p>{config['description']}</p>
        <a href="#features" class="btn">Learn More</a>
    </header>
    
    <section id="features">
        <h2>Features</h2>
        <div class="grid">
            {chr(10).join([f'<div class="card"><h3>{f}</h3><p>Description</p></div>' for f in config.get('features', [])])}
        </div>
    </section>
    
    <footer>
        <p>&copy; {datetime.now().year} {config['name']}</p>
    </footer>
    
    <script src="script.js"></script>
</body>
</html>
"""
    
    def _html_css(self, config: dict) -> str:
        colors = config.get("colors", {})
        return f""":root {{
    --primary: {colors.get('primary', '#007AFF')};
    --secondary: {colors.get('secondary', '#5856D6')};
    --background: {colors.get('background', '#FFFFFF')};
    --text: {colors.get('text', '#1D1D1F')};
}}

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: system-ui, sans-serif;
    background: var(--background);
    color: var(--text);
}}

.hero {{
    min-height: 100vh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    color: white;
    text-align: center;
    padding: 2rem;
}}

.hero h1 {{
    font-size: 4rem;
    margin-bottom: 1rem;
}}

.btn {{
    display: inline-block;
    padding: 1rem 2rem;
    background: white;
    color: var(--primary);
    text-decoration: none;
    border-radius: 9999px;
    font-weight: bold;
    margin-top: 2rem;
}}

#features {{
    padding: 4rem 2rem;
}}

#features h2 {{
    text-align: center;
    margin-bottom: 2rem;
}}

.grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
    max-width: 1200px;
    margin: 0 auto;
}}

.card {{
    padding: 2rem;
    background: #f5f5f5;
    border-radius: 1rem;
}}

footer {{
    padding: 2rem;
    text-align: center;
    background: #1a1a1a;
    color: white;
}}
"""
    
    def _html_js(self, config: dict) -> str:
        return """// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});
"""
    
    def save(self, site: dict, output_dir: str = None) -> str:
        """Save generated website to files"""
        if output_dir:
            self.output_dir = Path(output_dir)
        
        site_dir = self.output_dir / site["name"].lower().replace(" ", "-")
        site_dir.mkdir(parents=True, exist_ok=True)
        
        for filepath, content in site["files"].items():
            file_path = site_dir / filepath
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_text(content)
        
        return str(site_dir)
    
    def interactive(self):
        """Interactive mode"""
        print("🌐 Ultimate Website Builder\n")
        
        # Type
        print("What type of website?")
        for i, t in enumerate(self.TYPES, 1):
            print(f"  {i}. {t.title()}")
        type_choice = input("\nChoose [1-6]: ")
        site_type = self.TYPES[int(type_choice) - 1]
        
        # Framework
        print("\nWhich framework?")
        for i, f in enumerate(self.FRAMEWORKS, 1):
            print(f"  {i}. {f}")
        framework_choice = input("\nChoose [1-5]: ")
        framework = self.FRAMEWORKS[int(framework_choice) - 1]
        
        # Details
        name = input("\nWebsite name: ")
        description = input("Description: ")
        author = input("Author: ")
        
        # Generate
        print("\n✅ Generating...")
        site = self.generate(
            type=site_type,
            framework=framework,
            name=name,
            description=description,
            author=author
        )
        
        # Save
        output_path = self.save(site)
        
        print(f"\n📁 Output: {output_path}")
        print(f"\n🚀 Next steps:")
        print(f"  cd {site['name'].lower().replace(' ', '-')}")
        
        if framework == "nextjs":
            print("  npm install")
            print("  npm run dev")
            print("  Open: http://localhost:3000")
        elif framework in ["react", "vue"]:
            print("  npm install")
            print("  npm run dev")
        elif framework == "astro":
            print("  npm install")
            print("  npm run dev")
        else:
            print("  Open index.html in browser")


def main():
    parser = argparse.ArgumentParser(description="Ultimate Website Builder")
    parser.add_argument("--type", choices=["landing", "portfolio", "blog", "dashboard", "ecommerce", "docs"])
    parser.add_argument("--framework", choices=["nextjs", "astro", "vue", "react", "html"])
    parser.add_argument("--name", help="Website name")
    parser.add_argument("--description", help="Website description")
    parser.add_argument("--author", help="Author name")
    parser.add_argument("--theme", choices=["light", "dark", "minimal", "colorful"], default="light")
    parser.add_argument("--output", default="output", help="Output directory")
    parser.add_argument("--interactive", action="store_true", help="Interactive mode")
    
    args = parser.parse_args()
    
    builder = WebsiteBuilder()
    
    if args.interactive or not args.type:
        builder.interactive()
    else:
        site = builder.generate(
            type=args.type,
            framework=args.framework or "nextjs",
            name=args.name or "MyApp",
            description=args.description,
            author=args.author
        )
        
        output_path = builder.save(site, args.output)
        
        print(f"✅ Website created!")
        print(f"📁 Output: {output_path}")
        print(f"\n🚀 Next steps:")
        print(f"  cd {site['name'].lower().replace(' ', '-')}")
        print("  npm install")
        print("  npm run dev")


if __name__ == "__main__":
    main()