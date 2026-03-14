#!/usr/bin/env python3
"""
Landing Page Builder - Generate professional landing pages
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

class LandingPageBuilder:
    """Generate landing pages from templates"""
    
    TEMPLATES = {
        "saas": {
            "sections": ["hero", "features", "pricing", "testimonials", "faq", "footer"],
            "colors": {"primary": "#007AFF", "secondary": "#5856D6"}
        },
        "portfolio": {
            "sections": ["hero", "about", "projects", "skills", "contact", "footer"],
            "colors": {"primary": "#1D1D1F", "secondary": "#007AFF"}
        },
        "ecommerce": {
            "sections": ["hero", "products", "features", "reviews", "newsletter", "footer"],
            "colors": {"primary": "#FF6B6B", "secondary": "#4ECDC4"}
        },
        "agency": {
            "sections": ["hero", "services", "portfolio", "team", "testimonials", "contact", "footer"],
            "colors": {"primary": "#667EEA", "secondary": "#764BA2"}
        },
        "app": {
            "sections": ["hero", "features", "screenshots", "download", "faq", "footer"],
            "colors": {"primary": "#007AFF", "secondary": "#34C759"}
        },
        "startup": {
            "sections": ["hero", "features", "pricing", "waitlist", "footer"],
            "colors": {"primary": "#FF5722", "secondary": "#FFC107"}
        }
    }
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.output_dir = Path(self.config.get("output_dir", "output"))
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {}
    
    def generate(self, template: str, name: str, **kwargs) -> dict:
        """Generate landing page from template"""
        if template not in self.TEMPLATES:
            return {"error": f"Template {template} not found. Available: {list(self.TEMPLATES.keys())}"}
        
        template_data = self.TEMPLATES[template]
        
        # Merge config with kwargs
        page_config = {
            "template": template,
            "name": name,
            "title": kwargs.get("title", f"{name} - Landing Page"),
            "description": kwargs.get("description", f"Welcome to {name}"),
            "colors": kwargs.get("colors", template_data["colors"]),
            "sections": kwargs.get("sections", template_data["sections"]),
            "features": kwargs.get("features", ["Feature 1", "Feature 2", "Feature 3"]),
            "pricing": kwargs.get("pricing", []),
            "testimonials": kwargs.get("testimonials", []),
            "social": kwargs.get("social", {}),
            "generated": datetime.now().isoformat()
        }
        
        # Generate HTML
        html = self._generate_html(page_config)
        css = self._generate_css(page_config)
        js = self._generate_js(page_config)
        
        return {
            "name": name,
            "template": template,
            "files": {
                "index.html": html,
                "style.css": css,
                "script.js": js
            }
        }
    
    def _generate_html(self, config: dict) -> str:
        """Generate HTML from config"""
        sections_html = self._generate_sections(config)
        
        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{config['title']}</title>
    <meta name="description" content="{config['description']}">
    <meta name="generator" content="Landing Page Builder">
    
    <!-- Open Graph -->
    <meta property="og:title" content="{config['title']}">
    <meta property="og:description" content="{config['description']}">
    <meta property="og:type" content="website">
    
    <!-- Twitter Card -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{config['title']}">
    <meta name="twitter:description" content="{config['description']}">
    
    <!-- Favicon -->
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    
    <!-- Styles -->
    <link rel="stylesheet" href="style.css">
    
    <!-- Structured Data -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "{config['name']}",
        "description": "{config['description']}"
    }}
    </script>
</head>
<body>
    {sections_html}
    
    <script src="script.js"></script>
</body>
</html>"""
    
    def _generate_sections(self, config: dict) -> str:
        """Generate all sections"""
        sections = []
        
        for section in config["sections"]:
            if section == "hero":
                sections.append(self._hero_section(config))
            elif section == "features":
                sections.append(self._features_section(config))
            elif section == "pricing":
                sections.append(self._pricing_section(config))
            elif section == "testimonials":
                sections.append(self._testimonials_section(config))
            elif section == "contact":
                sections.append(self._contact_section(config))
            elif section == "footer":
                sections.append(self._footer_section(config))
        
        return "\n\n".join(sections)
    
    def _hero_section(self, config: dict) -> str:
        return f"""<header class="hero">
    <nav class="navbar">
        <div class="logo">{config['name']}</div>
        <ul class="nav-links">
            <li><a href="#features">Features</a></li>
            <li><a href="#pricing">Pricing</a></li>
            <li><a href="#contact">Contact</a></li>
        </ul>
        <a href="#cta" class="btn btn-primary">Get Started</a>
    </nav>
    
    <div class="hero-content">
        <h1>{config['title']}</h1>
        <p>{config['description']}</p>
        <div class="cta-buttons">
            <a href="#cta" class="btn btn-primary">Start Free Trial</a>
            <a href="#demo" class="btn btn-secondary">Watch Demo</a>
        </div>
    </div>
</header>"""
    
    def _features_section(self, config: dict) -> str:
        features_html = "\n".join([
            f'<div class="feature">\n    <h3>{f}</h3>\n    <p>Feature description</p>\n</div>'
            for f in config.get("features", [])
        ])
        
        return f"""<section id="features" class="features">
    <h2>Features</h2>
    <div class="features-grid">
        {features_html}
    </div>
</section>"""
    
    def _pricing_section(self, config: dict) -> str:
        pricing = config.get("pricing", [
            {"name": "Free", "price": 0, "features": ["Basic features"]},
            {"name": "Pro", "price": 29, "features": ["All features"]},
            {"name": "Enterprise", "price": 99, "features": ["Custom solutions"]}
        ])
        
        pricing_html = "\n".join([
            f'<div class="pricing-card">\n    <h3>{p["name"]}</h3>\n    <div class="price">${p["price"]}/mo</div>\n    <ul class="features-list">\n        <li>{p["features"][0]}</li>\n    </ul>\n    <a href="#cta" class="btn">Choose {p["name"]}</a>\n</div>'
            for p in pricing
        ])
        
        return f"""<section id="pricing" class="pricing">
    <h2>Pricing</h2>
    <div class="pricing-grid">
        {pricing_html}
    </div>
</section>"""
    
    def _testimonials_section(self, config: dict) -> str:
        return """<section id="testimonials" class="testimonials">
    <h2>What Our Customers Say</h2>
    <div class="testimonials-grid">
        <div class="testimonial">
            <p>"Amazing product! Saved us hours of work."</p>
            <div class="author">- Happy Customer</div>
        </div>
    </div>
</section>"""
    
    def _contact_section(self, config: dict) -> str:
        return """<section id="contact" class="contact">
    <h2>Get in Touch</h2>
    <form class="contact-form">
        <input type="text" placeholder="Your Name" required>
        <input type="email" placeholder="Your Email" required>
        <textarea placeholder="Your Message" required></textarea>
        <button type="submit" class="btn btn-primary">Send Message</button>
    </form>
</section>"""
    
    def _footer_section(self, config: dict) -> str:
        social = config.get("social", {})
        social_links = ""
        
        if social.get("twitter"):
            social_links += f'<a href="{social["twitter"]}">Twitter</a>'
        if social.get("github"):
            social_links += f'<a href="{social["github"]}">GitHub</a>'
        
        return f"""<footer class="footer">
    <div class="footer-content">
        <div class="footer-brand">
            <div class="logo">{config['name']}</div>
            <p>{config['description']}</p>
        </div>
        <div class="footer-links">
            {social_links}
        </div>
    </div>
    <div class="footer-bottom">
        <p>&copy; {datetime.now().year} {config['name']}. All rights reserved.</p>
    </div>
</footer>"""
    
    def _generate_css(self, config: dict) -> str:
        """Generate CSS from config"""
        colors = config.get("colors", {"primary": "#007AFF", "secondary": "#5856D6"})
        
        return f"""/* Generated by Landing Page Builder */
:root {{
    --primary: {colors.get('primary', '#007AFF')};
    --secondary: {colors.get('secondary', '#5856D6')};
    --background: #FFFFFF;
    --text: #1D1D1F;
    --gray: #86868B;
    --light-gray: #F5F5F7;
}}

* {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}}

body {{
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
    line-height: 1.6;
    color: var(--text);
}}

/* Navbar */
.navbar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 1rem 2rem;
    background: var(--background);
    position: sticky;
    top: 0;
    z-index: 1000;
}}

.logo {{
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--primary);
}}

.nav-links {{
    display: flex;
    gap: 2rem;
    list-style: none;
}}

.nav-links a {{
    text-decoration: none;
    color: var(--text);
}}

/* Hero */
.hero {{
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    color: white;
    padding: 4rem 2rem;
    text-align: center;
    min-height: 80vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
}}

.hero-content h1 {{
    font-size: 3rem;
    margin-bottom: 1rem;
}}

/* Buttons */
.btn {{
    display: inline-block;
    padding: 0.75rem 1.5rem;
    border-radius: 0.5rem;
    text-decoration: none;
    font-weight: 600;
    transition: transform 0.2s;
}}

.btn:hover {{
    transform: translateY(-2px);
}}

.btn-primary {{
    background: var(--primary);
    color: white;
}}

.btn-secondary {{
    background: transparent;
    color: white;
    border: 2px solid white;
}}

/* Features */
.features {{
    padding: 4rem 2rem;
}}

.features-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
    max-width: 1200px;
    margin: 0 auto;
}}

.feature {{
    padding: 2rem;
    background: var(--light-gray);
    border-radius: 1rem;
}}

/* Pricing */
.pricing {{
    padding: 4rem 2rem;
    background: var(--light-gray);
}}

.pricing-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 2rem;
    max-width: 1200px;
    margin: 0 auto;
}}

.pricing-card {{
    padding: 2rem;
    background: white;
    border-radius: 1rem;
    text-align: center;
}}

.price {{
    font-size: 3rem;
    font-weight: 700;
    color: var(--primary);
}}

/* Footer */
.footer {{
    background: var(--text);
    color: white;
    padding: 2rem;
}}

/* Responsive */
@media (max-width: 768px) {{
    .navbar {{
        flex-direction: column;
    }}
    
    .hero-content h1 {{
        font-size: 2rem;
    }}
}}
"""
    
    def _generate_js(self, config: dict) -> str:
        """Generate JavaScript"""
        return """// Generated by Landing Page Builder

// Smooth scroll
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Form submission
document.querySelector('.contact-form')?.addEventListener('submit', function(e) {
    e.preventDefault();
    alert('Thank you for your message!');
    this.reset();
});

// Navbar scroll effect
window.addEventListener('scroll', function() {
    const navbar = document.querySelector('.navbar');
    if (window.scrollY > 50) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});
"""
    
    def save(self, page: dict, output_dir: str = None) -> str:
        """Save generated page to files"""
        if output_dir:
            self.output_dir = Path(output_dir)
        
        page_dir = self.output_dir / page["name"]
        page_dir.mkdir(parents=True, exist_ok=True)
        
        for filename, content in page["files"].items():
            (page_dir / filename).write_text(content)
        
        return str(page_dir)
    
    def batch_generate(self, config_file: str) -> list:
        """Generate multiple pages from config"""
        config = json.loads(Path(config_file).read_text())
        results = []
        
        for page_config in config.get("pages", []):
            page = self.generate(**page_config)
            self.save(page)
            results.append(page)
        
        return results


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Landing Page Builder")
    parser.add_argument("--template", required=True, help="Template name")
    parser.add_argument("--name", required=True, help="Page name")
    parser.add_argument("--title", help="Page title")
    parser.add_argument("--description", help="Page description")
    parser.add_argument("--output", default="output", help="Output directory")
    parser.add_argument("--batch", help="Batch config file")
    
    args = parser.parse_args()
    
    builder = LandingPageBuilder()
    
    if args.batch:
        results = builder.batch_generate(args.batch)
        print(f"✅ Generated {len(results)} pages")
        for r in results:
            print(f"   - {r['name']}")
    else:
        page = builder.generate(
            template=args.template,
            name=args.name,
            title=args.title,
            description=args.description
        )
        
        output_path = builder.save(page, args.output)
        print(f"✅ Landing page created!")
        print(f"📁 Output: {output_path}")
        print(f"📄 Files: index.html, style.css, script.js")


if __name__ == "__main__":
    main()