#!/usr/bin/env python3
import json
from pathlib import Path
ROOT = Path("/workspace/showroom-site")
URL = "https://showroomdrz.com/"
PHONE = "559-492-6329"
TEL = "+15594926329"
EMAIL = "drz@showroomdrz.com"
ADDR = "1004 San Jose Ave, Suite 101"
MAP_SEARCH = "https://www.google.com/maps/search/?api=1&query=ShowRoom+Doctor+Z+1004+San+Jose+Ave+Suite+101+Clovis+CA+93612"
MAP_EMBED = "https://maps.google.com/maps?q=1004+San+Jose+Ave+Suite+101,+Clovis,+CA+93612&hl=en&z=16&output=embed"
REVIEWS = "https://www.google.com/maps/search/?api=1&query=ShowRoom+Doctor+Z+Clovis+CA"
LAT, LNG = 36.811979, -119.697519
RATING, REVIEW_COUNT = "4.7", 63

PACKAGES = [
    ("Auto Detail, the ShowRoom", "$299.99", "A full hand detail for your vehicle, inside and out.", "images/hand-detail.webp", "A freshly detailed vehicle at ShowRoom Doctor Z"),
    ("Ceramic Protective Coating", "$699.99", "A ceramic protective coating that helps guard the paint and keep the shine.", "images/ceramic-coating.webp", "A yellow Corvette with a glossy ceramic finish in the ShowRoom Doctor Z shop"),
    ("Interior Restoration", "$249.00", "A deep interior cleaning and restoration of cabin surfaces.", "images/gallery/interior-restoration-work.webp", "The cleaned interior of a vehicle after restoration at ShowRoom Doctor Z"),
    ("Hard Water Removal", "$150.00", "Removal of baked-on hard water spots from paint and glass.", "images/gallery/showroom-auto-detail-work.webp", "A vehicle exterior after hard-water and detail work at ShowRoom Doctor Z"),
    ("Headlight Restoration", "$149.99", "We restore the plastic itself, by hand, instead of only sanding and spraying a coating. This is specialized work and often takes about four hours. The exact price depends on how big, curvy and thick the lens is.", "images/gallery/headlight-before-after.webp", "Before and after photos of three vehicle headlights restored at ShowRoom Doctor Z. Clouded lenses on the left become clear on the right."),
    ("Custom Engine Detail", "$149.00", "A careful engine-bay detail. The price varies with the size of the engine and how much restoration it needs.", "images/gallery/engine-detail-work.webp", "A yellow Corvette engine bay after a custom engine detail at ShowRoom Doctor Z"),
]
GALLERY = [
    ("images/showroom-bay.webp", "An orange Chevrolet Camaro with black racing stripes, freshly detailed, inside the ShowRoom Doctor Z shop in Clovis"),
    ("images/gallery/camaro-detail.webp", "The same orange Camaro in the ShowRoom Doctor Z shop, showing a glossy paint finish"),
    ("images/gallery/slide-05.webp", "A yellow Chevrolet Camaro with black racing stripes and the door open, inside the ShowRoom Doctor Z shop"),
    ("images/gallery/ceramic-coating-1.webp", "A yellow Chevrolet Corvette with a glossy finish parked in the ShowRoom Doctor Z shop"),
    ("images/gallery/slide-04.webp", "A black Chevrolet Corvette with a deep, reflective paint finish outside the shop"),
    ("images/gallery/full-exterior-truck.webp", "A vintage red Ford sedan with chrome wire wheels and a high-gloss finish after a full exterior restoration at ShowRoom Doctor Z"),
    ("images/gallery/headlight-before-after.webp", "Before and after photos of three vehicle headlights restored at ShowRoom Doctor Z. Clouded, yellowed lenses on the left become clear on the right."),
    ("images/gallery/engine-detail-work.webp", "A yellow Corvette LS2 engine bay after a custom engine detail"),
    ("images/gallery/interior-restoration-work.webp", "A vehicle interior after restoration at ShowRoom Doctor Z"),
    ("images/gallery/ceramic-coating-2.webp", "Ceramic coating work on a vehicle at ShowRoom Doctor Z"),
    ("images/gallery/ceramic-coating-3.webp", "Ceramic coating work on a vehicle at ShowRoom Doctor Z"),
    ("images/gallery/ceramic-coating-4.webp", "The side of a coated vehicle at ShowRoom Doctor Z"),
    ("images/gallery/ceramic-coating-5.webp", "A coated vehicle at ShowRoom Doctor Z"),
    ("images/gallery/ceramic-coating-6.webp", "A vehicle after ceramic coating at ShowRoom Doctor Z"),
    ("images/gallery/hand-detail-tires.webp", "A hand-detailed vehicle showing clean tires and paint at ShowRoom Doctor Z"),
    ("images/gallery/hand-detail-miracle-spritz.webp", "A hand-detailed vehicle at ShowRoom Doctor Z"),
    ("images/gallery/auto-detail-showroom-1.webp", "A detailed vehicle in the ShowRoom Doctor Z shop"),
    ("images/gallery/auto-detail-showroom-2.webp", "A detailed vehicle and tires in the ShowRoom Doctor Z shop"),
    ("images/gallery/auto-detail-showroom-3.webp", "The hood and front of a detailed vehicle at ShowRoom Doctor Z"),
    ("images/gallery/showroom-auto-detail-work.webp", "Exterior detail work at ShowRoom Doctor Z in Clovis"),
    ("images/truck-detail.webp", "A truck after detail work at ShowRoom Doctor Z"),
    ("images/headlight-restoration.webp", "Headlight restoration work at ShowRoom Doctor Z"),
]
NAICS = [
    ("325611", "Soap and Other Detergent Manufacturing", True),
    ("325612", "Polish and Other Sanitation Good Manufacturing", False),
    ("325998", "All Other Miscellaneous Chemical Product and Preparation Manufacturing", False),
    ("424690", "Other Chemical and Allied Products Merchant Wholesalers", False),
    ("423850", "Service Establishment Equipment and Supplies Merchant Wholesalers", False),
    ("811192", "Car Washes", False),
    ("561720", "Janitorial Services", False),
    ("561790", "Other Services to Buildings and Dwellings", False),
    ("561210", "Facilities Support Services", False),
    ("561990", "All Other Support Services", False),
    ("541330", "Engineering Services", False),
    ("541715", "Research and Development in the Physical, Engineering, and Life Sciences (except Nanotechnology and Biotechnology)", False),
    ("541620", "Environmental Consulting Services", False),
    ("541690", "Other Scientific and Technical Consulting Services", False),
    ("541611", "Administrative Management and General Management Consulting Services", False),
    ("541511", "Custom Computer Programming Services", False),
    ("541512", "Computer Systems Design Services", False),
    ("541513", "Computer Facilities Management Services", False),
    ("541519", "Other Computer Related Services", False),
    ("513210", "Software Publishers", False),
    ("518210", "Computing Infrastructure Providers, Data Processing, Web Hosting, and Related Services", False),
    ("334118", "Computer Terminal and Other Computer Peripheral Equipment Manufacturing", False),
]
PSC = [
    ("6810", "Chemicals"),
    ("6850", "Miscellaneous Chemical Specialties"),
    ("7930", "Cleaning and Polishing Compounds and Preparations"),
    ("S201", "Housekeeping: Custodial Janitorial"),
    ("S299", "Housekeeping: Other"),
    ("B544", "Special Studies/Analysis: Technology"),
    ("R408", "Support, Professional: Program Management/Support"),
    ("R425", "Support, Professional: Engineering/Technical"),
    ("R499", "Support, Professional: Other"),
]

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")

hours_spec = [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": "09:00", "closes": "20:00"}
              for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]]

ld_home = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": ["AutoRepair", "LocalBusiness"],
            "@id": URL + "#business",
            "name": "ShowRoom Doctor Z",
            "legalName": "ShowRoom Doctor Z Inc.",
            "url": URL,
            "image": URL + "images/og-image.jpg",
            "logo": URL + "images/showroom-doctor-z-logo.png",
            "description": "Hand auto detailing, ceramic coating, paint correction, headlight restoration, engine detail, hard water removal, solar panel surface care, and commercial cleaning in Clovis and Fresno, California. Maker of Miracle Spritz pH 4.6 multi-surface cleaner.",
            "telephone": TEL,
            "email": EMAIL,
            "priceRange": "$$",
            "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": "Clovis", "addressRegion": "CA", "postalCode": "93612", "addressCountry": "US"},
            "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
            "hasMap": MAP_SEARCH,
            "openingHoursSpecification": hours_spec,
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING, "reviewCount": REVIEW_COUNT, "bestRating": "5", "worstRating": "1"},
            "areaServed": [{"@type": "City", "name": "Clovis"}, {"@type": "City", "name": "Fresno"}, {"@type": "AdministrativeArea", "name": "Fresno County, California"}],
            "foundingDate": "2022-04-27",
            "founder": {"@type": "Person", "name": "Jorge R. Zavala", "jobTitle": "Founder and Chief Executive"},
            "identifier": [
                {"@type": "PropertyValue", "name": "SAM.gov Unique Entity ID", "value": "LA62PCQL63D3"},
                {"@type": "PropertyValue", "name": "CAGE Code", "value": "25K02"},
                {"@type": "PropertyValue", "name": "Cal eProcure Bidder ID", "value": "BID0135007"},
                {"@type": "PropertyValue", "name": "California DGS Small Business/Micro Business Certification ID", "value": "2055537"},
                {"@type": "PropertyValue", "name": "California DBE (CUCP) Firm ID", "value": "51112"},
            ],
            "knowsAbout": ["Auto detailing", "Ceramic coating", "Paint correction", "Headlight restoration", "Engine detailing", "Hard water removal", "Solar panel cleaning", "Commercial cleaning"],
            "brand": {"@type": "Brand", "name": "Miracle Spritz"},
            "hasOfferCatalog": {
                "@type": "OfferCatalog",
                "name": "ShowRoom Doctor Z detailing packages",
                "itemListElement": [
                    {"@type": "Offer", "priceCurrency": "USD", "price": p[1].replace("$", ""), "itemOffered": {"@type": "Service", "name": p[0], "areaServed": "Clovis and Fresno, California"}}
                    for p in PACKAGES
                ],
            },
        },
        {"@type": "WebSite", "@id": URL + "#website", "url": URL, "name": "ShowRoom Doctor Z", "publisher": {"@id": URL + "#business"}, "inLanguage": "en-US"},
        {"@type": "WebPage", "@id": URL + "#webpage", "url": URL, "name": "ShowRoom Doctor Z | Auto Detailing, Ceramic Coating and Paint Correction in Clovis and Fresno, CA", "isPartOf": {"@id": URL + "#website"}, "about": {"@id": URL + "#business"}, "inLanguage": "en-US"},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": "Where is ShowRoom Doctor Z located?", "acceptedAnswer": {"@type": "Answer", "text": "ShowRoom Doctor Z Inc. is at 1004 San Jose Ave, Suite 101, Clovis, California 93612. We serve Clovis, Fresno and the California Central Valley."}},
            {"@type": "Question", "name": "What are your hours?", "acceptedAnswer": {"@type": "Answer", "text": "We are open 9:00 AM to 8:00 PM, seven days a week. Please call or send a quote request to schedule."}},
            {"@type": "Question", "name": "How do I get a quote or book a detail?", "acceptedAnswer": {"@type": "Answer", "text": "Call 559-492-6329 or use the quote form on showroomdrz.com. Tell us the service, the vehicle or job size, and how to reach you."}},
            {"@type": "Question", "name": "Can government agencies buy from you?", "acceptedAnswer": {"@type": "Answer", "text": "Yes. ShowRoom Doctor Z Inc. has an active SAM.gov registration for all awards (UEI LA62PCQL63D3, CAGE 25K02), is a California DGS certified Small Business/Micro Business (ID 2055537), and a California DBE (Firm ID 51112). See the Government Contracting page."}},
            {"@type": "Question", "name": "Is Miracle Spritz a disinfectant?", "acceptedAnswer": {"@type": "Answer", "text": "No. Miracle Spritz is a pH 4.6 multi-surface cleaner. It is not a disinfectant or a pesticide, and we make no germ-killing claims."}},
        ]},
    ],
}

def head(title, desc, canonical, ld):
    return (
        "<!DOCTYPE html>\n<html lang=\"en-US\">\n<head>\n"
        "<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        f"<title>{esc(title)}</title>\n"
        f"<meta name=\"description\" content=\"{esc(desc)}\">\n"
        f"<link rel=\"canonical\" href=\"{canonical}\">\n"
        "<meta name=\"robots\" content=\"index, follow, max-image-preview:large\">\n"
        "<meta name=\"theme-color\" content=\"#8f2c04\">\n"
        "<meta name=\"geo.region\" content=\"US-CA\">\n"
        "<meta name=\"geo.placename\" content=\"Clovis\">\n"
        f"<meta name=\"ICBM\" content=\"{LAT}, {LNG}\">\n"
        "<meta property=\"og:type\" content=\"website\">\n"
        "<meta property=\"og:site_name\" content=\"ShowRoom Doctor Z\">\n"
        f"<meta property=\"og:title\" content=\"{esc(title)}\">\n"
        f"<meta property=\"og:description\" content=\"{esc(desc)}\">\n"
        f"<meta property=\"og:url\" content=\"{canonical}\">\n"
        f"<meta property=\"og:image\" content=\"{URL}images/og-image.jpg\">\n"
        "<meta property=\"og:image:width\" content=\"1200\">\n"
        "<meta property=\"og:image:height\" content=\"630\">\n"
        "<meta property=\"og:image:alt\" content=\"ShowRoom Doctor Z, auto detailing and ceramic coating in Clovis, California\">\n"
        "<meta property=\"og:locale\" content=\"en_US\">\n"
        "<meta name=\"twitter:card\" content=\"summary_large_image\">\n"
        f"<meta name=\"twitter:title\" content=\"{esc(title)}\">\n"
        f"<meta name=\"twitter:description\" content=\"{esc(desc)}\">\n"
        f"<meta name=\"twitter:image\" content=\"{URL}images/og-image.jpg\">\n"
        "<link rel=\"icon\" href=\"/favicon.ico\" sizes=\"any\">\n"
        "<link rel=\"icon\" type=\"image/png\" sizes=\"32x32\" href=\"/favicon-32.png\">\n"
        "<link rel=\"icon\" type=\"image/png\" sizes=\"192x192\" href=\"/favicon-192.png\">\n"
        "<link rel=\"apple-touch-icon\" href=\"/apple-touch-icon.png\">\n"
        "<link rel=\"stylesheet\" href=\"/styles.css\">\n"
        "<script type=\"application/ld+json\">\n"
        + json.dumps(ld, indent=1) +
        "\n</script>\n</head>\n"
    )

def header(page="home"):
    def item(href, label, key):
        cur = " aria-current=\"page\"" if page == key else ""
        return f"<li><a href=\"{href}\"{cur}>{label}</a></li>"
    return (
        "<body>\n"
        "<a class=\"skip\" href=\"#main\">Skip to main content</a>\n"
        "<header class=\"site-header\">\n"
        " <div class=\"wrap bar\">\n"
        "  <a class=\"brand\" href=\"/\" aria-label=\"ShowRoom Doctor Z, home\"><img src=\"/images/showroom-doctor-z-logo.png\" width=\"300\" height=\"55\" alt=\"ShowRoom Doctor Z\"></a>\n"
        "  <nav aria-label=\"Main\">\n"
        "   <ul>\n"
        f"    {item('/#packages','Packages','packages')}\n"
        f"    {item('/#gallery','Photos','gallery')}\n"
        f"    {item('/#reviews','Reviews','reviews')}\n"
        f"    {item('/#book','Book or quote','book')}\n"
        f"    {item('/government.html','Government','gov')}\n"
        "   </ul>\n"
        "  </nav>\n"
        f"  <a class=\"btn btn-call-header\" href=\"tel:{TEL}\">Call {PHONE}</a>\n"
        " </div>\n"
        "</header>\n"
    )

def footer():
    return (
        "<footer class=\"site-footer\">\n"
        " <div class=\"wrap\">\n"
        f"  <p>ShowRoom Doctor Z Inc. | {ADDR}, Clovis, CA 93612 | <a href=\"tel:{TEL}\">{PHONE}</a> | <a href=\"mailto:{EMAIL}\">{EMAIL}</a></p>\n"
        "  <p><a href=\"/government.html\">Government contracting</a> | SAM.gov active | CAGE 25K02 | UEI LA62PCQL63D3</p>\n"
        "  <p>Miracle Spritz is a pH 4.6 multi-surface cleaner. It is not a disinfectant or a pesticide.</p>\n"
        " </div>\n"
        "</footer>\n"
        f"<a class=\"sticky-call\" href=\"tel:{TEL}\"><span class=\"sticky-label\">Call now</span> <span class=\"sticky-num\">{PHONE}</span></a>\n"
        "</body>\n</html>\n"
    )

opts = "\n".join(f"      <option value=\"{esc(n)}\">{esc(n)}</option>" for n, *_ in PACKAGES)
form = f"""<form id="quote-form" class="quote-form" action="mailto:{EMAIL}" method="get">
  <p class="form-intro">Fill this out and your email app will open a message to {EMAIL}. Or just call <a href="tel:{TEL}">{PHONE}</a>.</p>
  <div class="field"><label for="q-name">Your name</label><input id="q-name" name="name" type="text" autocomplete="name" required></div>
  <div class="field"><label for="q-phone">Phone number</label><input id="q-phone" name="phone" type="tel" autocomplete="tel" required></div>
  <div class="field"><label for="q-email">Email <span class="optional">(optional)</span></label><input id="q-email" name="email" type="email" autocomplete="email"></div>
  <div class="field"><label for="q-service">Service</label>
    <select id="q-service" name="service" required>
      <option value="">Choose a service</option>
{opts}
      <option value="Solar panel surface care">Solar panel surface care</option>
      <option value="Commercial cleaning">Commercial cleaning</option>
      <option value="Something else">Something else</option>
    </select>
  </div>
  <div class="field"><label for="q-vehicle">Vehicle, array or job size</label><input id="q-vehicle" name="vehicle" type="text" required></div>
  <div class="field"><label for="q-msg">Anything else we should know <span class="optional">(optional)</span></label><textarea id="q-msg" name="message" rows="4"></textarea></div>
  <button type="submit" class="btn btn-primary">Send quote request</button>
</form>
<script>
(function(){{
  var form = document.getElementById("quote-form");
  if (!form) return;
  form.addEventListener("submit", function(e){{
    e.preventDefault();
    var g = function(id){{ var el = document.getElementById(id); return el ? el.value.trim() : ""; }};
    var lines = [
      "Name: " + g("q-name"),
      "Phone: " + g("q-phone"),
      "Email: " + g("q-email"),
      "Service: " + g("q-service"),
      "Vehicle or job: " + g("q-vehicle"),
      "Notes: " + g("q-msg")
    ];
    var href = "mailto:{EMAIL}?subject=" + encodeURIComponent("Quote request from showroomdrz.com") + "&body=" + encodeURIComponent(lines.join("\\n"));
    window.location.href = href;
  }});
}})();
</script>
"""

pkg_html = []
for name, price, blurb, img, alt in PACKAGES:
    pkg_html.append(
        "   <article class=\"card pkg\">\n"
        f"    <img src=\"/{img}\" width=\"600\" height=\"400\" alt=\"{esc(alt)}\">\n"
        "    <div class=\"pkg-body\">\n"
        f"     <h3>{esc(name)}</h3>\n"
        f"     <p class=\"price\">Starting at {esc(price)}</p>\n"
        f"     <p>{esc(blurb)}</p>\n"
        "     <p><a class=\"btn btn-secondary\" href=\"/#book\">Request a quote</a></p>\n"
        "    </div>\n"
        "   </article>"
    )
gal_html = []
for src, alt in GALLERY:
    gal_html.append(
        f"   <li><figure><img src=\"/{src}\" alt=\"{esc(alt)}\" width=\"800\" height=\"600\" loading=\"lazy\"><figcaption>{esc(alt)}</figcaption></figure></li>"
    )

home_title = "ShowRoom Doctor Z | Auto Detailing, Ceramic Coating and Paint Correction in Clovis and Fresno, CA"
home_desc = "Hand auto detailing, ceramic coating, paint correction, headlight restoration and engine detail in Clovis and Fresno, CA. Open 9 AM to 8 PM daily. Call 559-492-6329."

home = head(home_title, home_desc, URL, ld_home) + header("home") + f"""
<main id="main">
<section class="hero" id="top" aria-labelledby="h1">
 <div class="wrap hero-grid">
  <div>
   <p class="eyebrow">Clovis, California. Serving Fresno and the Central Valley</p>
   <h1 id="h1">Auto detailing, ceramic coating and paint correction in Clovis and Fresno</h1>
   <p class="lead">ShowRoom Doctor Z is a specialized restoration shop. We detail by hand, restore headlights by restoring the plastic itself, and apply ceramic protective coatings. Open 9:00 AM to 8:00 PM, every day. Call to schedule.</p>
   <p class="cta">
    <a class="btn btn-phone" href="tel:{TEL}">Call {PHONE}</a>
    <a class="btn btn-secondary" href="#book">Book or request a quote</a>
   </p>
   <p class="hours-line"><strong>Hours:</strong> 9:00 AM to 8:00 PM, Monday through Sunday</p>
  </div>
  <figure class="hero-fig">
   <img src="/images/showroom-bay.webp" width="680" height="508" alt="An orange Chevrolet Camaro with black racing stripes, freshly detailed, inside the ShowRoom Doctor Z shop in Clovis" fetchpriority="high">
  </figure>
 </div>
</section>

<section id="packages" class="section" aria-labelledby="h-packages">
 <div class="wrap">
  <h2 id="h-packages">Detailing packages</h2>
  <p class="sub">These are starting prices from our last published service menu. The final price depends on the size and condition of your vehicle. We will confirm it before we start.</p>
  <div class="cards pkg-cards">
{chr(10).join(pkg_html)}
  </div>
  <p class="note">Paint correction is included when your vehicle needs it as part of a ceramic coating or a full detail. We do not currently list a separate paint-protection-film (clear bra) package. If you need that, call and ask.</p>
 </div>
</section>

<section id="gallery" class="section alt" aria-labelledby="h-gallery">
 <div class="wrap">
  <h2 id="h-gallery">Photos from the shop</h2>
  <p class="sub">Real work from ShowRoom Doctor Z in Clovis. These photos come from our own shop files and our ShowRoom store.</p>
  <ul class="gallery">
{chr(10).join(gal_html)}
  </ul>
 </div>
</section>

<section id="reviews" class="section" aria-labelledby="h-reviews">
 <div class="wrap narrow">
  <h2 id="h-reviews">Reviews</h2>
  <p>ShowRoom Doctor Z is rated <strong>{RATING} out of 5</strong> from <strong>{REVIEW_COUNT} Google reviews</strong>.</p>
  <p>Read the reviews, and leave one if we have worked on your vehicle, on Google Maps:</p>
  <p><a class="btn btn-primary" href="{REVIEWS}">Open our Google reviews</a></p>
 </div>
</section>

<section id="visit" class="section alt" aria-labelledby="h-visit">
 <div class="wrap visit-grid">
  <div>
   <h2 id="h-visit">Hours, map and how to find us</h2>
   <p><strong>ShowRoom Doctor Z Inc.</strong><br>{ADDR}<br>Clovis, CA 93612</p>
   <p><strong>Hours:</strong> Open 9:00 AM to 8:00 PM, seven days a week. Please call or send a quote request to schedule.</p>
   <p><strong>Phone:</strong> <a href="tel:{TEL}">{PHONE}</a><br>
      <strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <p><a href="{MAP_SEARCH}">Open this location in Google Maps</a></p>
   <p class="meta">We also offer solar panel surface care in Fresno County and the Central Valley, and commercial facility cleaning in Clovis and Fresno.</p>
  </div>
  <div class="map-wrap">
   <iframe title="Google map of ShowRoom Doctor Z at 1004 San Jose Avenue, Suite 101, Clovis, California" src="{MAP_EMBED}" width="600" height="360" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  </div>
 </div>
</section>

<section id="book" class="section" aria-labelledby="h-book">
 <div class="wrap narrow">
  <h2 id="h-book">Book or request a quote</h2>
  <p>The fastest way is to call <a href="tel:{TEL}">{PHONE}</a>. You can also send a quote request below.</p>
  {form}
 </div>
</section>

<section id="miracle-spritz" class="section alt" aria-labelledby="h-ms">
 <div class="wrap two">
  <div>
   <h2 id="h-ms">Miracle Spritz pH 4.6 multi-surface cleaner</h2>
   <p>Miracle Spritz is our own formula, a pH 4.6 multi-surface cleaner made and packaged in Clovis, California. It is used on show cars, fleet vehicles, facility surfaces and solar panels. Spray on, wipe off.</p>
   <ul class="ticks">
    <li>Sizes: 16 oz and 32 oz spray bottles, 1-gallon bottles, 5-gallon carboys and 55-gallon drums</li>
    <li>24 to 48 hour delivery across the Central Valley from our Clovis plant</li>
    <li>U.S. registered trademark No. 6,574,238</li>
   </ul>
   <p class="note">Miracle Spritz is a surface cleaner. It is not a disinfectant or a pesticide, and we make no germ-killing claims.</p>
   <p>Call <a href="tel:{TEL}">{PHONE}</a> to order or to ask about solar panel or facility cleaning.</p>
  </div>
  <figure>
   <img src="/images/miracle-spritz-solar-panel-cleaner.webp" width="640" height="480" alt="Miracle Spritz solar panel cleaner and multi-surface cleaner bottles" loading="lazy">
  </figure>
 </div>
</section>

<section id="other-services" class="section" aria-labelledby="h-other">
 <div class="wrap">
  <h2 id="h-other">Other services</h2>
  <div class="cards">
   <article class="card">
    <h3>Solar panel surface care</h3>
    <p>Central Valley panels collect baked-on dust and soot. We clean arrays with Miracle Spritz and methods designed to use less wash water than a conventional rinse-down. Call for a quote.</p>
   </article>
   <article class="card">
    <h3>Commercial facility cleaning</h3>
    <p>Custodial and building surface care, facility support, and recurring service for offices, shops and public buildings in Clovis and Fresno. Call for a quote.</p>
   </article>
   <article class="card">
    <h3>Government and public buyers</h3>
    <p>We are registered in SAM.gov and are a California certified small business and DBE. CalCard and federal micro-purchases under $10,000 are welcome.</p>
    <p><a href="/government.html">Government contracting information</a></p>
   </article>
  </div>
 </div>
</section>
</main>
""" + footer()

rows = "\n".join(
    f"<tr><th scope='row'>{c}</th><td>{esc(d)}{' <strong>(primary)</strong>' if prim else ''}</td></tr>"
    for c, d, prim in NAICS
)
prow = "\n".join(f"<tr><th scope='row'>{c}</th><td>{esc(d)}</td></tr>" for c, d in PSC)
gov_ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Government Contracting | ShowRoom Doctor Z Inc.", "url": URL + "government.html", "isPartOf": {"@id": URL + "#website"}, "about": {"@id": URL + "#business"}}
gov_title = "Government Contracting | ShowRoom Doctor Z Inc., Clovis CA"
gov_desc = "ShowRoom Doctor Z Inc. is SAM.gov active for all awards, CAGE 25K02, UEI LA62PCQL63D3, California Small Business and DBE. Call 559-492-6329."
gov = head(gov_title, gov_desc, URL + "government.html", gov_ld) + header("gov") + f"""
<main id="main" class="section">
 <div class="wrap">
  <h1>Government contracting</h1>
  <p class="lead">ShowRoom Doctor Z Inc. is ready to quote and to be paid through the channels public agencies already use. CalCard and federal micro-purchases under $10,000 are welcome.</p>
  <div class="ids">
   <dl>
    <div><dt>Legal name</dt><dd>ShowRoom Doctor Z Inc.</dd></div>
    <div><dt>SAM.gov</dt><dd>Active, all awards, through October 5, 2027</dd></div>
    <div><dt>Unique Entity ID (UEI)</dt><dd>LA62PCQL63D3</dd></div>
    <div><dt>CAGE code</dt><dd>25K02</dd></div>
    <div><dt>Cal eProcure bidder ID</dt><dd>BID0135007</dd></div>
    <div><dt>California Small Business / Micro Business</dt><dd>DGS Certification ID 2055537 (approved September 30, 2026)</dd></div>
    <div><dt>California DBE (CUCP)</dt><dd>Firm ID 51112</dd></div>
    <div><dt>SAM.gov representations</dt><dd>Self-certified small disadvantaged business; minority-owned; Hispanic American owned</dd></div>
    <div><dt>State of incorporation</dt><dd>California (Secretary of State entity 5027333)</dd></div>
   </dl>
  </div>
  <p>California departments may award up to $249,999.99 to a certified Small Business after obtaining two certified Small Business quotes (Government Code section 14838.5). Please contact us to be included in your quote request.</p>
  <h2>NAICS codes on our SAM.gov registration</h2>
  <table>
   <caption>NAICS codes</caption>
   <thead><tr><th scope="col">Code</th><th scope="col">Industry</th></tr></thead>
   <tbody>
{rows}
   </tbody>
  </table>
  <h2>Product and service codes (PSC)</h2>
  <table>
   <caption>PSC codes</caption>
   <thead><tr><th scope="col">Code</th><th scope="col">Title</th></tr></thead>
   <tbody>
{prow}
   </tbody>
  </table>
  <p class="cta"><a class="btn btn-primary" href="tel:{TEL}">Call {PHONE}</a> <a class="btn btn-secondary" href="mailto:{EMAIL}">Email {EMAIL}</a></p>
 </div>
</main>
""" + footer()

notfound = f"""<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | ShowRoom Doctor Z</title>
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<main id="main" class="section">
 <div class="wrap narrow">
  <h1>We could not find that page</h1>
  <p>The ShowRoom Doctor Z home page has packages, photos, hours and a quote form.</p>
  <p><a class="btn btn-primary" href="/">Go to the home page</a> <a class="btn btn-secondary" href="tel:{TEL}">Call {PHONE}</a></p>
 </div>
</main>
</body>
</html>
"""

from datetime import date
today = date.today().isoformat()
sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
 <url><loc>{URL}</loc><lastmod>{today}</lastmod></url>
 <url><loc>{URL}government.html</loc><lastmod>{today}</lastmod></url>
</urlset>
"""

(ROOT / "index.html").write_text(home, encoding="utf-8")
(ROOT / "government.html").write_text(gov, encoding="utf-8")
(ROOT / "404.html").write_text(notfound, encoding="utf-8")
(ROOT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
# keep a copy of this generator as build.py
import shutil
shutil.copy("/tmp/generate_site.py", ROOT / "build.py")
print("index", (ROOT/"index.html").stat().st_size)
print("gov", (ROOT/"government.html").stat().st_size)
print("404", (ROOT/"404.html").stat().st_size)
print("sitemap", (ROOT/"sitemap.xml").read_text())
