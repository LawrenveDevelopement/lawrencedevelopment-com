#!/usr/bin/env python3
"""Apply the one-template rebuild to the 7 hubs. Branch: template-rebuild.
Haul It All pricing section (#pricing, $135 minimum, 3% under 1-800-GOT-JUNK prices + load prices, Dec 17 2026)
lives in haul-it-all-washington-dc.html body and is preserved by this rebuild
(only #work/#services sections are stripped); menu carries Pricing -> #pricing.
LOGO RULE (Lawrence Dec 17 2026): every logo/brand mark links to its division hub
(header/footer/hero); menu Home stays -> index.html (LDC) separately."""
import re
from pathlib import Path

JOBBER = "https://clienthub.getjobber.com/hubs/9bf5d7a5-426a-4bbe-bc80-74c447fd4c07/public/requests/5087348/embedded_new"
PHONE = "tel:+12029469600"

def svc(*pairs):
    return list(pairs)

HUBS = {
 "index.html": dict(skin="ldc", name="Lawrence Development Corporation",
   logo="ldc-logo-transparent.png", home="index.html", hero=None,
   menu=[("Home","index.html"),("About Us","about.html"),
     ("HEAD","Our Companies"),
     ("General Contracting","general-contractor-washington-dc.html"),
     ("Woody’s Carpentry & Drywall","woodys-carpentry-washington-dc.html"),
     ("Modern Stairs and Handrails","modern-stairs-handrails-washington-dc.html"),
     ("Haul It All","haul-it-all-washington-dc.html"),
     ("Green Care Landscaping","green-care-landscaping-washington-dc.html"),
     ("Optimal Cleaning","optimal-cleaning-washington-dc.html"),
     ("Intelligent Investment","intelligent-investment-washington-dc.html"),
     ("HEAD","Services"),
     ("SUB:Property Turnover","property-turnover-washington-dc.html"),
     ("SUB:Home Renovations","home-renovations-washington-dc.html"),
     ("SUB:Commercial Buildouts","commercial-buildouts-washington-dc.html"),
     ("SUB:Lead-Safe Renovations","lead-safe-renovations-washington-dc.html"),
     ("SUB:Property Maintenance","property-maintenance-washington-dc.html"),
     ("Service Areas","#service-areas"),("Contact","#contact")]),
 "optimal-cleaning-washington-dc.html": dict(skin="optimal", name="Optimal Cleaning",
   logo="logo-optimal-cleaning-clean.png", home="optimal-cleaning-washington-dc.html",
   hero="optimal-cleaning-residential.jpg",
   menu=[("Home","index.html"),("HEAD","Services"),
     ("SUB:House Cleaning","house-cleaning-washington-dc.html"),
     ("SUB:Recurring Maid Service","recurring-maid-service-washington-dc.html"),
     ("SUB:Deep Cleaning","deep-cleaning-washington-dc.html"),
     ("SUB:Move-In / Move-Out Cleaning","move-in-move-out-cleaning-washington-dc.html"),
     ("SUB:Commercial Cleaning","commercial-cleaning-washington-dc.html"),
     ("SUB:Post-Construction Cleaning","post-construction-cleaning-washington-dc.html"),
     ("SUB:Airbnb Turnover Cleaning","airbnb-turnover-cleaning-washington-dc.html"),
     ("How It Works","#process"),("Service Areas","#areas"),("FAQs","#faq")]),
 "woodys-carpentry-washington-dc.html": dict(skin="woodys", name="Woody’s Carpentry & Drywall",
   logo="logo-woodys-clean.png", home="woodys-carpentry-washington-dc.html", hero="woodys-hero.png",
   menu=[("Home","index.html"),("HEAD","Services")] +
     [("SUB:"+n,u) for n,u in svc(
       ("Rough Framing","rough-framing-washington-dc.html"),
       ("Framing & Finish Carpentry","carpentry-drywall-washington-dc.html"),
       ("Carpentry & Drywall","carpentry-drywall-washington-dc.html"),
       ("Drywall & Ceilings","drywall-ceilings-washington-dc.html"),
       ("Remodeling Carpentry","remodeling-carpentry-washington-dc.html"),
       ("Carpentry Repairs","carpentry-repairs-washington-dc.html"),
       ("Trim & Finish Work","trim-finish-work-washington-dc.html"),
       ("Cabinets & Vanities","cabinets-vanities-washington-dc.html"),
       ("Custom Built-Ins","custom-built-ins-washington-dc.html"),
       ("Millwork & Fixtures","millwork-fixtures-washington-dc.html"),
       ("Doors & Hardware","doors-hardware-washington-dc.html"),
       ("Windows & Trim","windows-trim-washington-dc.html"),
       ("Decks & Porches","decks-porches-washington-dc.html"),
       ("Fences & Outdoor Structures","fences-outdoor-structures-washington-dc.html"),
       ("Floors & Subfloors","floors-subfloors-washington-dc.html"),
       ("Basement Finishing","basement-finishing-washington-dc.html"),
       ("Kitchen & Bath Remodeling","kitchen-bath-remodeling-washington-dc.html"),
       ("Commercial Buildouts","commercial-buildouts-washington-dc.html"),
       ("Commercial Interiors","commercial-interiors-washington-dc.html"),
       ("Facility Repairs","facility-repairs-washington-dc.html"),
       ("Inspection Repairs","inspection-repairs-washington-dc.html"),
       ("Punch List Closeout","punch-list-closeout-washington-dc.html"),
       ("Rot & Siding Repairs","rot-siding-repairs-washington-dc.html"),
       ("Stairs & Railings","stairs-railings-washington-dc.html"),
       ("Property Maintenance","woodys-property-maintenance-washington-dc.html"))] +
     [("About Woody’s","#about"),("FAQs","#faq")]),
 "modern-stairs-handrails-washington-dc.html": dict(skin="modern", name="Modern Stairs and Handrails",
   logo="logo-modern-stairs-clean.png", home="modern-stairs-handrails-washington-dc.html",
   hero="modern-stairs-hero.jpg",
   menu=[("Home","index.html"),("HEAD","Services")] +
     [("SUB:"+n,u) for n,u in svc(
       ("Custom Staircases","custom-staircases-washington-dc.html"),
       ("Spiral Stairs","spiral-stairs-washington-dc.html"),
       ("Open Riser Stairs","open-riser-stairs-washington-dc.html"),
       ("Hardwood Stairs","hardwood-stairs-washington-dc.html"),
       ("Basement Stairs","basement-stairs-washington-dc.html"),
       ("Porch & Deck Stairs","porch-and-deck-stairs-washington-dc.html"),
       ("Multifamily Stairs","multifamily-stairs-washington-dc.html"),
       ("Handrail Installation","handrail-installation-washington-dc.html"),
       ("Cable Railings","cable-railings-washington-dc.html"),
       ("Wood Railings","wood-railings-washington-dc.html"),
       ("Metal Balusters","metal-balusters-washington-dc.html"),
       ("Glass Guards","glass-guards-washington-dc.html"),
       ("Landing Guards","landing-guards-washington-dc.html"),
       ("Landings & Trim","landings-and-trim-washington-dc.html"),
       ("Commercial Railings","commercial-railings-washington-dc.html"),
       ("Outdoor Handrails","outdoor-handrails-washington-dc.html"),
       ("Railing Repair","railing-repair-washington-dc.html"),
       ("Stair Repair","stair-repair-washington-dc.html"),
       ("Stair Remodeling","stair-remodeling-washington-dc.html"),
       ("Stair Refinishing","stair-refinishing-washington-dc.html"),
       ("Treads & Risers","treads-and-risers-washington-dc.html"),
       ("Structural Steel Stairs","structural-steel-stairs-washington-dc.html"),
       ("Fire Escapes","fire-escapes-washington-dc.html"),
       ("Trade Installation","trade-installation-washington-dc.html"),
       ("Stairs & Handrails","stairs-handrails-washington-dc.html"))] +
     [("About","#about"),("FAQs","#faq")]),
 "haul-it-all-washington-dc.html": dict(skin="haul", name="Haul It All",
   logo="logo-haul-it-all-clean.png", home="haul-it-all-washington-dc.html", hero="haul-it-all-hero.jpg",
   menu=[("Home","index.html"),("HEAD","Services")] +
     [("SUB:"+n,u) for n,u in svc(
       ("Junk Removal","junk-removal-washington-dc.html"),
       ("Construction Debris","construction-debris-washington-dc.html"),
       ("Estate Cleanouts","estate-cleanouts-washington-dc.html"),
       ("House Cleanouts","house-cleanouts-washington-dc.html"),
       ("Furniture Removal","furniture-removal-washington-dc.html"),
       ("Appliance Pickup","appliance-pickup-washington-dc.html"),
       ("Mattress Pickup","mattress-pickup-washington-dc.html"),
       ("Yard Debris","yard-debris-washington-dc.html"),
       ("Office Cleanouts","office-cleanouts-washington-dc.html"),
       ("Storage Units","storage-units-washington-dc.html"),
       ("Rental Turnovers","rental-turnovers-washington-dc.html"),
       ("Bulk Property Pickups","bulk-property-pickups-washington-dc.html"),
       ("Garage & Basement","garage-basement-washington-dc.html"),
       ("Outdoor Project Debris","outdoor-project-debris-washington-dc.html"),
       ("Moving Leftovers","moving-leftovers-washington-dc.html"),
       ("Remodeling Leftovers","remodeling-leftovers-washington-dc.html"))] +
     [("Pricing","#pricing"),("How It Works","#about"),("FAQs","#faq")]),
 "green-care-landscaping-washington-dc.html": dict(skin="green", name="Green Care Landscaping",
   logo="logo-green-care-clean.png", home="green-care-landscaping-washington-dc.html",
   hero="green-care-hero.jpg",
   menu=[("Home","index.html"),("HEAD","Services")] +
     [("SUB:"+n,u) for n,u in svc(
       ("Lawn Mowing","lawn-mowing-washington-dc.html"),
       ("Yard Cleanup","yard-cleanup-washington-dc.html"),
       ("Mulch Installation","mulch-installation-washington-dc.html"),
       ("Commercial Grounds Care","commercial-grounds-care-washington-dc.html"),
       ("Aeration & Overseeding","aeration-overseeding-washington-dc.html"),
       ("Hedge Trimming","hedge-trimming-washington-dc.html"),
       ("Leaf Removal","leaf-removal-washington-dc.html"),
       ("Fall Cleanup","fall-cleanup-washington-dc.html"),
       ("Spring Cleanup","spring-cleanup-washington-dc.html"),
       ("Flower Beds","flower-beds-washington-dc.html"),
       ("Shrubs & Native Plants","shrubs-native-plants-washington-dc.html"),
       ("Sod Installation","sod-installation-washington-dc.html"),
       ("Landscape Design","landscape-design-washington-dc.html"),
       ("Garden Maintenance","garden-maintenance-washington-dc.html"),
       ("Container Gardens","container-gardens-washington-dc.html"),
       ("Lawn Restoration","lawn-restoration-washington-dc.html"),
       ("Apartment & HOA Landscaping","apartment-hoa-landscaping-washington-dc.html"),
       ("Rental Yard Care","rental-yard-care-washington-dc.html"))] +
     [("How It Works","#about"),("FAQs","#faq")]),
 "intelligent-investment-washington-dc.html": dict(skin="intelligent", name="Intelligent Investment Inc",
   logo=None, home="intelligent-investment-washington-dc.html", hero="intelligent-hero.webp",
   menu=[("Home","index.html"),("HEAD","Services")] +
     [("SUB:"+n,u) for n,u in svc(
       ("Lead-Safe Renovations","lead-safe-renovations-washington-dc.html"),
       ("Windows & Trim","windows-trim-washington-dc.html"),
       ("Doors & Hardware","doors-hardware-washington-dc.html"),
       ("Carpentry Repairs","carpentry-repairs-washington-dc.html"),
       ("Drywall & Ceilings","drywall-ceilings-washington-dc.html"),
       ("Rental Turnovers","rental-turnovers-washington-dc.html"),
       ("Property Maintenance","property-maintenance-washington-dc.html"),
       ("Inspection Repairs","inspection-repairs-washington-dc.html"))] +
     [("Credentials","#about"),("FAQs","#faq")]),
}

def header_html(cfg):
    if cfg["logo"]:
        brand = f'<img src="{cfg["logo"]}" alt="{cfg["name"]} logo">'
        if cfg["skin"] == "ldc":
            brand += f'<span class="t-brand-name">{cfg["name"]}</span>'
    else:
        brand = f'<span class="t-brand-name" style="color:#123d35;-webkit-text-stroke:0">{cfg["name"]}</span>'
    items = []
    for label, url in cfg["menu"]:
        if label == "HEAD":
            items.append(f'<div class="t-menu-head">{url}</div>')
        elif label.startswith("SUB:"):
            items.append(f'<div class="t-sub"><a href="{url}">{label[4:]}</a></div>')
        else:
            items.append(f'<a href="{url}">{label}</a>')
    return (f'<header class="t-header"><a class="t-brand" href="{cfg["home"]}" '
            f'aria-label="{cfg["name"]} home">{brand}</a>'
            f'<button class="t-menu-btn" aria-label="Menu" aria-expanded="false">☰</button>'
            f'<nav class="t-menu" hidden aria-label="Site menu">' + "".join(items) +
            '</nav></header>')

STICKY = (f'<div class="t-sticky"><a href="{PHONE}">Call Now</a>'
          f'<a href="{JOBBER}">Get Estimate</a></div>')

for fname, cfg in HUBS.items():
    p = Path(fname); s = p.read_text(errors="ignore")
    orig_len, orig_styles = len(s), s.count("<style")
    # 1. Strip stacked patch style blocks (small); keep the one design block.
    removed = 0
    def strip_small(m):
        global removed
        if len(m.group(1)) < 2000:
            removed += 1
            return ""
        return m.group(0)
    s = re.sub(r'<style[^>]*>(.*?)</style>', strip_small, s, flags=re.S)
    # 2. Remove existing header + all navs (replaced by unified component)
    s = re.sub(r'<header\b.*?</header>', '', s, flags=re.S)
    s = re.sub(r'<nav\b.*?</nav>', '', s, flags=re.S)
    # 3. Remove existing sticky bars / call-estimate bars
    s = re.sub(r'<div[^>]*(?:class|id)="[^"]*(?:sticky|cta-bar|mobile-cta)[^"]*"[^>]*>.*?</div>', '', s, flags=re.S)
    # 4. Services off the page body (division hubs): remove work/services sections
    if cfg["skin"] != "ldc":
        s = re.sub(r'<section[^>]*id="?work"?[^>]*>.*?</section>', '', s, flags=re.S)
        s = re.sub(r'<section[^>]*id="?services"?[^>]*>.*?</section>', '', s, flags=re.S)
    # 5. Remove redundant in-page Call/Get Estimate/Request/Explore buttons
    s = re.sub(r'<(?:a|button)\b[^>]*>\s*(?:Call Now|Get Estimate|Get a quote|Get an estimate|'
               r'Request an estimate|Explore services|Call \(202\) 946-9600)\s*(?:↗|→)?\s*</(?:a|button)>',
               '', s, flags=re.I)
    # 6. Body skin class
    if "<body" in s:
        s = re.sub(r'<body([^>]*)>', rf'<body\1 class="skin-{cfg["skin"]}">', s, count=1)
        # de-dupe class attr if body already had one
        s = re.sub(r'(<body[^>]*class="[^"]*)"([^>]*?) class="skin-[^"]*"', r'\1 skin-' + cfg["skin"] + r'"\2', s)
    else:
        s = s.replace("<main", f'<body class="skin-{cfg["skin"]}"><main', 1)
    # 7. Inject template.css after <head...> or before </title> area
    link = '<link rel="stylesheet" href="template.css?v=20261217pricesfront">'
    if "</head>" in s:
        s = s.replace("</head>", link + "</head>", 1)
    else:
        s = re.sub(r'(<title>.*?</title>)', r'\1' + link, s, count=1, flags=re.S)
    # 8. Header right after <body...>
    s = re.sub(r'(<body[^>]*>)', r'\1' + header_html(cfg), s, count=1)
    # 9. Hero image first inside .hero (text under it)
    if cfg["hero"]:
        img = f'<img class="t-hero-img" src="{cfg["hero"]}" alt="{cfg["name"]}">'
        s2 = re.sub(r'(<div[^>]*class="?hero"?[^>]*>)', r'\1' + img, s, count=1)
        if s2 == s:
            s2 = re.sub(r'(<main[^>]*>)', r'\1' + img, s, count=1)
        s = s2
    # 10. Sticky + script before </body> (or append)
    tail = STICKY + '<script src="template.js?v=20261216audit2"></script>'
    if "</body>" in s:
        s = s.replace("</body>", tail + "</body>", 1)
    else:
        s = s + tail
    p.write_text(s)
    print(f'{fname}: {orig_len}->{len(s)} bytes, style blocks {orig_styles}->{s.count("<style")} '
          f'(stripped {removed}), menu items {len(cfg["menu"])}')
print("done")
