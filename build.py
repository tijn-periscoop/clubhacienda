#!/usr/bin/env python3
"""Genereert de subpagina's van de clubsite met een gedeelde header en footer.
Gebruik: python3 build.py  (index.html en festival-2027/ worden met de hand bijgehouden)"""
import os

V = "9"
MEDIA = "https://www.club-hacienda.com/media"
SB = "https://lpfurcegvmpcztxqqxrl.supabase.co/storage/v1/object/public/website/import/beeld"
WA = "https://chat.whatsapp.com/DWk1pWxGzra1Dl4aD4as7f"


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<script>(function(){{try{{var t=localStorage.getItem('ch-theme');if(!t){{var h=+new Intl.DateTimeFormat('en-GB',{{hour:'numeric',hourCycle:'h23',timeZone:'Europe/Amsterdam'}}).format(new Date());t=(h>=20||h<7)?'dark':'light';}}document.documentElement.dataset.theme=t;}}catch(e){{}}}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=Inter+Tight:wght@900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/style.css?v={V}">
</head>
<body class="club">
"""


def header(active):
    def a(href, label, key):
        cur = ' aria-current="page" style="text-decoration:underline;text-underline-offset:4px"' if key == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""
<header class="site-header">
  <div class="header-left">
    <a class="brand" href="../">Club <span class="long">Hacienda</span></a>
    <nav class="nav mono">
      {a('../events/', 'Events', 'events')}
      {a('../last-editions/', 'Last editions', 'editions')}
      {a('../our-story/', 'Our story', 'story')}
      {a('../merch/', 'Merch', 'merch')}
    </nav>
  </div>
  <div class="switch" data-active="club" aria-label="Switch between Club and Festival">
    <span class="knob"></span>
    <a href="../" data-target="club" class="active">Club</a>
    <a href="../festival-2027/" data-target="festival">Festival 27</a>
  </div>
  <div class="header-right">
    <span class="clock mono" data-clock>--:-- UTC+1</span>
    <button class="theme-toggle" type="button" data-theme-toggle aria-label="Switch to night mode" title="Night">
      <svg class="i-moon" viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M13.8 10.2A6.2 6.2 0 0 1 5.8 2.2a6.2 6.2 0 1 0 8 8z"/></svg>
      <svg class="i-sun" viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="3.2" fill="currentColor"/><path stroke="currentColor" stroke-width="1.3" stroke-linecap="round" d="M8 1v1.6M8 13.4V15M1 8h1.6M13.4 8H15M3.05 3.05l1.13 1.13M11.82 11.82l1.13 1.13M3.05 12.95l1.13-1.13M11.82 4.18l1.13-1.13"/></svg>
    </button>
    <a class="pill" href="../festival-2027/#tickets">Tickets</a>
    <button class="pill solid" data-menu>Menu</button>
  </div>
</header>

<div class="menu" aria-hidden="true">
  <button class="pill dark menu-close" data-menu>Close</button>
  <ul>
    <li><a href="../">Home</a></li>
    <li><a href="../events/">Events</a></li>
    <li><a href="../festival-2027/">Festival 2027</a></li>
    <li><a href="../last-editions/">Last editions</a></li>
    <li><a href="../our-story/">Our story</a></li>
    <li><a href="../merch/">Merch</a></li>
    <li><a href="../faq/">FAQ</a></li>
    <li><a href="../contact/">Contact</a></li>
  </ul>
  <div class="menu-foot mono">
    <a href="https://www.instagram.com/club.hacienda/">Instagram</a>
    <a href="https://www.tiktok.com/@club.hacienda">TikTok</a>
    <a href="https://www.youtube.com/@CLUB.HACIENDA">YouTube</a>
    <a href="{WA}">WhatsApp community</a>
  </div>
</div>
"""


def footer(word="Club Hacienda"):
    return f"""
<footer class="site-footer">
  <div class="footer-cols mono">
    <div><span class="mono-sm">Club</span><a href="../events/">Events</a><a href="../last-editions/">Last editions</a><a href="../our-story/">Our story</a><a href="../merch/">Merch</a></div>
    <div><span class="mono-sm">Festival</span><a href="../festival-2027/">Festival 2027</a><a href="../festival-2027/#tickets">Tickets</a><a href="../festival-2027/#timetable">Timetable</a></div>
    <div><span class="mono-sm">Follow</span><a href="https://www.instagram.com/club.hacienda/">Instagram</a><a href="https://www.tiktok.com/@club.hacienda">TikTok</a><a href="https://www.youtube.com/@CLUB.HACIENDA">YouTube</a><a href="https://www.linkedin.com/company/hacienda-events/">LinkedIn</a></div>
    <div><span class="mono-sm">Help</span><a href="../faq/">FAQ</a><a href="../contact/">Contact</a><a href="{WA}">WhatsApp</a></div>
  </div>
  <div class="footer-word">{word}</div>
  <div class="footer-base mono-sm"><span>© 2026 Club Hacienda</span><span>Venlo</span></div>
</footer>

<div class="wipe"></div>
<script src="../assets/site.js?v={V}"></script>
</body>
</html>
"""


def page(slug, title, desc, active, body, word="Club Hacienda"):
    os.makedirs(slug, exist_ok=True)
    with open(f"{slug}/index.html", "w") as f:
        f.write(head(title, desc) + header(active) + "\n<main>\n" + body + "\n</main>\n" + footer(word))


# ------------------------------------------------------------------
# Last editions
# (datum, naam, locatie, stad, status, beeld)
EDITIONS = [
    ("28.11.2026", "Club Hacienda × Luca v/d Hombergh", "Kazerneterrein", "Venlo", "Sold out", "still-2026-09-02-155319_3.9.1.webp"),
    ("25.10.2026", "Club Hacienda × STRAAL (ADE)", "DB55", "Amsterdam", "Sold out", "locatie-ade-header.webp"),
    ("05.09.2026", "Club Hacienda Summer Closing", "Blaue Lagune", "Niederrhein", "", "cover-foto.webp"),
    ("09.08.2026", "Club Hacienda Barcelona", "SeaSeaClub", "Barcelona", "", "omslag-barca.webp"),
    ("18.07.2026", "Club Hacienda Festival 2026", "Stadion VVV-Venlo", "Venlo", "", "festival-background.webp"),
    ("15.05.2026", "Complex Maastricht", "Complex Maastricht", "Maastricht", "", "maastricht-optie2.webp"),
    ("26.10.2025", "ADE Special", "Pllek", "Amsterdam", "Sold out", "hacienda_bontgenoten_ade_artwork_1080x1920.webp"),
    ("26.09.2025", "Club Hacienda", "Foodhall MOUT", "Venlo", "Sold out", "image00012.webp"),
    ("19.07.2025", "Club Hacienda Festival 2025", "Stadion VVV-Venlo", "Venlo", "Sold out", "festival-background.webp"),
    ("12.06.2025", "Club Hacienda Barcelona", "The Supermercat", "Barcelona", "", "scherm-afbeelding-2025-02-24-om-18.14.35.webp"),
    ("30.05.2025", "Club Hacienda presents Chris Stussy (3hr set)", "Complex Maastricht", "Maastricht", "Sold out", "scherm_afbeelding-2025-01-31-om-12.14.14.webp"),
    ("11.04.2025", "Luca v/d Hombergh All Night Long", "Foodhall MOUT", "Venlo", "Sold out", "luca.jpg"),
    ("08.11.2024", "Club Hacienda", "Foodhall MOUT", "Venlo", "Sold out", "image00012.webp"),
    ("01.08.2024", "Solar Weekend Festival", "Maasplassen", "Roermond", "", "cover-solar-1-.webp"),
    ("20.07.2024", "Club Hacienda // Sunset Sail", "Venlo", "Venlo", "Sold out", "cover-foto-sunset-venlo.webp"),
    ("19.07.2024", "Club Hacienda w/ Grail // Sunset Sail", "Maastricht", "Maastricht", "", "coverfoto-sunset-maastricht.webp"),
    ("15.07.2024", "Club Hacienda", "Club Novia", "Nijmegen", "Sold out", "cover-foto-novia.webp"),
    ("05–06.07.2024", "Stereo Sunday Festival", "Julianapark", "Venlo", "", "cover-stereo-2024-1-1-.webp"),
    ("05.04.2024", "Club Hacienda", "Foodhall MOUT", "Venlo", "Sold out", "20240405-club-hacienda-riannenijsen-8b9a9629-lr.webp"),
    ("15.09.2023", "Club Hacienda", "Foodhall MOUT", "Venlo", "Sold out", "20230915-club-hacienda-riannenijsen-0c5a4654-lr.webp"),
    ("05–06.07.2023", "Stereo Sunday Festival", "Julianapark", "Venlo", "", "20230630_2231_stereo23_stefgeraets_032.webp"),
    ("13.05.2023", "Club Hacienda", "Atlantic Club", "Barcelona", "", "captura-de-pantalla-2022-02-25-a-las-13.19.52.webp"),
]
cities = ["Venlo", "Amsterdam", "Maastricht", "Barcelona", "Nijmegen", "Roermond", "Niederrhein"]
rows, year = [], None
for d, n, ven, city, st, img in EDITIONS:
    y = d[-4:]
    if y != year:
        rows.append(f'<div class="ed-year">{y}</div>')
        year = y
    src = f"{SB}/{img}"
    so = ' so' if st else ''
    rows.append(f'''<div class="ed" data-city="{city}" data-img="{src}">
      <span class="mono">{d}</span><span class="name">{n}</span><span class="mono ven">{ven}</span><span class="mono city">{city}</span><span class="mono st{so}">{st or "Edition"}</span>
      <div class="thumb"><img src="{src}" alt="{n}" loading="lazy"></div>
    </div>''')
btns = '<button class="on" data-city="all">All</button>' + ''.join(f'<button data-city="{c}">{c}</button>' for c in cities)
page("last-editions", "Last editions — Club Hacienda", "Every Club Hacienda edition since 2019: Venlo, Amsterdam, Maastricht, Barcelona and more.", "editions", f"""
  <section class="page-hero">
    <div class="meta mono"><span>Groovy since 2019</span><span>{len(EDITIONS)} editions · 7 cities</span></div>
    <h1 class="page-title">Last<br>editions</h1>
  </section>
  <div class="filters">{btns}<span class="count mono"></span></div>
  <section class="ed-list">
    {''.join(rows)}
  </section>
  <div class="cursor-preview"><img alt=""></div>
""")

# ------------------------------------------------------------------
# Events
page("events", "Events — Club Hacienda", "Upcoming Club Hacienda events.", "events", f"""
  <section class="page-hero dark">
    <div class="meta mono"><span>Upcoming</span><span>1 event</span></div>
    <h1 class="page-title">Events</h1>
  </section>
  <section class="feature">
    <a class="feature-img" href="../festival-2027/"><img src="{MEDIA}/festival-2027/hero-trap.webp" alt="Club Hacienda Festival crowd"></a>
    <div class="feature-body">
      <div>
        <span class="mono">Next up · Edition No. 3</span>
        <h2 class="h-xl" style="margin-top:18px">Club Hacienda Festival 2027</h2>
      </div>
      <p class="h-m" style="max-width:24ch">The Third One. Three stages, a new courtyard and one extra hour of music.</p>
      <div class="kv">
        <span class="mono">Date</span><span class="h-m">17.07.2027</span>
        <span class="mono">Hours</span><span class="h-m">13:00–01:00</span>
        <span class="mono">Location</span><span class="h-m">Stadion VVV-Venlo</span>
      </div>
      <div style="display:flex;gap:8px;flex-wrap:wrap">
        <a class="pill dark" href="../festival-2027/#tickets">Tickets</a>
        <a class="pill dark" href="../festival-2027/">View event</a>
      </div>
    </div>
  </section>
  <section class="split">
    <div class="tile dark" style="min-height:40vw">
      <span class="mono">More dates</span>
      <p class="h-l">New club nights are announced to the Familia first.</p>
    </div>
    <div class="tile dark" style="min-height:40vw;background:var(--dark-2)">
      <span class="mono">Stay in the loop</span>
      <form class="signup">
        <label for="nl">Subscribe to the Familia</label>
        <div class="field"><input id="nl" type="email" placeholder="Enter your email" required><button type="submit">Subscribe</button></div>
        <a class="mono u" style="margin-top:14px" href="{WA}">Or join the WhatsApp community →</a>
      </form>
    </div>
  </section>
  <section class="rows">
    <div class="rows-head"><h2 class="h-l">Recently</h2><a class="mono u" href="../last-editions/">All last editions</a></div>
    <a class="row" href="../last-editions/"><span class="mono">28.11.2026</span><span class="name">Club Hacienda × Luca v/d Hombergh</span><span class="mono loc">Kazerneterrein Venlo</span><span class="mono status">Sold out</span></a>
    <a class="row" href="../last-editions/"><span class="mono">25.10.2026</span><span class="name">Club Hacienda × STRAAL (ADE)</span><span class="mono loc">DB55 Amsterdam</span><span class="mono status">Sold out</span></a>
    <a class="row" href="../last-editions/"><span class="mono">05.09.2026</span><span class="name">Club Hacienda Summer Closing</span><span class="mono loc">Blaue Lagune</span><span class="mono status">Edition</span></a>
  </section>
""")

# ------------------------------------------------------------------
# Our story
page("our-story", "Our story — Club Hacienda", "Club Hacienda is building a familia for house music, dancing and celebrating life.", "story", f"""
  <section class="page-hero img">
    <img src="{MEDIA}/beeld/club-hacienda-our-story-1.webp" alt="Club Hacienda">
    <div class="meta mono"><span>Our story</span><span>Groovy since 2019</span></div>
    <h1 class="page-title">Our<br>story</h1>
  </section>
  <section class="statement">
    <span class="mono">We are building a community</span>
    <p class="h-xl reveal">for music, dancing and celebrating life.</p>
  </section>
  <section class="split">
    <div class="tile light" style="background:var(--light-2)">
      <span class="mono">More than a party</span>
      <p class="h-m" style="max-width:28ch">Club Hacienda is so much more than just a place to party. We’re building a familia of like-minded people who share a love for house music and embrace the celebration of life.</p>
    </div>
    <div class="tile light" style="background:var(--light-2)">
      <span class="mono">A home</span>
      <p class="h-m" style="max-width:28ch">Passion for music, the energy of dance and the joy of connection come together. A home for dreamers, dancers and joy seekers.</p>
    </div>
  </section>
  <section class="story-imgs">
    <figure><img src="{MEDIA}/beeld/club-hacienda-our-story-2.webp" alt="Club Hacienda" loading="lazy"></figure>
    <figure><img src="{MEDIA}/beeld/club-hacienda-our-story-3.webp" alt="Club Hacienda" loading="lazy"></figure>
    <figure><img src="{MEDIA}/festival-2027/wall-06.webp" alt="Dancers in front of the stage" loading="lazy"></figure>
  </section>
  <section class="timeline">
    <div class="rows-head"><h2 class="h-xl">Our journey</h2><span class="mono">Step by step</span></div>
    <div class="tl"><span class="yr">2019</span><div><p>A simple idea: a place to escape the daily hustle and lose yourself in an enchanting, unique surrounding.</p><span class="mono">Venlo</span></div></div>
    <div class="tl"><span class="yr">2023</span><div><p>Club nights at Foodhall MOUT, Stereo Sunday Festival and a first edition abroad.</p><span class="mono">Venlo · Barcelona</span></div></div>
    <div class="tl"><span class="yr">2024</span><div><p>Sunset Sails, Solar Weekend and new nights in Maastricht and Nijmegen.</p><span class="mono">Venlo · Maastricht · Nijmegen · Roermond</span></div></div>
    <div class="tl"><span class="yr">2025</span><div><p>The first Club Hacienda Festival, Chris Stussy at Complex and an ADE special.</p><span class="mono">Venlo · Maastricht · Amsterdam · Barcelona</span></div></div>
    <div class="tl"><span class="yr">2026</span><div><p>Festival No. 2, Summer Closing in Germany and a sold-out ADE night at DB55.</p><span class="mono">Venlo · Amsterdam · Niederrhein · Barcelona</span></div></div>
    <div class="tl"><span class="yr">2027</span><div><p>The Third One: three stages, a new courtyard and one extra hour of music.</p><span class="mono"><a class="u" href="../festival-2027/">Festival 2027 →</a></span></div></div>
  </section>
  <section class="split">
    <a class="tile" href="../contact/"><img src="{MEDIA}/festival-2027/wall-02.webp" alt="DJs laughing behind the decks" loading="lazy"><span class="tile-label mono">Get in contact</span><div class="tile-text h-l u">Say hola</div></a>
    <a class="tile" href="../last-editions/"><img src="{MEDIA}/festival-2027/wall-05.webp" alt="Visitors between the containers" loading="lazy"><span class="tile-label mono">Archive</span><div class="tile-text h-l u">Last editions</div></a>
  </section>
""")

# ------------------------------------------------------------------
# Merch
page("merch", "Merch — Club Hacienda", "Limited Club Hacienda merch collection, inspired by Venlo.", "merch", f"""
  <section class="page-hero img">
    <img src="{MEDIA}/beeld/merch.webp" alt="Club Hacienda merch">
    <div class="meta mono"><span>Limited edition collection</span><span>Pre-order now</span></div>
    <h1 class="page-title">Merch</h1>
  </section>
  <section class="statement">
    <span class="mono">Home is more than a place</span>
    <p class="h-xl reveal">Inspired by the city where it all began.</p>
  </section>
  <section class="products">
    <div class="product"><div class="pimg"><img src="{MEDIA}/beeld/shoot-merch-v-post-carrou-08.webp" alt="Club Hacienda T-shirt" loading="lazy"></div><div class="pbody"><span class="h-m">T-Shirt</span><span class="mono">€39.95</span></div></div>
    <div class="product"><div class="pimg"><img src="{MEDIA}/beeld/merch.webp" alt="Club Hacienda Longsleeve" loading="lazy"></div><div class="pbody"><span class="h-m">Longsleeve</span><span class="mono">€49.95</span></div></div>
    <div class="product"><div class="pimg"><img src="{MEDIA}/beeld/hacienda-bag.webp" alt="Club Hacienda merch campaign in Venlo" loading="lazy"></div><div class="pbody"><span class="h-m">Campaign</span><span class="mono">Shot in Venlo</span></div></div>
  </section>
  <section class="split">
    <div class="tile dark" style="min-height:36vw">
      <span class="mono">Made in Venlo</span>
      <p class="h-m" style="max-width:30ch">Created with local creatives, makers and members of the Familia. From the subtle Venlo V in the neck label to the campaign shot in our favourite local spots.</p>
    </div>
    <div class="tile light">
      <span class="mono">Only a limited number of tees and longsleeves</span>
      <p class="h-l">Available at the festival or through pre-order.</p>
      <a class="pill dark" style="align-self:flex-start" href="https://www.club-hacienda.com/festival-merchandise">Pre-order</a>
    </div>
  </section>
  <section class="acc">
    <div class="acc-group">
      <h2 class="h-m">Merch FAQ</h2>
      <div>
        <details><summary>How does pre-ordering work?</summary><p>Fill in the pre-order form with your item, size and contact details. We’ll get back to you with payment and collection info.</p></details>
        <details><summary>When will I receive my order?</summary><p>Pre-orders are collected at Club Hacienda Festival. Can’t make it? Message us on Instagram and we’ll sort out another way.</p></details>
        <details><summary>Can I also buy merch at the festival?</summary><p>Yes, while stock lasts. Want to be sure of your size? Pre-order.</p></details>
      </div>
    </div>
  </section>
""")

# ------------------------------------------------------------------
# FAQ
page("faq", "FAQ — Club Hacienda", "All questions answered: tickets, sealed tickets and TicketSwap.", "faq", """
  <section class="page-hero">
    <div class="meta mono"><span>All questions answered</span><span>Tickets · Sealed tickets · TicketSwap</span></div>
    <h1 class="page-title">FAQ</h1>
  </section>
  <section class="acc">
    <div class="acc-group">
      <h2 class="h-m">Tickets</h2>
      <div>
        <details><summary>I have lost my ticket</summary><p>No stress. You can look up your tickets yourself with the ticket finder of our ticket partner Eventix.</p></details>
        <details><summary>How do I change the name on my ticket?</summary><p>Typed the wrong name? You can change the name on a ticket yourself with the name-change tool of our ticket partner.</p></details>
      </div>
    </div>
    <div class="acc-group">
      <h2 class="h-m">Sealed tickets</h2>
      <div>
        <details><summary>What are Sealed Tickets?</summary><p>Tickets you have bought but can’t download straight away. Eventix works with Club Hacienda to prevent fraud and unfair ticket trading.</p></details>
        <details><summary>Why are Sealed Tickets used?</summary><p>To stop black-market resale and counterfeit tickets. Because tickets only unlock shortly before the event, they can’t be resold at inflated prices.</p></details>
        <details><summary>When can I download my tickets?</summary><p>Shortly before the event begins.</p></details>
      </div>
    </div>
    <div class="acc-group">
      <h2 class="h-m">TicketSwap</h2>
      <div>
        <details><summary>Can’t make it?</summary><p>TicketSwap is our official resale partner. Sell your ticket there to another fan, safely and at a fair price.</p></details>
        <details><summary>The event is sold out, how do I find a ticket?</summary><p>Look for resale tickets on TicketSwap, where fans sell tickets to other fans.</p></details>
        <details><summary>Is TicketSwap safe?</summary><p>TicketSwap has measures in place to keep buying and selling safe. Their Help Center explains how it works.</p></details>
        <details><summary>More questions?</summary><p>Check the TicketSwap Help Center, or <a href="../contact/">get in contact</a> with us.</p></details>
      </div>
    </div>
  </section>
""")

# ------------------------------------------------------------------
# Contact
page("contact", "Contact — Club Hacienda", "Get in contact with Club Hacienda / Hacienda Events.", "contact", f"""
  <section class="page-hero dark">
    <div class="meta mono"><span>Get in contact</span><span>Hacienda Events</span></div>
    <h1 class="page-title">Say<br>hola</h1>
  </section>
  <section class="statement">
    <span class="mono">Email</span>
    <a class="mail" href="mailto:info@club-hacienda.com">info@club-hacienda.com</a>
  </section>
  <section class="rows big-links" style="padding-top:clamp(40px,6vw,90px);padding-bottom:clamp(40px,6vw,90px)">
    <a href="{WA}"><span>WhatsApp community</span><span class="mono">Join →</span></a>
    <a href="https://www.instagram.com/club.hacienda/"><span>Instagram</span><span class="mono">@club.hacienda</span></a>
    <a href="https://www.tiktok.com/@club.hacienda"><span>TikTok</span><span class="mono">@club.hacienda</span></a>
    <a href="https://www.youtube.com/@CLUB.HACIENDA"><span>YouTube</span><span class="mono">Sets & aftermovies</span></a>
    <a href="https://www.linkedin.com/company/hacienda-events/"><span>LinkedIn</span><span class="mono">Hacienda Events</span></a>
    <a href="../faq/"><span>FAQ</span><span class="mono">Tickets & more</span></a>
  </section>
""", word="Say hola")

print("built")
