#!/usr/bin/env python3
"""Apply the one-template rebuild to the 7 hubs. Branch: template-rebuild.
Haul It All pricing section (#pricing, $135 minimum, 3% under 1-800-GOT-JUNK prices + load prices, Dec 17 2026)
lives in haul-it-all-washington-dc.html body and is preserved by this rebuild
(only #work/#services sections are stripped); menu carries Pricing -> #pricing.
LOGO RULE (Lawrence Dec 17 2026): every logo/brand mark links to its division hub
(header/footer/hero); menu Home stays -> index.html (LDC) separately.
DIVISION MENU RULE (Lawrence Dec 17 2026, video): every Woody's page keeps the
Woody's logo/header/menu (25 services); Home is the only LDC exit. Same for all
divisions. Shared service URLs keep their primary division statically (SEO) and
swap header/menu/skin to the referring division via ?via=<division>, added by
division-context.js on click from a division page. Run:
  python3 build_template.py --division-context   (idempotent)"""
import re
from pathlib import Path

JOBBER = "https://clienthub.getjobber.com/hubs/9bf5d7a5-426a-4bbe-bc80-74c447fd4c07/public/requests/5087348/embedded_new"
PHONE = "tel:+12029469600"

def svc(*pairs):
    return list(pairs)

# Green Care scope heroes (Lawrence Dec 17 2026): each service page hero is
# green-heroes/<slug>.jpg (AI illustrative, photorealistic, not completed jobs).
GREEN_HEROES = {s: f"green-heroes/{s}.jpg" for s in (
 "lawn-mowing","yard-cleanup","mulch-installation","commercial-grounds-care",
 "aeration-overseeding","hedge-trimming","leaf-removal","fall-cleanup",
 "spring-cleanup","flower-beds","shrubs-native-plants","sod-installation",
 "landscape-design","garden-maintenance","container-gardens",
 "lawn-restoration","apartment-hoa-landscaping","rental-yard-care")}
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
   menu=[("Home","index.html"),("Our Work — Photos & Videos","modern-stairs-work-gallery-washington-dc.html"),("HEAD","Services")] +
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
   menu=[("Home","index.html"),("Our Work — Photos & Videos","haul-it-all-work-gallery-washington-dc.html"),("HEAD","Services")] +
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
     [("How It Works","#about"),("Pricing","#pricing"),("FAQs","#faq")]),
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
        brand = f'<span class="t-brand-name">{cfg["name"]}</span>'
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

# --- Division menu rule (Lawrence Dec 17 2026) -------------------------------
import json, sys
LDC_SERVICES = dict(skin="ldc", name="Lawrence Development Corporation",
  logo="ldc-logo-transparent.png", home="general-contractor-washington-dc.html", hero=None,
  menu=[("Home","index.html"),("HEAD","Services")] +
    [("SUB:"+n,u) for n,u in svc(
      ("General Contracting","general-contractor-washington-dc.html"),
      ("Home Renovations","home-renovations-washington-dc.html"),
      ("Commercial Buildouts","commercial-buildouts-washington-dc.html"),
      ("Rowhouse Renovations","rowhouse-renovations-washington-dc.html"),
      ("Vacant-Property Rehabilitation","vacant-property-rehab-washington-dc.html"),
      ("Property Turnover","property-turnover-washington-dc.html"),
      ("Rental Turnovers","rental-turnovers-washington-dc.html"),
      ("Property Maintenance","property-maintenance-washington-dc.html"),
      ("Inspection Repairs","inspection-repairs-washington-dc.html"),
      ("Punch-List Closeout","punch-list-closeout-washington-dc.html"),
      ("Lead-Safe Renovations","lead-safe-renovations-washington-dc.html"))] +
    [("How the Work Gets Done","general-contractor-washington-dc.html"),
     ("Service Areas","general-contractor-washington-dc.html"),
     ("FAQs","general-contractor-washington-dc.html"),("Contact","index.html")])
DIVISIONS = {cfg["skin"]: cfg for cfg in HUBS.values()}
DIVISIONS["ldc"] = LDC_SERVICES  # service-page LDC menu, not the index menu
# Pages whose static header was LDC but whose own branding/menu owner is a
# division (eyebrow/title or sole menu owner): give them that division header.
PRIMARY_DIVISION = {
  "carpentry-drywall-washington-dc.html": "woodys",
  "basement-finishing-washington-dc.html": "woodys",
  "facility-repairs-washington-dc.html": "woodys",
  "kitchen-bath-remodeling-washington-dc.html": "woodys",
  "junk-removal-washington-dc.html": "haul",
  "landscaping-washington-dc.html": "green",
  "lead-safe-renovations-washington-dc.html": "intelligent",
  "stairs-handrails-washington-dc.html": "modern",
}
# One URL listed by more than one division menu: header follows ?via=.
SHARED_PAGES = {
  "commercial-buildouts-washington-dc.html": ["ldc","woodys"],
  "inspection-repairs-washington-dc.html": ["ldc","woodys","intelligent"],
  "punch-list-closeout-washington-dc.html": ["ldc","woodys"],
  "lead-safe-renovations-washington-dc.html": ["intelligent","ldc"],
  "property-maintenance-washington-dc.html": ["ldc","intelligent"],
  "rental-turnovers-washington-dc.html": ["haul","intelligent","ldc"],
  "windows-trim-washington-dc.html": ["woodys","intelligent"],
  "doors-hardware-washington-dc.html": ["woodys","intelligent"],
  "carpentry-repairs-washington-dc.html": ["woodys","intelligent"],
  "drywall-ceilings-washington-dc.html": ["woodys","intelligent"],
}
CTX_VER = "20261217divisionmenu"

def division_context_js():
    headers = {skin: header_html(cfg) for skin, cfg in DIVISIONS.items()}
    return ("// Division menu rule (Lawrence Dec 17 2026): a division's pages keep\n"
      "// that division's logo/header/menu; Home -> index.html (LDC) is the exit.\n"
      "// Shared service URLs swap to the referring division (?via=). Generated\n"
      "// by build_template.py --division-context; do not hand-edit menus here.\n"
      "(function(){\nvar HEADERS=" + json.dumps(headers) + ";\n"
      "var SHARED=" + json.dumps(SHARED_PAGES) + ";\n"
      "var page=location.pathname.split('/').pop()||'index.html';\n"
      "function skin(){var m=document.body.className.match(/skin-([a-z]+)/);return m?m[1]:null;}\n"
      "var cur=skin()||(document.querySelector('header img[src*=\\'ldc-logo\\']')?'ldc':null);\n"
      "try{\n"
      " if(SHARED[page]){\n"
      "  var via=new URLSearchParams(location.search).get('via');\n"
      "  if(!via||SHARED[page].indexOf(via)<0)via=sessionStorage.getItem('division');\n"
      "  if(via&&SHARED[page].indexOf(via)>=0){\n"
      "   sessionStorage.setItem('division',via);\n"
      "   if(via!==cur){var h=document.querySelector('header');\n"
      "    if(h){h.outerHTML=HEADERS[via];}\n"
      "    document.body.className=document.body.className.replace(/skin-[a-z]+/,'skin-'+via);\n"
      "    if(!/skin-/.test(document.body.className))document.body.classList.add('skin-'+via);\n"
      "    cur=via;}\n"
      "  }\n"
      " }else if(cur){sessionStorage.setItem('division',cur);}\n"
      "}catch(e){}\n"
      "document.addEventListener('click',function(e){\n"
      " var a=e.target.closest&&e.target.closest('a[href]');if(!a||!cur)return;\n"
      " var u;try{u=new URL(a.getAttribute('href'),location.href);}catch(err){return;}\n"
      " if(u.origin!==location.origin)return;\n"
      " var target=u.pathname.split('/').pop();\n"
      " if(SHARED[target]&&SHARED[target].indexOf(cur)>=0&&!u.searchParams.get('via')){\n"
      "  u.searchParams.set('via',cur);a.href=u.pathname+u.search+u.hash;}\n"
      "},true);\n})();\n")

def apply_division_context():
    Path("division-context.js").write_text(division_context_js())
    tag = f'<script src="division-context.js?v={CTX_VER}"></script>'
    changed = []
    for p in sorted(Path(".").glob("*.html")):
        s = orig = p.read_text(errors="ignore")
        if p.name in PRIMARY_DIVISION:
            cfg = DIVISIONS[PRIMARY_DIVISION[p.name]]
            s = re.sub(r'<header\b.*?</header>', lambda m: header_html(cfg), s, count=1, flags=re.S)
            s = re.sub(r'(<body[^>]*class=")([^"]*)"',
                       lambda m: m.group(1) + re.sub(r'skin-[a-z]+\s*', '', m.group(2)).strip()
                                 + f' skin-{cfg["skin"]}"', s, count=1)
            if 'template.js' not in s:
                s = s.replace('</body>', '<script src="template.js?v=20261216audit2"></script></body>', 1)
        if p.name == "carpentry-drywall-washington-dc.html":
            # Hero presentation matches other Woody's service pages (Lawrence
            # Dec 17 screenshot): full-width heroimg first, eyebrow, H1, lead,
            # CTA; no big body logo, no inset rounded image below the text.
            s = re.sub(r'<section class="page-head service-page__head">.*?</section>',
              '<section class="hero"><img class="heroimg" src="woodys-heroes/carpentry-drywall.jpg" '
              'alt="Woody’s Carpentry and Drywall framing, finish carpentry and drywall in Washington DC">'
              '<small>Woody’s Carpentry &amp; Drywall · Since 2001</small>'
              '<h1>Carpentry and Drywall Contractor in Washington, DC</h1>'
              '<p>Woody’s Carpentry &amp; Drywall is LDC’s carpentry crew for residential and commercial '
              'carpentry in Washington, D.C. and the metro area. The crew handles framing, drywall, '
              'finish work, doors, windows, decks, painting and repair work for homeowners, landlords, '
              'property managers and general contractors.</p>'
              '<div class="actions"><a class="cta" href="' + JOBBER + '?source=woodys_website" '
              'target="_blank" rel="noopener">Get Estimate →</a></div></section>',
              s, count=1, flags=re.S)
        # context script on every page, before template.js so the swapped
        # header is what template.js binds the hamburger to
        s = re.sub(r'<script src="division-context\.js[^"]*"></script>', '', s)
        if 'template.js' in s:
            s = re.sub(r'(<script src="template\.js[^>]*></script>)', tag + r'\1', s, count=1)
        elif '</body>' in s:
            s = s.replace('</body>', tag + '</body>', 1)
        if s != orig:
            p.write_text(s); changed.append(p.name)
    print(f"division-context.js written; {len(changed)} pages updated")
    for c in changed: print(" ", c)

if __name__ == "__main__" and "--division-context" in sys.argv:
    apply_division_context()
    raise SystemExit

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
