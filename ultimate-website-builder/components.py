#!/usr/bin/env python3
"""
Ultimate Website Builder - Components Library
Reusable UI components for all frameworks
"""

from typing import Dict, List, Optional

class Components:
    """Generate UI components"""
    
    @staticmethod
    def button(text: str, style: str = "primary", size: str = "md", icon: str = None) -> str:
        """Generate button component"""
        styles = {
            "primary": "bg-blue-500 hover:bg-blue-600 text-white",
            "secondary": "bg-gray-200 hover:bg-gray-300 text-gray-800",
            "outline": "border-2 border-blue-500 text-blue-500 hover:bg-blue-500 hover:text-white",
            "ghost": "text-gray-600 hover:bg-gray-100"
        }
        
        sizes = {
            "sm": "px-3 py-1.5 text-sm",
            "md": "px-4 py-2",
            "lg": "px-6 py-3 text-lg"
        }
        
        icon_html = f'<span class="icon">{icon}</span>' if icon else ''
        
        return f"""<button class="inline-flex items-center {styles[style]} {sizes[size]} rounded-lg font-medium transition">
  {icon_html}
  {text}
</button>"""
    
    @staticmethod
    def card(title: str, description: str, image: str = None, actions: List[str] = None) -> str:
        """Generate card component"""
        image_html = f'<img src="{image}" alt="{title}" class="w-full h-48 object-cover rounded-t-lg">' if image else ''
        
        actions_html = ""
        if actions:
            actions_html = '<div class="flex gap-2 mt-4">' + "".join([f'<button class="btn">{a}</button>' for a in actions]) + '</div>'
        
        return f"""<div class="bg-white rounded-lg shadow-lg overflow-hidden">
  {image_html}
  <div class="p-6">
    <h3 class="text-xl font-semibold mb-2">{title}</h3>
    <p class="text-gray-600">{description}</p>
    {actions_html}
  </div>
</div>"""
    
    @staticmethod
    def navbar(brand: str, links: List[Dict], cta: str = None) -> str:
        """Generate navbar component"""
        links_html = "".join([f'<a href="{l["url"]}" class="hover:text-blue-500">{l["text"]}</a>' for l in links])
        
        cta_html = f'<a href="{cta["url"]}" class="bg-blue-500 text-white px-4 py-2 rounded-lg">{cta["text"]}</a>' if cta else ''
        
        return f"""<nav class="fixed top-0 left-0 right-0 bg-white shadow z-50">
  <div class="container mx-auto px-4">
    <div class="flex items-center justify-between h-16">
      <a href="/" class="text-xl font-bold">{brand}</a>
      <div class="flex items-center gap-6">
        {links_html}
      </div>
      {cta_html}
    </div>
  </div>
</nav>"""
    
    @staticmethod
    def hero(title: str, subtitle: str, cta_primary: Dict = None, cta_secondary: Dict = None, image: str = None) -> str:
        """Generate hero section"""
        image_html = f'<img src="{image}" alt="Hero" class="absolute inset-0 w-full h-full object-cover">' if image else ''
        
        cta_primary_html = f'<a href="{cta_primary["url"]}" class="bg-white text-blue-600 px-8 py-3 rounded-full font-semibold hover:bg-opacity-90">{cta_primary["text"]}</a>' if cta_primary else ''
        cta_secondary_html = f'<a href="{cta_secondary["url"]}" class="border-2 border-white text-white px-8 py-3 rounded-full font-semibold hover:bg-white hover:text-blue-600">{cta_secondary["text"]}</a>' if cta_secondary else ''
        
        return f"""<section class="relative min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-500 to-purple-600">
  {image_html}
  <div class="relative z-10 text-center text-white px-4">
    <h1 class="text-5xl md:text-7xl font-bold mb-6">{title}</h1>
    <p class="text-xl md:text-2xl mb-8 max-w-2xl mx-auto">{subtitle}</p>
    <div class="flex flex-col sm:flex-row gap-4 justify-center">
      {cta_primary_html}
      {cta_secondary_html}
    </div>
  </div>
</section>"""
    
    @staticmethod
    def features(features: List[Dict], columns: int = 3) -> str:
        """Generate features grid"""
        feature_cards = []
        
        for f in features:
            icon = f.get('icon', '⭐')
            title = f.get('title', 'Feature')
            description = f.get('description', 'Description')
            
            feature_cards.append(f"""<div class="bg-white p-6 rounded-xl shadow-lg">
  <div class="text-4xl mb-4">{icon}</div>
  <h3 class="text-xl font-semibold mb-2">{title}</h3>
  <p class="text-gray-600">{description}</p>
</div>""")
        
        return f"""<section class="py-20 bg-gray-50">
  <div class="container mx-auto px-4">
    <h2 class="text-4xl font-bold text-center mb-12">Features</h2>
    <div class="grid grid-cols-1 md:grid-cols-{columns} gap-8">
      {"".join(feature_cards)}
    </div>
  </div>
</section>"""
    
    @staticmethod
    def pricing(plans: List[Dict], popular: int = None) -> str:
        """Generate pricing section"""
        plan_cards = []
        
        for i, plan in enumerate(plans):
            name = plan.get('name', 'Plan')
            price = plan.get('price', 0)
            features = plan.get('features', [])
            is_popular = i == popular
            
            popular_badge = '<div class="absolute top-0 right-0 bg-yellow-400 text-xs font-bold px-3 py-1 rounded-bl-lg">POPULAR</div>' if is_popular else ''
            popular_class = 'border-blue-500 border-2' if is_popular else 'border-gray-200'
            
            features_html = "".join([f'<li class="flex items-center gap-2"><span>✓</span> {f}</li>' for f in features])
            
            plan_cards.append(f"""<div class="relative bg-white p-8 rounded-xl shadow-lg border-2 {popular_class}">
  {popular_badge}
  <h3 class="text-2xl font-bold mb-2">{name}</h3>
  <div class="text-4xl font-bold mb-4">${price}<span class="text-lg">/mo</span></div>
  <ul class="space-y-2 mb-6">
    {features_html}
  </ul>
  <button class="w-full bg-blue-500 text-white py-3 rounded-lg font-semibold hover:bg-blue-600">
    Choose {name}
  </button>
</div>""")
        
        return f"""<section class="py-20">
  <div class="container mx-auto px-4">
    <h2 class="text-4xl font-bold text-center mb-12">Pricing</h2>
    <div class="grid grid-cols-1 md:grid-cols-{len(plans)} gap-8 max-w-5xl mx-auto">
      {"".join(plan_cards)}
    </div>
  </div>
</section>"""
    
    @staticmethod
    def testimonials(testimonials: List[Dict]) -> str:
        """Generate testimonials section"""
        testimonial_cards = []
        
        for t in testimonials:
            name = t.get('name', 'Customer')
            role = t.get('role', 'User')
            quote = t.get('quote', 'Great product!')
            photo = t.get('photo', 'https://ui-avatars.com/api/?name=' + name.replace(' ', '+'))
            
            testimonial_cards.append(f"""<div class="bg-white p-6 rounded-xl shadow-lg">
  <p class="text-gray-600 mb-4">"{quote}"</p>
  <div class="flex items-center gap-4">
    <img src="{photo}" alt="{name}" class="w-12 h-12 rounded-full">
    <div>
      <div class="font-semibold">{name}</div>
      <div class="text-gray-500 text-sm">{role}</div>
    </div>
  </div>
</div>""")
        
        return f"""<section class="py-20 bg-gray-50">
  <div class="container mx-auto px-4">
    <h2 class="text-4xl font-bold text-center mb-12">What People Say</h2>
    <div class="grid grid-cols-1 md:grid-cols-{len(testimonials)} gap-8">
      {"".join(testimonial_cards)}
    </div>
  </div>
</section>"""
    
    @staticmethod
    def contact_form(fields: List[Dict] = None) -> str:
        """Generate contact form"""
        if not fields:
            fields = [
                {"name": "name", "type": "text", "label": "Name", "required": True},
                {"name": "email", "type": "email", "label": "Email", "required": True},
                {"name": "message", "type": "textarea", "label": "Message", "required": True}
            ]
        
        form_fields = []
        for field in fields:
            name = field.get('name')
            field_type = field.get('type')
            label = field.get('label')
            required = 'required' if field.get('required') else ''
            
            if field_type == 'textarea':
                form_fields.append(f"""<div>
  <label for="{name}" class="block text-sm font-medium mb-2">{label}</label>
  <textarea id="{name}" name="{name}" rows="4" {required} class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500"></textarea>
</div>""")
            else:
                form_fields.append(f"""<div>
  <label for="{name}" class="block text-sm font-medium mb-2">{label}</label>
  <input type="{field_type}" id="{name}" name="{name}" {required} class="w-full px-4 py-2 border rounded-lg focus:ring-2 focus:ring-blue-500">
</div>""")
        
        return f"""<section class="py-20">
  <div class="container mx-auto px-4 max-w-2xl">
    <h2 class="text-4xl font-bold text-center mb-12">Get in Touch</h2>
    <form class="space-y-6">
      {"".join(form_fields)}
      <button type="submit" class="w-full bg-blue-500 text-white py-3 rounded-lg font-semibold hover:bg-blue-600">
        Send Message
      </button>
    </form>
  </div>
</section>"""
    
    @staticmethod
    def footer(brand: str, links: Dict, social: Dict = None) -> str:
        """Generate footer"""
        link_sections = []
        for section_name, section_links in links.items():
            link_items = "".join([f'<li><a href="{url}" class="text-gray-400 hover:text-white">{text}</a></li>' for text, url in section_links.items()])
            link_sections.append(f"""<div>
  <h4 class="font-semibold mb-4">{section_name}</h4>
  <ul class="space-y-2">
    {link_items}
  </ul>
</div>""")
        
        social_links = ""
        if social:
            social_links = "".join([f'<a href="{url}" class="text-gray-400 hover:text-white">{platform}</a>' for platform, url in social.items()])
        
        return f"""<footer class="bg-gray-900 text-white py-12">
  <div class="container mx-auto px-4">
    <div class="grid grid-cols-2 md:grid-cols-{len(links) + 1} gap-8">
      <div>
        <h3 class="text-2xl font-bold mb-4">{brand}</h3>
        <p class="text-gray-400">Building the future, one line at a time.</p>
        <div class="flex gap-4 mt-4">
          {social_links}
        </div>
      </div>
      {"".join(link_sections)}
    </div>
    <div class="border-t border-gray-800 mt-8 pt-8 text-center text-gray-400">
      &copy; 2024 {brand}. All rights reserved.
    </div>
  </div>
</footer>"""