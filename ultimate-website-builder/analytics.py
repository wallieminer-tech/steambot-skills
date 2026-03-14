#!/usr/bin/env python3
"""
Ultimate Website Builder - Analytics Module
Integration with analytics platforms
"""

import json
from typing import Dict, List, Optional

class Analytics:
    """Analytics integration"""
    
    @staticmethod
    def google_analytics(tracking_id: str) -> str:
        """Generate Google Analytics 4 code"""
        return f"""<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id={tracking_id}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{tracking_id}');
</script>"""
    
    @staticmethod
    def plausible(domain: str) -> str:
        """Generate Plausible Analytics code"""
        return f"""<!-- Plausible Analytics -->
<script defer data-domain="{domain}" src="https://plausible.io/js/script.js"></script>"""
    
    @staticmethod
    def fathom(site_id: str) -> str:
        """Generate Fathom Analytics code"""
        return f"""<!-- Fathom Analytics -->
<script src="https://cdn.usefathom.com/script.js" data-site="{site_id}" defer></script>"""
    
    @staticmethod
    def umami(website_id: str, src: str) -> str:
        """Generate Umami Analytics code"""
        return f"""<!-- Umami Analytics -->
<script async defer data-website-id="{website_id}" src="{src}"></script>"""
    
    @staticmethod
    def mixpanel(token: str) -> str:
        """Generate Mixpanel Analytics code"""
        return f"""<!-- Mixpanel Analytics -->
<script type="text/javascript">
  (function(c,a){{if(!a.__SV){{var b,t;try{{b=window.mixpanel;a}}catch(d){{b.window.mixpanel=a}}b.__SV=1.2;c=b;c._=[["set_config",{api_host:"https://api-eu.mixpanel.com"}}]];c._.push(["init","{token}",{{}}]);c._push(["track","$pageview"]);}}(window.mixpanel||[]));
</script>"""
    
    @staticmethod
    def custom_events(events: List[Dict]) -> str:
        """Generate custom event tracking"""
        event_code = []
        for event in events:
            event_code.append(f"""// Track {event['name']}
document.addEventListener('{event['trigger']}', function() {{
  gtag('event', '{event['name']}', {{
    '{event['category']}': '{event['label']}'
  }});
}});""")
        
        return "\n".join(event_code)
    
    @staticmethod
    def conversion_tracking(conversions: List[Dict]) -> str:
        """Generate conversion tracking code"""
        conversion_code = []
        for conv in conversions:
            conversion_code.append(f"""// {conv['name']} conversion
function track{conv['name'].replace(' ', '')}() {{
  gtag('event', 'conversion', {{
    'send_to': '{conv['id']}',
    'value': {conv.get('value', 1)},
    'currency': '{conv.get('currency', 'USD')}'
  }});
}}""")
        
        return "\n".join(conversion_code)