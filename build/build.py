"""Static site generator for the Hassle-Free Services preview site.

python3 build/build.py          -> writes the multi-page site into the site root
Pages share one header, footer, stylesheet and script.
"""
import json, os, html
from data import *
from icons import icon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esc = html.escape

NAV = [("services.html", "Services"), ("package-hub.html", "Package Hub"), ("about.html", "About"), ("index.html#faq", "FAQ")]
LEGAL = [("privacy.html", "Privacy Policy"), ("terms.html", "Terms of Service"), ("membership-terms.html", "Membership Terms"),
         ("cancel.html", "Cancel Membership"), ("accessibility.html", "Accessibility")]

def money(n): return f"${n:,}"

def business_ld():
    return {
      "@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "/#business",
      "name": NAME, "slogan": SLOGAN, "url": SITE + "/", "logo": SITE + "/assets/img/logo.png",
      "image": SITE + "/assets/img/package-delivery-door-1200.webp",
      "email": EMAIL, "telephone": PHONE_E164, "priceRange": "$$",
      "areaServed": {"@type": "State", "name": "New York"},
      "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "18:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"}],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Errand, delivery and cleaning services", "itemListElement": [
        {"@type": "Offer", "price": str(s["price"]), "priceCurrency": "USD",
         "itemOffered": {"@type": "Service", "name": s["name"], "description": s["blurb"]}} for s in SERVICES] + [
        {"@type": "Offer", "price": str(p["price"]), "priceCurrency": "USD",
         "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(p["price"]), "priceCurrency": "USD", "unitText": "MONTH"},
         "itemOffered": {"@type": "Service", "name": "Package Hub: " + p["name"], "description": p["limit"]}} for p in PLANS]}
    }

def page(slug, title, desc, body, ld=None, h_current=None):
    canon = SITE + "/" + ("" if slug == "index.html" else slug)
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == slug else ""}>{t}</a>' for h, t in NAV)
    lds = [business_ld()] + (ld or [])
    ldtags = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    hours = "".join(f"<dt>{d}</dt><dd>{t}</dd>" for d, t in HOURS)
    legal = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in LEGAL)
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#13332E">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/package-delivery-door-1200.webp">
<meta property="og:image:alt" content="A Hassle-Free Services team member delivering a package to a front door">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="preload" href="assets/fonts/plus-jakarta-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script>if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("motion")</script>
{ldtags}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="top">
 <div class="wrap">
  <a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/img/logo-mark.webp" alt="" width="56" height="56"><span class="brand-txt"><span class="brand-name">{NAME}</span><span class="brand-tag">{SLOGAN}</span></span></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">{icon("menu", "ic")}Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">{nav}
   <a class="tel" href="tel:{PHONE_E164}" aria-label="Call {PHONE}">{icon("phone", "ic")}<span>{PHONE}</span></a>
   <a class="btn btn-main" href="book.html">Book a service</a>
  </nav>
 </div>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
 <div class="wrap">
  <div>
   <div class="logo-box"><img src="assets/img/logo.webp" alt="{NAME} logo" width="78" height="44" loading="lazy"></div>
   <p>{SLOGAN}</p>
   <p>Errands, deliveries, cleaning and non-medical companionship in New York.</p>
  </div>
  <div>
   <h2>Contact</h2>
   <ul>
    <li><a href="tel:{PHONE_E164}">{PHONE}</a></li>
    <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    <li><a href="book.html">Book a service</a></li>
   </ul>
  </div>
  <div>
   <h2>Hours</h2>
   <dl class="hours">{hours}</dl>
  </div>
  <div>
   <h2>Policies</h2>
   <ul>{legal}</ul>
  </div>
 </div>
 <div class="wrap legal">
  <span>&copy; 2026 {NAME}. All rights reserved.</span>
  <span>Non-medical services only. In an emergency, call 911.</span>
 </div>
</footer>
<script src="assets/site.js" defer></script>
<script src="assets/chat.js" defer></script>
</body>
</html>
'''

OUT = os.path.join(ROOT, "preview-src") if PREVIEW else ROOT
os.makedirs(OUT, exist_ok=True)
def write(slug, content):
    with open(os.path.join(OUT, slug), "w") as f: f.write(content)

# ---------- shared blocks ----------
def service_card(s, cta=True, compact=False):
    inc = "" if compact else "".join(f"<li>{esc(i)}</li>" for i in s["includes"])
    return f'''<article class="card" id="{s["id"]}">
 <div class="ico">{icon(s["icon"], "", 24)}</div>
 <h3>{esc(s["name"])}</h3>
 <div class="price">{money(s["price"])} <small>{esc(s["minimum"].lower())}</small></div>
 <div class="meta">{"Then " if s["id"]!="hair" else ""}{esc(s["extra"])}{tbc("q3") if s["id"]=="office-cleaning" else ""}{tbc("q21") if s["id"]=="hair" else ""}</div>
 <p class="meta" style="margin-top:6px">{esc(s["blurb"])}</p>
 {'<ul>'+inc+'</ul>' if inc else ''}
 <p class="note" style="margin-top:8px">{esc(s["note"])}{tbc("q1") if s["id"]=="hair" else ""}</p>
 {'<a class="btn btn-ghost" href="book.html">Book this</a>' if cta else ''}
</article>'''

def checkbox(cid, label, required=False, err="Please tick this box to continue."):
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ""
    return (f'<div class="check"><input type="checkbox" id="{cid}" name="{cid}"{" required" if required else ""}>'
            f'<label for="{cid}">{label}{star}</label>' + (f'<span class="err" id="{cid}-err">{err}</span>' if required else "") + '</div>')

def field(fid, label, typ="text", required=True, auto=None, help=None, extra=""):
    star = ' <span class="req" aria-hidden="true">*</span>' if required else ' <span class="help">(optional)</span>'
    ac = f' autocomplete="{auto}"' if auto else ""
    hp = f'<span class="help" id="{fid}-help">{help}</span>' if help else ""
    desc = f' aria-describedby="{fid}-help"' if help else ""
    if typ == "textarea":
        ctl = f'<textarea id="{fid}" name="{fid}"{" required" if required else ""}{desc}{extra}></textarea>'
    else:
        ctl = f'<input type="{typ}" id="{fid}" name="{fid}"{ac}{" required" if required else ""}{desc}{extra}>'
    return f'<div class="field"><label for="{fid}">{label}{star}</label>{ctl}{hp}<span class="err" id="{fid}-err">Please fill this in.</span></div>'

def service_select(fid="service", required=True):
    opts = "".join(f'<option value="{s["id"]}">{esc(s["name"])} (from {money(s["price"])})</option>' for s in SERVICES)
    opts += '<option value="package-hub">Package Hub membership question</option><option value="other">Something else</option>'
    return (f'<div class="field"><label for="{fid}">Service <span class="req" aria-hidden="true">*</span></label>'
            f'<select id="{fid}" name="{fid}" required><option value="">Choose a service</option>{opts}</select>'
            f'<span class="err" id="{fid}-err">Please choose a service.</span></div>')

SMS_CONSENT = (f"Text me about my bookings and deliveries at the number above. Message frequency varies. Message and data rates may apply. "
               f"Reply STOP to opt out, HELP for help. Consent is not a condition of purchase. See our <a href=\"privacy.html#sms\">Privacy Policy</a>.")

def ok_box(fid, msg):
    return f'<div class="ok" id="{fid}-ok" role="status" aria-live="polite" tabindex="-1">{msg}</div>'

PREVIEW_MSG = "Thank you! This is a preview of the new website, so nothing was sent or charged. When the site goes live, this form goes straight to Hassle-Free Services."

# ---------- HOME ----------
def home():
    cards = "".join(service_card(s, compact=True) for s in SERVICES)
    plans = "".join(f'<div class="plan" style="cursor:default"><h3>{p["name"]}</h3><div class="price">{money(p["price"])}<small> /month</small></div><p class="meta">{esc(p["limit"])}</p></div>' for p in PLANS)
    faqs = [
     ("What does it cost?", f"Every service has a posted starting price, from {money(35)} for a package pickup to {money(350)} for after-hours commercial cleaning. Anything we buy for you, such as groceries or prescriptions, is billed separately at cost, with the receipt. We confirm the total with you before any work starts."),
     ("Where do you work?", "We serve clients in New York. Share your address when you request a booking and we'll confirm that we can reach you before anything is scheduled."),
     ("How do I pay?", "Nothing is charged when you request a booking. Once we confirm the details, we send you a secure payment link. Package Hub memberships are paid monthly by card."),
     ("Can I cancel or reschedule a booking?", "Yes. Please give at least 24 hours' notice. Cancellations with less notice may carry a cancellation fee, and if a team member has already arrived or started, part or all of the service fee may apply."),
     ("Do you provide medical or personal care?", "No. Our senior companion and pharmacy services are non-medical. We don't bathe, dress, lift, feed or give medication. For that kind of care, please contact a licensed home care agency. In an emergency, call 911."),
     ("How does the Package Hub membership renew?", "It renews automatically every month at your plan's price until you cancel. You can cancel online at any time on our Cancel Membership page, by email or by phone, and you won't be charged again."),
     ("Will you text me?", "Only if you tick the box to agree to texts. You can reply STOP at any time to opt out."),
    ]
    FQ = {"Where do you work?": "q17", "How do I pay?": "q18", "Can I cancel or reschedule a booking?": "q9", "Will you text me?": "q19"}
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}{tbc(FQ[q]) if q in FQ else ''}</p></details>" for q, a in faqs)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    body = f'''
<section class="hero">
 <div class="wrap hero-in">
 <div class="hero-text">
   <p class="kicker">{icon("check","ic")}Errands · Packages · Cleaning · Companion care</p>
   <h1>Errands, packages and cleaning, handled for you.</h1>
   <p class="lead">Pharmacy pickups, grocery runs, laundry, home and office cleaning, and friendly non-medical company for older adults. Prices are posted up front and every job is confirmed in writing.</p>
   <div class="btns"><a class="btn btn-main btn-lg" href="book.html">Book a service {icon("arrow","",20)}</a><a class="btn btn-ghost btn-lg" href="services.html">See all prices</a></div>
   <ul class="proof">
    <li>{icon("check","ic ic-ok")}Prices posted before you book, no surprises</li>
    <li>{icon("doc","ic ic-ok")}A written service agreement for every client</li>
    <li>{icon("receipt","ic ic-ok")}Receipts for everything we buy on your behalf</li>
    <li>{icon("clock","ic ic-ok")}Open six days a week</li>
   </ul>
 </div>
 <div class="hero-media">
  <div class="stack">
   <img class="p1" src="assets/img/package-delivery-door-1200.webp" srcset="assets/img/package-delivery-door-640.webp 640w, assets/img/package-delivery-door-1200.webp 1200w" sizes="(max-width:900px) 90vw, 45vw" width="1024" height="1024" alt="A Hassle-Free Services team member at a front door, holding a package for delivery" fetchpriority="high">
   <img class="p2" src="assets/img/grocery-640.webp" width="640" height="640" alt="A team member holding a paper bag of fresh groceries" loading="lazy">
   <div class="tagp t2 float">{icon("pill","ic")}<span><small>Pharmacy pickup</small><b>from $45</b></span></div>
   <div class="tagp t1 float d2">{icon("package","ic")}<span><small>Package Hub</small><b>from $10/mo</b></span></div>
   <div class="tagp t3 float d3">{icon("home","ic")}<span><small>House cleaning</small><b>from {money(SERVICES[5]["price"])}</b></span></div>
  </div>
 </div>
 </div>
</section>

<section class="strip" aria-label="Hours and contact">
 <div class="wrap">
  <div>{icon("clock","ic")}<p style="margin:0">Mon to Fri<span>8:00 AM to 6:00 PM</span></p></div>
  <div>{icon("calendar","ic")}<p style="margin:0">Saturday<span>10:00 AM to 6:00 PM</span></p></div>
  <div>{icon("phone","ic")}<p style="margin:0"><a href="tel:{PHONE_E164}" >{PHONE}</a><span>Call or text to ask{tbc("q19")}</span></p></div>
  <div>{icon("mail","ic")}<p style="margin:0"><a href="mailto:{EMAIL}" style="overflow-wrap:anywhere">{EMAIL}</a><span>We reply within one business day{tbc("q12")}</span></p></div>
 </div>
</section>

<section class="band soft" id="prices">
 <div class="wrap">
  <h2>What we handle, and what it costs</h2>
  <p class="lead">These are our service fees. Groceries, prescriptions, postage and laundromat charges are billed separately, at cost, with the receipt.{tbc("q2")}</p>
  <div class="grid">{cards}</div>
  <p style="margin-top:20px"><a href="services.html">Compare every service and what it includes</a></p>
 </div>
</section>

<section class="band">
 <div class="wrap">
  <h2>How booking works</h2>
  <div class="steps">
   <div class="step"><h3>{icon("calendar","ic")}Request</h3><p>Tell us what you need and when, online or by phone. Nothing is charged yet.</p></div>
   <div class="step"><h3>{icon("phone","ic")}We confirm</h3><p>We check availability, call you to go over the details and send your written service agreement.</p></div>
   <div class="step"><h3>{icon("receipt","ic")}Done, with receipts</h3><p>You pay through a secure link. Anything we buy for you comes with its receipt and your change.</p></div>
  </div>
 </div>
</section>

<section class="band dark" id="hub-plans">
 <div class="wrap">
  <h2>Never miss a delivery again</h2>
  <p class="lead">Have packages sent to the Package Hub. We sign for them, let you know when they arrive and keep them safe until you pick them up.</p>
  <div class="plans" style="margin-top:22px">{plans}</div>
  <div class="callout">Memberships renew automatically every month until you cancel. You can <a href="cancel.html">cancel online</a> at any time, and you won't be charged again.</div>
  <div class="btns"><a class="btn btn-lime" href="package-hub.html">Join the Package Hub</a></div>
 </div>
</section>

<section class="band">
 <div class="wrap split">
  <img src="assets/img/package-handoff-1200.webp" srcset="assets/img/package-handoff-640.webp 640w, assets/img/package-handoff-1200.webp 1200w" sizes="(max-width:820px) 90vw, 560px" width="1200" height="675" alt="A team member handing a package to a client" loading="lazy">
  <div>
   <h2>Kind, reliable help for older adults</h2>
   <p>Our Senior Errand & Companion service gives families peace of mind: a friendly visit, a trip to the store or pharmacy, help with the post office, or simply good company. {money(100)} includes up to two hours.</p>
   <div class="callout"><strong>Non-medical only.</strong> We don't provide hands-on personal or medical care, such as bathing, dressing, toileting, lifting, feeding or giving medication. For that care, please contact a licensed home care agency.</div>
   <a class="btn btn-main" href="book.html">Book a visit</a>
  </div>
 </div>
</section>

<section class="band soft" id="faq">
 <div class="wrap" style="max-width:900px">
  <h2>Questions people ask</h2>
  {faq_html}
 </div>
</section>

<section class="band" id="contact">
 <div class="wrap split" style="align-items:start">
  <div>
   <h2>Ready to get your time back?</h2>
   <p class="lead">Send a quick message and we'll get back to you within one business day. To book a specific date, use the <a href="book.html">booking form</a>.</p>
   <dl class="hours" style="margin-top:18px">{"".join(f"<dt>{d}</dt><dd>{t}</dd>" for d,t in HOURS)}</dl>
  </div>
  <form class="form" id="contact-form" novalidate data-form>
   <div class="row2">{field("c-name","Full name",auto="name")}{field("c-email","Email","email",auto="email")}</div>
   <div class="row2">{field("c-phone","Phone","tel",auto="tel")}{service_select("c-service")}</div>
   {field("c-msg","How can we help?","textarea")}
   {checkbox("c-sms", SMS_CONSENT)}
   <p class="help">By sending this form, you agree that we may use your details to answer you, as described in our <a href="privacy.html">Privacy Policy</a>.</p>
   <button class="btn btn-main" type="submit">Send message</button>
   {ok_box("contact-form", PREVIEW_MSG)}
  </form>
 </div>
</section>'''
    write("index.html", page("index.html", "Errand, Package & Cleaning Services in New York | Hassle-Free Services",
        "Errands, package receiving, pharmacy pickup, groceries, laundry, home and office cleaning, and non-medical senior companionship in New York. Prices posted up front.",
        body, [faq_ld]))

# ---------- SERVICES ----------
def services():
    cards = "".join(service_card(s) for s in SERVICES)
    rows = "".join(f'<tr><td data-l="Service">{esc(s["name"])}</td><td class="n" data-l="Starts at">{money(s["price"])}</td><td data-l="Includes">{esc(s["minimum"])}</td><td data-l="Extra time">{esc(s["extra"])}</td></tr>' for s in SERVICES)
    body = f'''
<section class="band">
 <div class="wrap">
  <h1>Services and prices</h1>
  <p class="lead">Every price on this page is our service fee. Anything we buy for you is billed separately at cost, with the receipt, and we confirm your total before any work starts.</p>
  <div class="scroll" style="margin-top:24px" tabindex="0" role="region" aria-label="Price table"><table class="stack">
   <thead><tr><th>Service</th><th class="n">Starts at</th><th>Includes</th><th>Extra time{tbc("q2")}</th></tr></thead>
   <tbody>{rows}</tbody></table></div>
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <h2>What each service includes</h2>
  <div class="grid services-grid">{cards}</div>
 </div>
</section>
<section class="band">
 <div class="wrap split" style="align-items:start">
  <div>
   <h2>Good to know</h2>
   <ul class="proof">
    <li>{icon("doc","ic ic-ok")}Every client signs our Client Service Agreement, which explains exactly what we do and don't do.</li>
    <li>{icon("receipt","ic ic-ok")}We never use your bank card, PIN or online banking passwords. You pay through our secure payment link.</li>
    <li>{icon("shield","ic ic-ok")}Keys and door codes are used only for your booking and never shared.</li>
    <li>{icon("calendar","ic ic-ok")}Please give 24 hours' notice to cancel or reschedule.</li>
   </ul>
  </div>
  <img src="assets/img/cleaning-1200.webp" srcset="assets/img/cleaning-640.webp 640w, assets/img/cleaning-1200.webp 1200w" sizes="(max-width:820px) 90vw, 560px" width="1024" height="1024" alt="A cleaner in blue overalls mopping a bright living room floor" loading="lazy">
 </div>
</section>
<section class="band dark">
 <div class="wrap">
  <h2>Tell us what you need</h2>
  <p class="lead">Request a booking online in about two minutes. Nothing is charged until we confirm.</p>
  <div class="btns"><a class="btn btn-lime" href="book.html">Book a service</a><a class="btn btn-ghost" style="border-color:#fff;color:#fff" href="tel:{PHONE_E164}">Call {PHONE}</a></div>
 </div>
</section>'''
    write("services.html", page("services.html", "Errand & Cleaning Services and Prices | Hassle-Free Services",
        "Posted prices for senior companion visits, pharmacy pickup and delivery, package pickup, grocery shopping, laundry, and home and commercial cleaning in New York.", body))

# ---------- PACKAGE HUB ----------
def plan_disclosure_text():
    return "".join(f'<li><strong>{p["name"]}</strong>: {money(p["price"])} per month. {esc(p["limit"])}</li>' for p in PLANS)

def package_hub():
    radios = "".join(f'''<label class="plan" for="plan-{p["id"]}"><input type="radio" name="plan" id="plan-{p["id"]}" value="{p["id"]}" data-price="{p["price"]}" data-name="{p["name"]}" required>
     <h3>{p["name"]}</h3><div class="price">{money(p["price"])}<small> /month</small></div><span class="meta">{esc(p["limit"])}</span></label>''' for p in PLANS)
    body = f'''
<section class="band">
 <div class="wrap split">
  <div>
   <h1>The Package Hub: ship here, pick up here, stress less</h1>
   <p class="lead">No more stolen parcels or missed deliveries. Ship your packages to the Hassle-Free Package Hub. We receive them, let you know when they arrive and hold them safely until you collect them.</p>
   <ul class="proof">
    <li>{icon("bell","ic ic-ok")}A message as soon as your package arrives</li>
    <li>{icon("shield","ic ic-ok")}Held for up to {HOLD_DAYS} days, included in your plan{tbc("q4")}</li>
    <li>{icon("id","ic ic-ok")}Released only to you or someone you name, with photo ID{tbc("q20")}</li>
    <li>{icon("x","ic ic-ok")}Cancel online any time, no fees and no phone calls needed</li>
   </ul>
  </div>
  <img src="assets/img/package-handoff-1200.webp" srcset="assets/img/package-handoff-640.webp 640w, assets/img/package-handoff-1200.webp 1200w" sizes="(max-width:820px) 90vw, 560px" width="1200" height="675" alt="A team member handing a package across a desk to a client">
 </div>
</section>

<section class="band soft">
 <div class="wrap">
  <h2>How it works</h2>
  <div class="steps">
   <div class="step"><h3>{icon("doc","ic")}Join</h3><p>Choose a plan below. Your Package Hub shipping address comes in your welcome email.</p></div>
   <div class="step"><h3>{icon("package","ic")}Ship</h3><p>Use that address at checkout on any store. We sign for the delivery.</p></div>
   <div class="step"><h3>{icon("bell","ic")}Get notified</h3><p>We email or text you (if you opt in) when a package arrives.</p></div>
   <div class="step"><h3>{icon("id","ic")}Pick up</h3><p>Collect during opening hours with photo ID, within {HOLD_DAYS} days.</p></div>
  </div>
 </div>
</section>

<section class="band" id="join">
 <div class="wrap" style="max-width:900px">
  <h2>Join the Package Hub</h2>
  <p class="lead">Pick a plan and enter your details. You'll pay on a secure checkout page in the next step.</p>
  <form class="form" id="hub-form" novalidate data-form>
   <fieldset>
    <legend class="legend">Choose your monthly plan <span class="req" aria-hidden="true">*</span></legend>
    <div class="plans">{radios}</div>
    <span class="err" id="plan-err" style="display:none">Please choose a plan.</span>
   </fieldset>
   <div class="row2">{field("h-first","First name",auto="given-name")}{field("h-last","Last name",auto="family-name")}</div>
   <div class="row2">{field("h-email","Email","email",auto="email",help="Your welcome email, receipts and renewal notices go here.")}{field("h-phone","Phone","tel",auto="tel")}</div>
   {field("h-address","Home or billing address",auto="street-address")}

   <div class="disclosure" id="renewal-terms">
    <h3>Automatic renewal terms</h3>
    <p style="margin:0">Your membership <strong>renews automatically every month</strong> and you'll be charged <strong id="sel-price">the monthly price of the plan you choose</strong> plus any applicable sales tax, to the card you enter at checkout, <strong>until you cancel</strong>.</p>
    <ul>
     <li>Your first charge is today. After that, you're charged on the same day each month.</li>
     <li>There's no minimum term and no cancellation fee.</li>
     <li><strong>Cancel any time</strong> on our <a href="cancel.html">Cancel Membership page</a>, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a> or by calling {PHONE}. Cancellation takes effect at the end of the month you've already paid for, and you won't be charged again.</li>
     <li>We'll email you a confirmation of these terms and how to cancel. We'll also email you at least 30 days before any price change.{tbc("q13")}</li>
    </ul>
   </div>
   {checkbox("h-agree", 'I agree that my Package Hub membership will <strong>renew automatically each month</strong> at the price shown above until I cancel, and I agree to the <a href="membership-terms.html">Membership Terms</a> and <a href="privacy.html">Privacy Policy</a>.', True, "Please agree to the renewal terms to join.")}
   {checkbox("h-sms", "Text me when a package arrives. " + SMS_CONSENT)}
   <button class="btn btn-main" type="submit">Continue to secure payment</button>
   <p class="help">Payment is taken on a secure checkout page run by our payment processor. We never see or store your full card number.{tbc("q18")}</p>
   {ok_box("hub-form", PREVIEW_MSG)}
  </form>
 </div>
</section>

<section class="band soft">
 <div class="wrap" style="max-width:900px">
  <h2>Plans at a glance</h2>
  <ul>{plan_disclosure_text()}</ul>
  <p>A standard package is a box or envelope one person can carry safely. Oversized, perishable or restricted items aren't accepted unless we agree in advance. Full rules are in the <a href="membership-terms.html">Membership Terms</a>.</p>
 </div>
</section>'''
    write("package-hub.html", page("package-hub.html", "Package Hub: Secure Package Receiving & Holding | Hassle-Free Services",
        "Ship packages to the Hassle-Free Package Hub in New York. We receive and hold them safely until you pick them up. From $10 a month. Cancel online any time.", body))

# ---------- BOOK ----------
def book():
    body = f'''
<section class="band">
 <div class="wrap" style="max-width:900px">
  <h1>Book a service</h1>
  <p class="lead">Tell us what you need. Nothing is charged now. We'll confirm availability and your price, then send a secure payment link.{tbc("q18")}</p>
  <form class="form" id="book-form" novalidate data-form style="margin-top:20px">
   <h2 style="font-size:1.3rem;margin:0">Your details</h2>
   <div class="row2">{field("b-first","First name",auto="given-name")}{field("b-last","Last name",auto="family-name")}</div>
   <div class="row2">{field("b-email","Email","email",auto="email")}{field("b-phone","Phone","tel",auto="tel",help="So we can confirm the details with you.")}</div>
   <h2 style="font-size:1.3rem;margin:8px 0 0">Where and when</h2>
   {field("b-street","Service address",auto="address-line1")}
   <div class="row2">{field("b-apt","Apartment, floor or unit",required=False,auto="address-line2")}{field("b-city","City or town",auto="address-level2")}</div>
   <div class="row2">{field("b-state","State",auto="address-level1",extra=' value="NY"')}{field("b-zip","ZIP code",auto="postal-code",extra=' inputmode="numeric"')}</div>
   <div class="row2">{service_select("b-service")}{field("b-date","Preferred date","date")}</div>
   <div class="field"><label for="b-time">Preferred time <span class="req" aria-hidden="true">*</span></label>
    <select id="b-time" name="b-time" required><option value="">Choose a time</option><option>Morning (8 AM to 12 PM)</option><option>Afternoon (12 PM to 3 PM)</option><option>Late afternoon (3 PM to 6 PM)</option></select>
    <span class="help">Saturdays start at 10 AM. We're closed on Sundays.</span><span class="err" id="b-time-err">Please choose a time.</span></div>
   {field("b-details","Details and special instructions","textarea",help="For shopping, include your list and budget. Tell us about access (doorman, buzzer, pets) and anything fragile or valuable. Please don't include card numbers, PINs or medical records.")}
   <div class="disclosure">
    <h3>Before you send</h3>
    <ul>
     <li>Hassle-Free Services is not a home health agency, nursing service or medical provider. We don't provide hands-on personal or medical care, including bathing, dressing, toileting, lifting or transferring, feeding, giving medication, wound care or injections.</li>
     <li>Please give at least 24 hours' notice to cancel or reschedule. Cancellations with less notice may carry a cancellation fee.{tbc("q9")}</li>
     <li>Items we buy for you are billed separately at cost, with receipts.</li>
    </ul>
   </div>
   {checkbox("b-limits", "I understand that Hassle-Free Services provides <strong>non-medical services only</strong>, as described above.", True)}
   {checkbox("b-agree", 'I agree to the <a href="terms.html">Terms of Service</a>, including the Client Service Agreement, and the <a href="privacy.html">Privacy Policy</a>.', True)}
   {checkbox("b-sms", SMS_CONSENT)}
   <button class="btn btn-main" type="submit">Request booking</button>
   {ok_box("book-form", PREVIEW_MSG)}
  </form>
 </div>
</section>'''
    write("book.html", page("book.html", "Book a Service | Hassle-Free Services",
        "Request an errand, delivery, cleaning or companion visit online. No charge until we confirm your booking and price.", body))

# ---------- ABOUT ----------
def about():
    body = f'''
<section class="band">
 <div class="wrap split">
  <div>
   <h1>We make everyday life easier</h1>
   <p class="lead">Hassle-Free Services was created with one simple purpose: to take the everyday tasks that eat up your time and handle them with care.</p>
   <p>We know how quickly errands, household jobs and pickups pile up when life gets busy. That's why we offer dependable, convenient help for individuals, families, seniors and businesses. Every request is handled with care, respect and attention to detail, because your time matters.</p>
   <p>We don't just finish a task. We give you back time and peace of mind. As we like to say: {SLOGAN}</p>
  </div>
  <img src="assets/img/grocery-1200.webp" srcset="assets/img/grocery-640.webp 640w, assets/img/grocery-1200.webp 1200w" sizes="(max-width:820px) 90vw, 560px" width="1024" height="1024" alt="A smiling team member carrying a bag of fresh groceries">
 </div>
</section>
<section class="band soft">
 <div class="wrap">
  <h2>How we work</h2>
  <div class="steps">
   <div class="step"><h3>{icon("doc","ic")}In writing</h3><p>Every client gets a clear Client Service Agreement, covering what we do, what we don't and what it costs.</p></div>
   <div class="step"><h3>{icon("receipt","ic")}Open with money</h3><p>Receipts for every purchase, your change returned, and no access to your cards, PINs or bank logins.</p></div>
   <div class="step"><h3>{icon("shield","ic")}Respectful of privacy</h3><p>Your address, keys and codes are used only for your booking. We never post photos of your home or belongings.</p></div>
   <div class="step"><h3>{icon("heart","ic")}Honest about limits</h3><p>Our services are non-medical. When someone needs more care than we provide, we'll tell you and suggest a licensed provider.</p></div>
  </div>
 </div>
</section>
<section class="band dark">
 <div class="wrap">
  <h2>Let's take something off your list</h2>
  <div class="btns"><a class="btn btn-lime" href="book.html">Book a service</a><a class="btn btn-ghost" style="border-color:#fff;color:#fff" href="services.html">See prices</a></div>
 </div>
</section>'''
    write("about.html", page("about.html", "About Us | Hassle-Free Services",
        "Hassle-Free Services helps busy people, families, seniors and businesses in New York with errands, deliveries, cleaning and non-medical companionship.", body))

# ---------- CANCEL ----------
def cancel():
    opts = "".join(f'<option value="{p["id"]}">{p["name"]} ({money(p["price"])}/month)</option>' for p in PLANS)
    body = f'''
<section class="band">
 <div class="wrap" style="max-width:820px">
  <h1>Cancel your Package Hub membership</h1>
  <p class="lead">Fill in this short form and your membership will be cancelled. No phone call and no fee. You won't be charged again.</p>
  <ul class="proof" style="margin-bottom:24px">
   <li>{icon("check","ic ic-ok")}Your plan stays active until the end of the month you've already paid for.</li>
   <li>{icon("mail","ic ic-ok")}We email you a cancellation confirmation within one business day.{tbc("q13")}</li>
   <li>{icon("package","ic ic-ok")}Please collect any packages we're holding within {HOLD_DAYS} days.</li>
  </ul>
  <form class="form" id="cancel-form" novalidate data-form>
   <div class="row2">{field("x-name","Full name",auto="name")}{field("x-email","Email on your membership","email",auto="email")}</div>
   <div class="field"><label for="x-plan">Your plan <span class="req" aria-hidden="true">*</span></label><select id="x-plan" name="x-plan" required><option value="">Choose your plan</option>{opts}<option value="unsure">I'm not sure</option></select><span class="err" id="x-plan-err">Please choose your plan.</span></div>
   {field("x-reason","Anything you'd like to tell us?","textarea",required=False)}
   <button class="btn btn-main" type="submit">Cancel my membership</button>
   {ok_box("cancel-form", "This is a preview of the new website, so nothing was cancelled. When the site goes live, this form cancels your membership and you'll get an email confirmation.")}
  </form>
  <p style="margin-top:20px">You can also cancel by emailing <a href="mailto:{EMAIL}">{EMAIL}</a> or calling {PHONE} during opening hours.</p>
 </div>
</section>'''
    write("cancel.html", page("cancel.html", "Cancel Membership | Hassle-Free Services",
        "Cancel your Hassle-Free Package Hub membership online in a minute. No fee, no phone call.", body))

def questions():
    items = "".join(f'''<article class="q card" id="{qid}"><h2>{i+1}. {esc(t)}</h2><p><strong>What the site says now:</strong> {esc(now)}</p><p class="ask"><strong>Question:</strong> {esc(ask)}</p></article>''' for i,(qid,t,now,ask) in enumerate(QUESTIONS))
    body = f'''<section class="band"><div class="wrap"><h1>Questions to confirm before launch</h1>
<p class="lead">Everything on the preview marked "Needs your OK" is something we wrote in for you or carried over from your old forms. Please confirm or correct each one. We'll update the site before it goes live.</p>
<div class="qgrid">{items}</div></div></section>'''
    write("questions.html", page("questions.html", "Questions to Confirm | Hassle-Free Services", "Preview only: details for the owner to confirm before launch.", body))

def chat_kb():
    """Facts the chat assistant may use. Generated from data.py so prices never drift."""
    kb = dict(name=NAME, phone=PHONE, phoneE164=PHONE_E164, email=EMAIL, hours=HOURS, logo="assets/img/logo-mark.webp",
              preview=PREVIEW, endpoint=CHAT_ENDPOINT,
              services=[{k: s[k] for k in ("id", "name", "price", "minimum", "extra", "blurb", "note")} for s in SERVICES],
              plans=[{k: p[k] for k in ("name", "price", "limit")} for p in PLANS])
    return "window.HF_KB=" + json.dumps(kb, ensure_ascii=False) + ";\n"

if __name__ == "__main__":
    kb = chat_kb()
    if PREVIEW: write("chat-kb.js", kb)
    else:
        with open(os.path.join(ROOT, "assets/chat.js"), "w") as f: f.write(kb + open(os.path.join(ROOT, "assets/chat-widget.js")).read())
    if PREVIEW: questions()
    home(); services(); package_hub(); book(); about(); cancel()
    import legal; legal.build(page, write)
    # sitemap + robots
    pages = ["index.html","services.html","package-hub.html","book.html","about.html","privacy.html","terms.html","membership-terms.html","accessibility.html","cancel.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{SITE}/{"" if p=="index.html" else p}</loc><lastmod>2026-12-05</lastmod></url>\n' for p in pages) + "</urlset>\n"
    if not PREVIEW: write("sitemap.xml", sm)
    if not PREVIEW: write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(pages), "pages")
