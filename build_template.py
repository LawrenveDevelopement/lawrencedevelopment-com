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
   menu=[("Home","index.html"),("HEAD","Carpentry")] +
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
                s = s.replace('</body>', '<script src="template.js?v=20261217menufix"></script></body>', 1)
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


# --- Functionality audit fix (Lawrence Dec 17 2026: menu not working) ---
# Root cause: hub pages loaded template.js 2x (Green 3x); each copy bound a
# click handler, so one tap opened then instantly closed the menu.
# template.js now self-guards (window.__tMenuBound); this pass dedupes the
# script tags, cache-busts, and repairs dead #top/#about/#faq anchors.
# Run: python3 build_template.py --functionality-fix  (idempotent)
def apply_functionality_fix():
    import re as _re
    from pathlib import Path as _P
    changed=[]
    for p in sorted(_P(".").glob("*.html")):
        s=orig=p.read_text(errors="ignore")
        seen=[False]
        def _dedupe(m):
            if seen[0]: return ""
            seen[0]=True
            return '<script src="template.js?v=20261217menufix"></script>'
        s=_re.sub(r'<script src="template\.js[^"]*"[^>]*></script>', _dedupe, s)
        _css=[False]
        def _dcss(m):
            if _css[0]: return ""
            _css[0]=True
            return '<link rel="stylesheet" href="template.css?v=20261217woodygallery">'
        s=_re.sub(r'<link rel="stylesheet" href="template\.css[^"]*">', _dcss, s)
        for _a in ("faq","about","quote","spiral"):
            if f'href="#{_a}"' in s and f'id="{_a}"' not in s:
                s2=_re.sub(r'(<section[^>]*class="[^"]*'+_a+r'[^"]*"[^>]*?)>',
                           r'\1 id="'+_a+'">', s, count=1)
                if s2==s:
                    s2=s.replace('<main', f'<span id="{_a}"></span><main', 1)
                s=s2
        if p.name=="optimal-cleaning-washington-dc.html" and 'id="quote"' not in s:
            s=s.replace('<form id="request">','<span id="quote"></span><form id="request">',1)
        if p.name in ("haul-it-all-washington-dc.html",
                      "lawrence-grayson-executive-profile.html",
                      "modern-stairs-work-gallery-washington-dc.html") and "m.me/" not in s:
            _chat=('<a href="https://m.me/61596797514460" target="_blank" '
                        'rel="noopener" class="t-chat" aria-label="Chat with Lawrence '
                        'Development Corporation on Messenger">Chat with us</a>')
            s=s.replace('</body>',_chat+'</body>',1) if '</body>' in s else s+_chat
        if 'href="#top"' in s and 'id="top"' not in s:
            s=_re.sub(r'(<body[^>]*?)>', r'\1 id="top">', s, count=1)
        if s!=orig: p.write_text(s); changed.append(p.name)
    print(f"functionality-fix: {len(changed)} pages updated")

# --- Upsell loop (Lawrence Dec 17 2026; ChatGPT/Claude debate) --------------
# Every page offers ONE relevant next step, never a pile: (1) next service in
# the same division (menu order, wraps = constant loop), (2) the cross-division
# job that physically comes next (bundle = one visit, one estimate, one point
# of contact; NEVER a discount claim), (3) one-estimate CTA. Division-hub
# strip closes the loop. No prices except Haul's approved list (not repeated
# here), no popups/sticky upsells/dark patterns. MEN is separate: no MEN
# links/copy anywhere in this loop. Run: python3 build_template.py --upsell-loop
HUB_STRIP = [("General Contracting","general-contractor-washington-dc.html"),
  ("Woody’s Carpentry","woodys-carpentry-washington-dc.html"),
  ("Modern Stairs","modern-stairs-handrails-washington-dc.html"),
  ("Haul It All","haul-it-all-washington-dc.html"),
  ("Green Care","green-care-landscaping-washington-dc.html"),
  ("Optimal Cleaning","optimal-cleaning-washington-dc.html"),
  ("Intelligent Investment","intelligent-investment-washington-dc.html")]
# cross-division pairing: (headline, why, label, url) by division, slug overrides first
CROSS = {
 "haul": ("Cleared out? Clean it next.","An empty space is the easiest one to deep-clean — add Optimal Cleaning to the same estimate.","Move-In / Move-Out Cleaning","move-in-move-out-cleaning-washington-dc.html"),
 "green": ("Piles left behind? We haul them.","Yard work makes debris. Haul It All takes the piles so the yard stays finished.","Yard Debris Removal","yard-debris-washington-dc.html"),
 "woodys": ("Demo debris? Gone in one load.","Carpentry leaves offcuts and old material — Haul It All clears it before the finish work.","Construction Debris Removal","construction-debris-washington-dc.html"),
 "modern": ("Stairwell walls need patching?","New stairs often mean drywall and trim touch-ups — Woody’s handles both in the same visit.","Carpentry Repairs","carpentry-repairs-washington-dc.html"),
 "optimal": ("Still stuff in the way?","Cleaning goes faster once the junk is out — Haul It All clears it first.","Junk Removal","junk-removal-washington-dc.html"),
 "intelligent": ("Rebuild after lead-safe work.","Once surfaces are made safe, Woody’s puts the room back together — trim, doors, drywall.","Carpentry & Drywall","carpentry-drywall-washington-dc.html"),
 "ldc": ("One crew, every trade.","Carpentry, stairs, hauling, landscaping and cleaning under one LDC estimate.","Woody’s Carpentry & Drywall","woodys-carpentry-washington-dc.html"),
}
CROSS_OVERRIDES = [
 (("construction-debris","remodeling-leftovers"), ("Dust after the debris?","Post-construction cleaning is the last step before move-back — add it to the same estimate.","Post-Construction Cleaning","post-construction-cleaning-washington-dc.html")),
 (("yard-debris","outdoor-project"), ("Yard cleared? Keep it that way.","Green Care mowing and cleanup keep the outside finished after the haul.","Yard Cleanup","yard-cleanup-washington-dc.html")),
 (("rental-turnovers","estate-cleanouts","house-cleanouts","garage-basement","storage-units","moving-leftovers"), ("Empty unit? Clean and rent-ready.","Optimal Cleaning turns a cleared space into a showing-ready one.","Move-In / Move-Out Cleaning","move-in-move-out-cleaning-washington-dc.html")),
 (("kitchen-bath","basement-finishing"), ("Finished room, finished stairs.","Modern Stairs builds the staircase that matches the new space.","Basement Stairs","basement-stairs-washington-dc.html")),
 (("decks-porches","fences-outdoor"), ("New deck, finished yard.","Green Care cleans up and maintains the yard around the new build.","Yard Cleanup","yard-cleanup-washington-dc.html")),
 (("stairs-railings",), ("Custom stairs to match?","Modern Stairs designs and builds the staircase behind the railing.","Custom Staircases","custom-staircases-washington-dc.html")),
 (("post-construction",), ("Punch list before the clean?","Woody’s closes the last repairs so cleaning is truly the final step.","Punch List Closeout","punch-list-closeout-washington-dc.html")),
 (("airbnb","move-in-move-out"), ("Leftovers from the last tenant?","Haul It All removes furniture and junk before the next guest or tenant.","Moving Leftovers","moving-leftovers-washington-dc.html")),
 (("commercial-cleaning",), ("Grounds as clean as the lobby?","Green Care keeps entrances, beds and lots looking managed.","Commercial Grounds Care","commercial-grounds-care-washington-dc.html")),
 (("lead-safe",), ("Deep clean after lead-safe work.","A thorough cleaning finishes a lead-safe renovation properly.","Deep Cleaning","deep-cleaning-washington-dc.html")),
 (("property-turnover","vacant-property","rowhouse","home-renovations"), ("Start with the cleanout.","Haul It All empties the property so renovation can start on day one.","House Cleanouts","house-cleanouts-washington-dc.html")),
 (("commercial-buildouts",), ("Buildout done? Clean to open.","Post-construction cleaning gets the space ready for customers.","Post-Construction Cleaning","post-construction-cleaning-washington-dc.html")),
]
def _services(skin):
    cfg = DIVISIONS[skin]; out, seen = [], set()
    for label, url in cfg["menu"]:
        if label.startswith("SUB:") and url not in seen:
            seen.add(url); out.append((label[4:], url))
    return out
def _division_of(fname, s):
    if fname in HUBS: return HUBS[fname]["skin"]
    if fname in PRIMARY_DIVISION: return PRIMARY_DIVISION[fname]
    m = re.search(r'skin-([a-z]+)', s)
    if m and m.group(1) in DIVISIONS: return m.group(1)
    for skin in DIVISIONS:
        if any(u == fname for _, u in _services(skin)): return skin
    return "ldc"
def upsell_loop_html(fname, s):
    skin = _division_of(fname, s)
    svcs = _services(skin)
    urls = [u for _, u in svcs]
    if fname in urls:
        nxt = svcs[(urls.index(fname) + 1) % len(svcs)]
    else:
        nxt = svcs[0]
    cross = CROSS[skin]
    for keys, val in CROSS_OVERRIDES:
        if any(k in fname for k in keys) and val[3] != fname:
            cross = val; break
    if cross[3] == fname: cross = CROSS[skin]
    div_name = DIVISIONS[skin]["name"]
    strip = "".join(f'<a href="{u}">{n}</a>' for n, u in HUB_STRIP)
    return ('<section class="upsell-loop" data-upsell-loop aria-label="Next steps">'
      '<small>Keep it moving</small><h2>Pair it. Bundle it. One estimate.</h2>'
      '<div class="upsell-loop__grid">'
      f'<a class="upsell-card" data-upsell-from="{fname}" data-upsell-to="{nxt[1]}" href="{nxt[1]}">'
      f'<span class="upsell-card__k">Next at {div_name}</span><strong>{nxt[0]}</strong>'
      '<span>Most jobs need a second step — see the service that usually follows.</span>'
      '<em>See it →</em></a>'
      f'<a class="upsell-card" data-upsell-from="{fname}" data-upsell-to="{cross[3]}" href="{cross[3]}">'
      f'<span class="upsell-card__k">Bundle it</span><strong>{cross[0]}</strong>'
      f'<span>{cross[1]}</span><em>{cross[2]} →</em></a>'
      f'<a class="upsell-card upsell-card--cta" data-upsell-from="{fname}" data-upsell-to="estimate" '
      f'href="{JOBBER}" target="_blank" rel="noopener">'
      '<span class="upsell-card__k">One estimate</span><strong>Bundle every trade into one visit</strong>'
      '<span>One point of contact for carpentry, stairs, hauling, landscaping and cleaning.</span>'
      '<em>Get Estimate →</em></a></div>'
      f'<nav class="upsell-loop__hubs" aria-label="All LDC companies">{strip}</nav></section>')

def apply_upsell_loop():
    changed = []
    for p in sorted(Path(".").glob("*.html")):
        if p.name == "curved-stairs-washington-dc.html": continue  # redirect stub
        s = orig = p.read_text(errors="ignore")
        s = re.sub(r'<section class="upsell-loop".*?</section>', '', s, flags=re.S)
        block = upsell_loop_html(p.name, s)
        m = re.search(r'<section><small>More [^<]*services</small>', s)
        if m: s = s[:m.start()] + block + s[m.start():]
        elif '</main>' in s: s = s.replace('</main>', block + '</main>', 1)
        elif '<footer' in s: s = s.replace('<footer', block + '<footer', 1)
        else: s = s + block
        s = re.sub(r'template\.css\?v=[\w]+', 'template.css?v=20261217upsellloop', s)
        if s != orig:
            p.write_text(s); changed.append(p.name)
    print(f"upsell loop: {len(changed)} pages updated")

if __name__ == "__main__" and "--upsell-loop" in sys.argv:
    apply_upsell_loop()
    raise SystemExit

if __name__ == "__main__" and "--functionality-fix" in sys.argv:
    apply_functionality_fix(); sys.exit(0)
if __name__ == "__main__" and "--division-context" in sys.argv:
    apply_division_context()
    raise SystemExit

# Hub rebuild must NOT run for --og-logos (it rewrites hubs as a side effect)
if not (__name__ == "__main__" and "--og-logos" in sys.argv):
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
        link = '<link rel="stylesheet" href="template.css?v=20261217woodygallery">'
        if 'template.css' in s:
            pass  # already linked; never stack duplicate stylesheet links
        elif "</head>" in s:
            s = s.replace("</head>", link + "</head>", 1)
        else:
            s = re.sub(r'(<title>.*?</title>)', r'\1' + link, s, count=1, flags=re.S)
        # 8. Header right after <body...>
        s = re.sub(r'(<body[^>]*>)', r'\1' + header_html(cfg), s, count=1)
        # 9. Hero image first inside .hero (text under it)
        if cfg["hero"]:
            img = f'<img class="t-hero-img" src="{cfg["hero"]}" alt="{cfg["name"]}">'
            # Exactly one hero: collapse repeats from prior rebuilds, inject only if absent
            s = re.sub(r'(<img class="t-hero-img"[^>]*>)(?:\s*\1)+', r'\1', s)
            s2 = s if 'class="t-hero-img"' in s else re.sub(r'(<div[^>]*class="?hero"?[^>]*>)', r'\1' + img, s, count=1)
            if s2 == s:
                s2 = re.sub(r'(<main[^>]*>)', r'\1' + img, s, count=1)
            s = s2
        # 10. Sticky + script before </body> (or append)
        tail = STICKY + '<script src="template.js?v=20261217menufix"></script>'
        if "</body>" in s:
            s = s.replace("</body>", tail + "</body>", 1)
        else:
            s = s + tail
        p.write_text(s)
        print(f'{fname}: {orig_len}->{len(s)} bytes, style blocks {orig_styles}->{s.count("<style")} '
              f'(stripped {removed}), menu items {len(cfg["menu"])}')
    print("done")

# --- Green Care pricing (Lawrence approved Option B Dec 17 2026, supersedes A) -----
# Exact Option B prices from Lawrence Dec 17 2026.
GREEN_PRICES = [
 ("General Landscaping Service Minimum","$150","Applies to qualifying general landscaping jobs; scheduled mowing uses the separate schedule below"),
 ("Lawn Mowing — Tier 1","$50","Pricing depends on lawn size, condition, accessibility, service frequency and approved service-route requirements"),
 ("Lawn Mowing — Tier 2","$65","Pricing depends on lawn size, condition, accessibility, service frequency and approved service-route requirements"),
 ("Lawn Mowing — Tier 3","$95","Pricing depends on lawn size, condition, accessibility, service frequency and approved service-route requirements"),
 ("Lawn Mowing — Tier 4","$140","Pricing depends on lawn size, condition, accessibility, service frequency and approved service-route requirements"),
 ("Mulch Installation","$155 per cubic yard installed","Standard installation; bed preparation, edging, weed removal or difficult access may require a separate estimate"),
 ("Yard Cleanup","$145 per crew-hour","One crew-hour is one full assigned crew working for one hour"),
 ("Small Seasonal Cleanup","$215","Package scope confirmed in writing before work; additional work approved before it is performed"),
 ("Medium Seasonal Cleanup","$350","Package scope confirmed in writing before work; additional work approved before it is performed"),
 ("Large Seasonal Cleanup","$580","Package scope confirmed in writing before work; additional work approved before it is performed"),
 ("All other services","Request Estimate","Including sod, aeration, overseeding, planting, landscape improvements and individualized work"),
 ("Commercial, Apartment, HOA & Rental Maintenance","Request Estimate","Individually estimated by property size, frequency, staffing, access and required services"),
]
GREEN_SERVICE_FILES = {
 "lawn-mowing-washington-dc.html":1,"yard-cleanup-washington-dc.html":6,
 "mulch-installation-washington-dc.html":5,"commercial-grounds-care-washington-dc.html":11,
 "aeration-overseeding-washington-dc.html":10,"hedge-trimming-washington-dc.html":10,
 "leaf-removal-washington-dc.html":10,"fall-cleanup-washington-dc.html":7,
 "spring-cleanup-washington-dc.html":7,"flower-beds-washington-dc.html":10,
 "shrubs-native-plants-washington-dc.html":10,"sod-installation-washington-dc.html":10,
 "landscape-design-washington-dc.html":10,"garden-maintenance-washington-dc.html":10,
 "container-gardens-washington-dc.html":10,"lawn-restoration-washington-dc.html":10,
 "apartment-hoa-landscaping-washington-dc.html":11,"rental-yard-care-washington-dc.html":11,
 "green-care-pricing-washington-dc.html":0,
}
def _green_table(rows):
    trs="".join(f'<tr><th scope="row" style="color:#143c29;text-align:left;padding:10px;border-bottom:1px solid #cfe0c8">{a}</th><td style="color:#143c29;padding:10px;border-bottom:1px solid #cfe0c8"><strong>{b}</strong><br><small>{c}</small></td></tr>' for a,b,c in rows)
    return f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;background:#fff;color:#143c29"><tbody>{trs}</tbody></table></div>'
def _green_section(rows, full=False):
    note='<p style="color:#143c29"><a href="green-care-landscaping-washington-dc.html#pricing"><strong>See full Green Care price list →</strong></a></p>' if not full else ''
    return ('<section id="pricing" data-green-pricing style="padding:28px 6%;background:#eef6e6;color:#143c29">'
      '<small style="color:#245736">Green Care pricing</small><h2 style="color:#143c29">Green Care Prices</h2>'
      '<p style="color:#143c29"><strong>PROFESSIONAL CARE. BEAUTIFUL PROPERTIES.</strong> Mowing from $50 · $150 general service minimum · mulch $155 per cubic yard installed. '
      'Prices for Washington, DC, Maryland &amp; Northern Virginia. Final price confirmed before work begins.</p>'
      + _green_table(rows) + note + '</section>')
def apply_green_pricing():
    import json as _json
    files=["green-care-landscaping-washington-dc.html","landscaping-washington-dc.html","green-care-pricing-washington-dc.html"]+list(GREEN_SERVICE_FILES)
    for fname in files:
        p=Path(fname); s=orig=p.read_text(errors="ignore")
        s=re.sub(r'<section id="pricing" data-green-pricing.*?</section>','',s,flags=re.S)
        s=re.sub(r'<script type="application/ld\+json" data-green-pricing-schema>.*?</script>','',s,flags=re.S)
        s=re.sub(r'<details data-green-price-faq>.*?</details>','',s,flags=re.S)
        s=re.sub(r'<section class="wrap" id="seasonal-plans">.*?</section>','',s,flags=re.S)
        s=re.sub(r'(<img class="t-hero-img" src="green-care-hero\.jpg"[^>]*>)(?:\s*\1)+',r'\1',s)
        full = fname in ("green-care-landscaping-washington-dc.html","landscaping-washington-dc.html","green-care-pricing-washington-dc.html")
        rows = GREEN_PRICES if full else [GREEN_PRICES[0],GREEN_PRICES[GREEN_SERVICE_FILES[fname]]]
        if fname=="lawn-mowing-washington-dc.html": rows=[GREEN_PRICES[0]]+GREEN_PRICES[1:5]
        if fname in ("fall-cleanup-washington-dc.html","spring-cleanup-washington-dc.html","yard-cleanup-washington-dc.html"): rows=[GREEN_PRICES[0],GREEN_PRICES[6]]+GREEN_PRICES[7:10]
        block=_green_section(rows,full)
        # front/center: right after hero
        m=re.search(r'(<div class=hero>.*?</div>\s*)',s,flags=re.S)
        if fname=="green-care-landscaping-washington-dc.html" and m:
            s=s[:m.end()]+block+s[m.end():]
        else:
            m2=re.search(r'(<section class="hero">.*?</section>)',s,flags=re.S)
            if m2: s=s[:m2.end()]+block+s[m2.end():]
            elif '<section class="service-page">' in s: s=s.replace('<section class="service-page">',block+'<section class="service-page">',1)
            elif '</main>' in s: s=s.replace('</main>',block+'</main>',1)
        # hero See Prices button
        s=s.replace('See Prices — from $45','See Prices — from $50')
        if 'See Prices — from $50' not in s:
            btn='<a href="#pricing" style="display:inline-block;background:#d3ed91;color:#143c29;font-weight:800;padding:14px 22px;text-decoration:none;border-radius:3px">See Prices — from $50</a>'
            if '<div class=row></div>' in s: s=s.replace('<div class=row></div>',f'<div class=row>{btn}</div>',1)
            elif '<div class="actions">' in s: s=s.replace('<div class="actions">',f'<div class="actions">{btn}',1)
            elif '<div class="hero__ctas">' in s: s=s.replace('<div class="hero__ctas">',f'<div class="hero__ctas">{btn}',1)
        # menu Pricing
        if '>Pricing</a>' not in s:
            if '<a href="#about">How It Works</a>' in s: s=s.replace('<a href="#about">How It Works</a>','<a href="#pricing">Pricing</a><a href="#about">How It Works</a>',1)
            elif '<a href="#faq">FAQs</a>' in s: s=s.replace('<a href="#faq">FAQs</a>','<a href="#pricing">Pricing</a><a href="#faq">FAQs</a>',1)
        # sticky Prices
        if '>Prices</a>' not in s:
            s=re.sub(r'(<a href="tel:\+12029469600"[^>]*>Call Now</a>)',r'\1<a href="#pricing">Prices</a>',s,count=1)
        # FAQ
        faq='<details data-green-price-faq><summary>How much does Green Care charge?</summary><p>Lawn mowing tiers are $50, $65, $95 and $140 depending on lawn size, condition, accessibility, frequency and route requirements. Mulch is $155 per cubic yard installed, yard cleanup is $145 per crew-hour, seasonal cleanup packages are $215, $350 and $580, and the general landscaping service minimum is $150. Other and commercial work is Request Estimate. See the <a href="#pricing">price list</a>.</p></details>'
        if '<section id="faq">' in s:
            i=s.find('<section id="faq">'); j=s.find('</section>',i)
            if j>0: s=s[:j]+faq+s[j:]
        elif full:
            s=s.replace(block,block+'<section id="faq" style="padding:8px 6% 28px;background:#eef6e6;color:#143c29">'+faq+'</section>',1)
        # schema hub/full
        if full:
            offers=[{"@type":"Offer","name":a,"priceSpecification":{"@type":"PriceSpecification","priceCurrency":"USD","description":b}} for a,b,c in GREEN_PRICES]
            schema={"@context":"https://schema.org","@graph":[
              {"@type":"LandscapingBusiness","name":"Green Care Landscaping","url":"https://lawrencedevelopment.com/green-care-landscaping-washington-dc.html","telephone":"+1-202-946-9600","priceRange":"$50-$580","areaServed":["Washington, DC","Maryland","Northern Virginia"],"hasOfferCatalog":{"@type":"OfferCatalog","name":"Green Care Landscaping prices","itemListElement":offers}},
              {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"How much does landscaping cost in Washington, DC?","acceptedAnswer":{"@type":"Answer","text":"Lawn mowing tiers are $50, $65, $95 and $140. Mulch is $155 per cubic yard installed, yard cleanup is $145 per crew-hour, seasonal cleanups are $215, $350 and $580, and the general landscaping minimum is $150. Other and commercial work is Request Estimate."}}]}]}
            tag=f'<script type="application/ld+json" data-green-pricing-schema>{_json.dumps(schema)}</script>'
            s=s.replace('</title>','</title>'+tag,1)
        s=re.sub(r'template\.css\?v=[\w]+','template.css?v=20261217greenmaster',s)
        if s!=orig: p.write_text(s); print("green pricing",fname)
if __name__=="__main__" and "--green-pricing" in sys.argv:
    apply_green_pricing(); raise SystemExit

# --- Haul It All chat (Lawrence Dec 17 2026) ---
# Every skin-haul page: chat pill labeled Haul It All, routing to LDC Page
# Messenger (existing monitor), above sticky Call/Prices/Get Estimate.
# Run: python3 build_template.py --haul-chat (idempotent)
def apply_haul_chat():
    changed=[]
    for p in sorted(Path(".").glob("*.html")):
        s=orig=p.read_text(errors="ignore")
        m=re.search(r'<body[^>]*>',s)
        if not m or 'skin-haul' not in m.group(0): continue
        # relabel existing chat pill(s)
        def _chat(mm):
            tag=mm.group(0)
            tag=re.sub(r'aria-label="[^"]*"','aria-label="Chat with Haul It All on Messenger"',tag)
            if 'aria-label=' not in tag:
                tag=tag.replace('class="t-chat"','class="t-chat" aria-label="Chat with Haul It All on Messenger"')
            tag=tag.replace('Chat with us','Chat with Haul It All')
            return tag
        s=re.sub(r'<a[^>]*class="t-chat"[^>]*>.*?</a>',_chat,s,flags=re.S)
        if 'Chat with Haul It All' not in s:
            pill=('<a class="t-chat" id="chat-btn" href="https://m.me/61596797514460" '
                  'target="_blank" rel="noopener" aria-label="Chat with Haul It All on Messenger">Chat with Haul It All</a>')
            s=s.replace('</body>',pill+'</body>',1) if '</body>' in s else s+pill
        # hub sticky missing Prices
        if p.name=="haul-it-all-washington-dc.html" and '>Prices</a>' not in s.split('t-sticky')[-1]:
            s=s.replace('<div class="t-sticky"><a href="tel:+12029469600">Call Now</a>',
                        '<div class="t-sticky"><a href="tel:+12029469600">Call Now</a><a href="#pricing">Prices</a>',1)
        # greeting panel (Lawrence exact auto-reply, Haul pages only;
        # LDC Page global instant reply NOT changed)
        s=re.sub(r'<div data-haul-chat-panel.*?</div><script data-haul-chat>.*?</script>','',s,flags=re.S)
        panel=('<div data-haul-chat-panel hidden style="position:fixed;right:12px;bottom:calc(150px + env(safe-area-inset-bottom));z-index:9999;max-width:min(340px,calc(100vw - 24px));background:#fff;color:#181510;border-radius:18px;box-shadow:0 12px 36px rgba(0,0,0,.35);padding:18px;font-size:16px;line-height:1.45">'
          '<strong>Haul It All</strong><p style="margin:10px 0">Hi, I\'m Lawrence with Haul It All. We provide junk removal in your area using a 19-cubic-yard truck. If you send us a picture of what needs to be removed, we\'d be happy to provide an estimate. Our pricing is also available online.</p>'
          '<p style="margin:10px 0"><a href="haul-it-all-washington-dc.html#pricing" style="font-weight:800">See Haul It All pricing</a></p>'
          '<a href="https://m.me/61596797514460" target="_blank" rel="noopener" style="position:static!important;display:inline-block;background:#3a0a14;color:#fff;font-weight:800;padding:12px 18px;border-radius:40px;text-decoration:none">Send a picture on Messenger</a></div>'
          '<script data-haul-chat>document.querySelectorAll(".t-chat").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();var p=document.querySelector("[data-haul-chat-panel]");if(p)p.hidden=!p.hidden})})</script>')
        s=s.replace('</body>',panel+'</body>',1) if '</body>' in s else s+panel
        s=re.sub(r'template\.css\?v=[\w]+','template.css?v=20261217haulchat',s)
        if s!=orig: p.write_text(s); changed.append(p.name)
    print(f"haul-chat: {len(changed)} pages updated {changed}")
if __name__=="__main__" and "--haul-chat" in sys.argv:
    apply_haul_chat(); raise SystemExit

# --- Woody's chat routing (Lawrence Dec 17 2026) ---
# Woody pages chat to Woody's Carpentry & Drywall Facebook Page Messenger,
# NOT LDC generic. Verified via facebook-cli pages list/info Dec 17 2026:
# Page "Woody's Carpentry & Drywall", profile 61597386550262,
# website lawrencedevelopment.com/woodys-carpentry-washington-dc.html.
# Run: python3 build_template.py --woodys-chat (idempotent)
WOODY_MESSENGER = "https://m.me/61597386550262"
WOODY_FACEBOOK = "https://www.facebook.com/profile.php?id=61597386550262"
def apply_woodys_chat():
    changed=[]
    for p in sorted(Path(".").glob("*.html")):
        s=orig=p.read_text(errors="ignore")
        m=re.search(r'<body[^>]*>',s)
        if not m or 'skin-woodys' not in m.group(0): continue
        s=s.replace("https://m.me/61596797514460", WOODY_MESSENGER)
        s=s.replace("https://www.facebook.com/profile.php?id=61596797514460", WOODY_FACEBOOK)
        def _chat(mm):
            tag=mm.group(0)
            tag=re.sub(r'aria-label="[^"]*"',
                       'aria-label="Chat with Woody’s Carpentry &amp; Drywall on Messenger"',tag)
            if 'aria-label=' not in tag:
                tag=tag.replace('class="t-chat"',
                    'class="t-chat" aria-label="Chat with Woody’s Carpentry &amp; Drywall on Messenger"')
            return tag
        s=re.sub(r'<a[^>]*class="t-chat"[^>]*>.*?</a>',_chat,s,flags=re.S)
        if WOODY_MESSENGER not in s:
            pill=(f'<a class="t-chat" href="{WOODY_MESSENGER}" target="_blank" '
                  'rel="noopener" aria-label="Chat with Woody’s Carpentry &amp; Drywall on Messenger">Chat with us</a>')
            s=s.replace('</body>',pill+'</body>',1) if '</body>' in s else s+pill
        if s!=orig: p.write_text(s); changed.append(p.name)
    print(f"woodys-chat: {len(changed)} pages updated {changed}")
if __name__=="__main__" and "--woodys-chat" in sys.argv:
    apply_woodys_chat(); raise SystemExit

# --- Haul one hero + professional pricing cards (Lawrence Dec 17 2026) ---
# Screenshot: hub hero repeated 6x; pricing showed truck-guide cards AND the
# same 8 tiers again as a table. Fix: exactly one hero per Haul page (text
# below it), pricing = ONE card list, no duplicate table. Idempotent.
HAUL_TIERS=[("Minimum / Single Item","Minimum service","$100",5),
 ("Quarter Truck","4.75 cubic yards","$241",25),
 ("Three-Eighths Truck","7.125 cubic yards","$338",37.5),
 ("Half Truck","9.5 cubic yards","$431",50),
 ("Five-Eighths Truck","11.875 cubic yards","$513",62.5),
 ("Three-Quarter Truck","14.25 cubic yards","$587",75),
 ("Seven-Eighths Truck","16.625 cubic yards","$661",87.5),
 ("Full Truck","19 cubic yards","$732",100)]
def _haul_pricing_section():
    cards="".join(
      f'<article class="hp-card{" hp-card--full" if i==7 else ""}">'
      f'<div class="hp-fill" aria-hidden="true"><i style="width:{w}%"></i></div>'
      f'<span class="hp-card__label">{name}</span>'
      f'<span class="hp-card__cy">{cy}</span>'
      f'<span class="hp-card__price">{price}</span></article>'
      for i,(name,cy,price,w) in enumerate(HAUL_TIERS))
    return ('<section id="pricing" class="haul-pricing"><div class="hp-inner">'
      '<p class="hp-eyebrow">Load pricing · 19-cubic-yard truck</p>'
      '<h2>MORE JUNK. MORE TRUCK. BETTER VALUE.</h2>'
      '<p class="hp-lead">Professional junk removal and debris hauling throughout Washington, DC, Maryland, and Northern Virginia. '
      'Our 19-cubic-yard truck provides 18.75% more volume than a 16-cubic-yard truck — see exactly how much hauling capacity you are getting before requesting your estimate.</p>'
      '<p class="hp-min"><strong>$100 minimum</strong><span>Minimum / single-item service. Prices below are by load size.</span></p>'
      f'<div class="hp-cards">{cards}</div>'
      '<p class="hp-note">Final pricing is subject to confirmed load volume, material type, weight, and accessibility. '
      'Send photos and we will confirm load size and price before work begins.</p>'
      '<p class="hp-links"><a href="junk-removal-pricing-washington-dc.html">Full pricing &amp; truck sizes</a> · '
      '<a href="construction-debris-washington-dc.html">Construction debris removal</a> · '
      '<a href="house-cleanouts-washington-dc.html">House &amp; property cleanouts</a> · '
      '<a href="junk-removal-prince-georges-county-md.html">Prince George\'s County junk removal</a></p>'
      '</div></section>')
def apply_haul_hero_pricing():
    changed=[]
    for p in sorted(Path(".").glob("*.html")):
        s=orig=p.read_text(errors="ignore")
        m=re.search(r'<body[^>]*>',s)
        if not m or 'skin-haul' not in m.group(0): continue
        # 1. Dedupe repeated hero imgs (same tag back-to-back, any src)
        s=re.sub(r'(<img class="t-hero-img"[^>]*>)(?:\s*\1)+',r'\1',s)
        # 2. Gallery had no hero: one hero, text below it
        if p.name=="haul-it-all-work-gallery-washington-dc.html" and 't-hero-img' not in s:
            s=s.replace('<main>','<main><div class="hero"><img class="t-hero-img" src="haul-it-all-hero.jpg" alt="Haul It All junk removal in Washington DC"></div>',1)
        # 3. Pricing: replace guide+table duplicate with one card list
        if 'class="haul-pricing"' in s:
            s=re.sub(r'<section id="pricing" class="haul-pricing">.*?</section>',
                     lambda _: _haul_pricing_section(), s, count=1, flags=re.S)
        # 4. Cache-bust so phones get new card CSS
        s=re.sub(r'template\.css\?v=[\w]+','template.css?v=20261217haulhero',s)
        if s!=orig: p.write_text(s); changed.append(p.name)
    print(f"haul-hero-pricing: {len(changed)} pages updated {changed}")
if __name__=="__main__" and "--haul-hero-pricing" in sys.argv:
    apply_haul_hero_pricing(); raise SystemExit

# --- Optimal one hero + padding (Lawrence Dec 17 2026) ---
# Hub hero repeated 3x (2 t-hero-img + inline .hero:after bg, killed in
# template.css); text clipped left. Dedupe hero imgs, cache-bust. Idempotent.
def apply_optimal_hero():
    changed=[]
    for p in sorted(Path(".").glob("*.html")):
        s=orig=p.read_text(errors="ignore")
        m=re.search(r'<body[^>]*>',s)
        if not m or 'skin-optimal' not in m.group(0): continue
        s=re.sub(r'(<img class="t-hero-img"[^>]*>)(?:\s*\1)+',r'\1',s)
        s=re.sub(r'(<main>)<img class="t-hero-img"[^>]*>(<div class="hero">)',r'\1\2',s)
        s=re.sub(r'template\.css\?v=[\w]+','template.css?v=20261217optimalhero',s)
        if s!=orig: p.write_text(s); changed.append(p.name)
    print(f"optimal-hero: {len(changed)} pages updated {changed}")
if __name__=="__main__" and "--optimal-hero" in sys.argv:
    apply_optimal_hero(); raise SystemExit

# --- Green Care 75 pricing professional cards (Lawrence Dec 17 2026) ---
# Tiny 3-column tables -> readable category cards. Prices/notes unchanged,
# parsed from the live section. Run: python3 build_template.py --green-pricing-pro
def _gcl_cards_section(sec):
    intro = re.search(r'<p style="color:#143c29">(.*?)</p>', sec, flags=re.S).group(1)
    chunks = re.split(r'<h3[^>]*>([^<]+)</h3>', sec)[1:]
    cats = []
    for i in range(0, len(chunks), 2):
        rows = re.findall(r'<tr><th scope="row"[^>]*>(.*?)</th><td[^>]*><strong>(.*?)</strong></td><td[^>]*><small>(.*?)</small></td></tr>', chunks[i+1], flags=re.S)
        cats.append((chunks[i].strip(), rows))
    assert sum(len(r) for _, r in cats) == 75, [len(r) for _, r in cats]
    short = ["Mowing", "Cleanup", "Mulch & Beds", "Restoration", "Shrubs & Trees", "Improvements", "Commercial"]
    chips = "".join(f'<a href="#gcl-cat-{i+1}">{short[i]}</a>' for i in range(len(cats)))
    hl = "".join(f'<div class="gcl-hl"><span>{a}</span><strong>{b}</strong><small>{c}</small></div>' for a, b, c in [
        ("Lawn mowing", "From $50", "per visit, qualifying recurring route"),
        ("General minimum", "$150", "qualifying recurring mowing exempt"),
        ("Two-person crew", "$145", "per crew-hour"),
        ("Mulch installed", "$155", "per cubic yard · 3 CY / $465 standalone minimum")])
    body = ""
    for i, (name, rows) in enumerate(cats):
        cards = "".join(
            f'<article class="gcl-card"><div class="gcl-card-top"><h4>{a}</h4>'
            f'<p class="gcl-price">{b}</p></div><p class="gcl-note">{c}</p></article>'
            for a, b, c in rows)
        body += (f'<h3 class="gcl-cat" id="gcl-cat-{i+1}"><span>{name}</span>'
                 f'<small>{len(rows)} services</small></h3><div class="gcl-grid">{cards}</div>')
    return ('<section id="pricing" class="gcl-pricing" data-green-pricing><div class="gcl-inner">'
            '<p class="gcl-eyebrow">Green Care pricing</p>'
            '<h2>Green Care Prices — 75 Services</h2>'
            f'<p class="gcl-lead">{intro}</p>'
            f'<div class="gcl-highlights">{hl}</div>'
            f'<nav class="gcl-chips" aria-label="Price categories">{chips}</nav>'
            + body +
            '<p class="gcl-cta"><a class="gcl-call" href="tel:+12029469600">Call Now</a>'
            '<a class="gcl-est" href="https://clienthub.getjobber.com/hubs/9bf5d7a5-426a-4bbe-bc80-74c447fd4c07/public/requests/5087348/embedded_new" target="_blank" rel="noopener">Get Estimate</a></p>'
            '</div></section>')
def apply_green_pricing_pro():
    changed = []
    for fname in ("green-care-landscaping-washington-dc.html", "green-care-pricing-washington-dc.html"):
        p = Path(fname); s = orig = p.read_text(errors="ignore")
        if 'class="gcl-pricing"' not in s:
            s = re.sub(r'<section id="pricing" data-green-pricing.*?</section>',
                       lambda m: _gcl_cards_section(m.group(0)), s, count=1, flags=re.S)
        s = re.sub(r'template\.css\?v=[\w]+', 'template.css?v=20261217greenpricingpro', s)
        if s != orig: p.write_text(s); changed.append(fname)
    print(f"green-pricing-pro: {len(changed)} pages updated {changed}")
if __name__ == "__main__" and "--green-pricing-pro" in sys.argv:
    apply_green_pricing_pro(); raise SystemExit

# --- OG logo previews per division (Lawrence Dec 17 2026) ---
# Texted link preview = that division's logo (like LDC homepage), every page.
# Images: og-<skin>-logo-v1.jpg 1200x1200 logo on white. Idempotent.
OG_LOGOS = {
 "ldc": ("ldc-social-preview-v2.jpg", "Lawrence Development Corporation logo"),
 "green": ("og-green-logo-v1.jpg", "Green Care Landscaping logo"),
 "woodys": ("og-woodys-logo-v1.jpg", "Woody's Carpentry and Drywall logo"),
 "haul": ("og-haul-logo-v1.jpg", "Haul It All logo"),
 "modern": ("og-modern-logo-v1.jpg", "Modern Stairs and Handrails logo"),
 "optimal": ("og-optimal-logo-v1.jpg", "Optimal Cleaning logo"),
 "intelligent": ("og-intelligent-logo-v1.jpg", "Intelligent Investment Inc EPA Lead-Safe Certified Firm logo"),
}
def apply_og_logos():
    changed = []
    for p in sorted(Path(".").glob("*.html")):
        s = orig = p.read_text(errors="ignore")
        m = re.search(r'<body[^>]*class="[^"]*skin-([a-z]+)', s)
        skin = m.group(1) if m else ("modern" if p.name.startswith("curved-stairs") else "ldc")
        img, alt = OG_LOGOS[skin]
        url = f"https://lawrencedevelopment.com/{img}"
        tags = (f'<meta property="og:image" content="{url}">'
                f'<meta property="og:image:secure_url" content="{url}">'
                f'<meta property="og:image:type" content="image/jpeg">'
                f'<meta property="og:image:width" content="1200">'
                f'<meta property="og:image:height" content="1200">'
                f'<meta property="og:image:alt" content="{alt}">'
                f'<meta name="twitter:card" content="summary_large_image">'
                f'<meta name="twitter:image" content="{url}">')
        s = re.sub(r'<meta (?:property="og:image(?::[a-z_]+)?"|name="twitter:(?:card|image)") content="[^"]*">', '', s)
        # CRITICAL (Dec 17 RCS debug): preview fetchers (Google Messages/RCS)
        # only read the first chunk of a page. The 6 division hubs have no
        # </head> and carry 400KB-1.5MB of inline CSS/schema before <body>,
        # so tags appended before </head>/<body> sat 400KB+ deep and RCS
        # never saw og:image (homepage worked: tags at ~3KB). Move the WHOLE
        # og:/twitter: cluster to right after <meta charset> on every page,
        # and give headless pages a real <head>...</head>.
        cluster = re.findall(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+") content="[^"]*">', s)
        s = re.sub(r'<meta (?:property="og:[^"]+"|name="twitter:[^"]+") content="[^"]*">', '', s)
        block = ''.join(cluster) + tags
        if not re.search(r'<head\b', s, re.I):
            s = re.sub(r'(<html[^>]*>)', r'\1<head>', s, count=1, flags=re.I)
            s = re.sub(r'(<body\b)', r'</head>\1', s, count=1, flags=re.I)
        s = re.sub(r'(<meta charset=[^>]*>)', r'\1' + block, s, count=1, flags=re.I)
        if s != orig:
            p.write_text(s); changed.append(p.name)
    print(f"og-logos: {len(changed)} pages updated")
if __name__ == "__main__" and "--og-logos" in sys.argv:
    apply_og_logos(); raise SystemExit
