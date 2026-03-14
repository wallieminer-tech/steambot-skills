#!/usr/bin/env python3
"""
Ultimate Website Builder - Templates Module
Pre-built templates for each website type
"""

from typing import Dict, List

class Templates:
    """Template definitions for all website types"""
    
    @staticmethod
    def get_template(template_type: str) -> Dict:
        """Get template configuration"""
        templates = {
            "landing": {
                "sections": ["hero", "features", "pricing", "testimonials", "faq", "footer"],
                "components": {
                    "hero": {
                        "title": "Welcome to {name}",
                        "subtitle": "{description}",
                        "cta": "Get Started",
                        "cta_secondary": "Learn More"
                    },
                    "features": {
                        "grid": 3,
                        "icons": True,
                        "description": True
                    },
                    "pricing": {
                        "tiers": 3,
                        "popular": True,
                        "features": 3
                    },
                    "testimonials": {
                        "count": 3,
                        "photos": True,
                        "company": True
                    },
                    "faq": {
                        "count": 5,
                        "accordion": True
                    }
                },
                "colors": {
                    "primary": "#007AFF",
                    "secondary": "#5856D6",
                    "accent": "#FF9500"
                }
            },
            
            "portfolio": {
                "sections": ["hero", "about", "projects", "skills", "experience", "contact", "footer"],
                "components": {
                    "hero": {
                        "photo": True,
                        "title": "Hi, I'm {name}",
                        "subtitle": "{role}",
                        "social_links": True
                    },
                    "about": {
                        "bio": True,
                        "photo": True,
                        "resume_link": True
                    },
                    "projects": {
                        "grid": "masonry",
                        "filters": True,
                        "modal": True
                    },
                    "skills": {
                        "categories": ["Frontend", "Backend", "Tools"],
                        "progress_bars": True
                    },
                    "experience": {
                        "timeline": True,
                        "company_logos": True
                    }
                },
                "colors": {
                    "primary": "#007AFF",
                    "dark": "#1D1D1F"
                }
            },
            
            "blog": {
                "sections": ["header", "featured", "posts", "sidebar", "footer"],
                "components": {
                    "header": {
                        "logo": True,
                        "navigation": ["Home", "Categories", "About", "Contact"],
                        "search": True
                    },
                    "featured": {
                        "count": 3,
                        "carousel": True
                    },
                    "posts": {
                        "layout": "grid",
                        "cards": True,
                        "pagination": True
                    },
                    "sidebar": {
                        "about": True,
                        "categories": True,
                        "newsletter": True,
                        "social": True
                    }
                },
                "features": {
                    "rss": True,
                    "comments": True,
                    "search": True,
                    "tags": True,
                    "reading_time": True
                }
            },
            
            "dashboard": {
                "sections": ["sidebar", "header", "main", "footer"],
                "components": {
                    "sidebar": {
                        "logo": True,
                        "navigation": ["Dashboard", "Analytics", "Users", "Settings"],
                        "collapse": True
                    },
                    "header": {
                        "search": True,
                        "notifications": True,
                        "user_menu": True
                    },
                    "main": {
                        "cards": 4,
                        "charts": 2,
                        "table": True
                    }
                },
                "features": {
                    "dark_mode": True,
                    "responsive": True,
                    "real_time": False
                }
            },
            
            "ecommerce": {
                "sections": ["header", "hero", "products", "features", "newsletter", "footer"],
                "components": {
                    "header": {
                        "logo": True,
                        "search": True,
                        "cart": True,
                        "account": True
                    },
                    "hero": {
                        "slider": True,
                        "promotions": True
                    },
                    "products": {
                        "grid": 4,
                        "filters": True,
                        "quick_view": True,
                        "add_to_cart": True
                    },
                    "cart": {
                        "sidebar": True,
                        "quantity": True,
                        "remove": True
                    },
                    "checkout": {
                        "steps": 3,
                        "guest": True,
                        "payment": ["card", "paypal"]
                    }
                },
                "features": {
                    "wishlist": True,
                    "reviews": True,
                    "inventory": False,
                    "analytics": True
                }
            },
            
            "docs": {
                "sections": ["sidebar", "content", "footer"],
                "components": {
                    "sidebar": {
                        "navigation": True,
                        "search": True,
                        "versioning": True
                    },
                    "content": {
                        "toc": True,
                        "breadcrumbs": True,
                        "edit_link": True,
                        "last_updated": True
                    }
                },
                "features": {
                    "syntax_highlighting": True,
                    "copy_code": True,
                    "search": True,
                    "dark_mode": True
                }
            }
        }
        
        return templates.get(template_type, templates["landing"])
    
    @staticmethod
    def get_styles(template_type: str, theme: str = "light") -> Dict:
        """Get style configuration"""
        styles = {
            "light": {
                "background": "#FFFFFF",
                "text": "#1D1D1F",
                "primary": "#007AFF",
                "secondary": "#5856D6",
                "accent": "#FF9500",
                "border": "#E5E5EA",
                "card": "#F5F5F7"
            },
            "dark": {
                "background": "#1C1C1E",
                "text": "#FFFFFF",
                "primary": "#0A84FF",
                "secondary": "#5E5CE6",
                "accent": "#FF9F0A",
                "border": "#3A3A3C",
                "card": "#2C2C2E"
            },
            "minimal": {
                "background": "#FFFFFF",
                "text": "#1A1A1A",
                "primary": "#000000",
                "secondary": "#666666",
                "accent": "#333333",
                "border": "#E0E0E0",
                "card": "#F8F8F8"
            },
            "colorful": {
                "background": "#FFFFFF",
                "text": "#2C3E50",
                "primary": "#FF6B6B",
                "secondary": "#4ECDC4",
                "accent": "#FFE66D",
                "border": "#E0E0E0",
                "card": "#F7F7F7"
            }
        }
        
        return styles.get(theme, styles["light"])