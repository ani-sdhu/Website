#!/usr/bin/env python3
"""Builds the site: one HTML file per menu item, sharing one header, menu, footer,
and R console. Edit the text in this file, then run from the repository root:

    python3 tools/build_pages.py

The pages are written to the repository root (index.html, research.html, ...).
"""
import sys, os

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

# Every CV link carries a short fingerprint of the PDF (files/cv.pdf?v=...), so a new
# CV gets a new link and browsers and GitHub Pages cannot keep serving an old copy.
import hashlib
_cv = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "files", "cv.pdf")
CV_LINK = "files/cv.pdf?v=" + hashlib.sha256(open(_cv, "rb").read()).hexdigest()[:10] if os.path.exists(_cv) else "files/cv.pdf"
SITE = "https://ani-sdhu.github.io/Website/"

PAGES = [  # (file, menu label, colour key, <title> suffix, description)
    ("index.html",     "home",      "description", "Political Science, University of Georgia",
     "Anitesh Sandhu is a Ph.D. student in Political Science and International Affairs at the University of Georgia. He studies natural gas price volatility and state public service commissions."),
    ("research.html",  "research",  "research",  "Research",
     "Research by Anitesh Sandhu on natural gas price volatility, state utility commissions, and strategic rhetoric."),
    ("projects.html",  "projects",  "projects",  "Projects",
     "Data products by Anitesh Sandhu, including GridTranslate, a crosswalk of U.S. balancing authorities."),
    ("teaching.html",  "teaching",  "teaching",  "Teaching",
     "Teaching by Anitesh Sandhu at the University of Georgia."),
    ("education.html", "education", "education", "Education",
     "Education of Anitesh Sandhu: Ph.D., M.I.P., and B.S. at the University of Georgia."),
    ("industry.html",  "industry",  "industry",  "Industry",
     "Energy industry experience of Anitesh Sandhu: LNG and oil market risk, and land drilling rig refurbishment."),
    ("contact.html",   "contact",   "contact",   "Contact",
     "How to contact Anitesh Sandhu."),
]


def head(file, suffix, desc):
    title = "Anitesh Sandhu | " + suffix
    url = SITE + ("" if file == "index.html" else file)
    return f'''<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <script>
    try {{ if (localStorage.getItem("theme") === "dark") document.documentElement.setAttribute("data-theme", "dark"); }} catch (e) {{}}
  </script>
  <meta name="theme-color" content="#ffffff">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/img/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Anitesh Sandhu, Ph.D. student in Political Science and International Affairs at the University of Georgia.">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{url}">
  <link rel="preload" href="assets/fonts/hubot-sans-600.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/nimbus-sans-400.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/style.css">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23276dc3'/%3E%3Cpath d='M6 23c5-9 15-9 20 0' fill='none' stroke='%23fff' stroke-width='2.5' stroke-linecap='round'/%3E%3Cpath d='M6 8v15M26 8v15' stroke='%23fff' stroke-width='2.5' stroke-linecap='round'/%3E%3C/svg%3E">
</head>
'''


def menu(current):
    items = []
    for f, label, c, _, _ in PAGES:
        cur = ' aria-current="page"' if f == current else ""
        items.append(f'        <li><a href="{f}" data-c="{c}"{cur}>{label}</a></li>')
    return '''  <a class="skip" href="#main">Skip to content</a>

  <div class="powerline" id="powerline" aria-hidden="true"></div>

  <nav class="navbar" aria-label="Site">
    <div class="wrap navbar-inner">
      <ul>
''' + "\n".join(items) + '''
      </ul>
      <p class="nav-tools">
        <button type="button" class="text-btn" data-theme-toggle>Dark theme</button>
        <button type="button" class="text-btn console-open" data-console-open aria-controls="console" aria-expanded="false">R console</button>
      </p>
    </div>
  </nav>
'''


FOOT = '''
  <footer class="foot wrap">
    <p>&copy; 2026 Anitesh Sandhu<span id="updated"></span></p>
    <p><a href="files/cv.pdf">CV (PDF)</a></p>
  </footer>

  <div class="console" id="console" role="region" aria-label="R console" hidden>
    <div class="console-inner">
      <div class="console-head">
        <span>Console</span>
        <button type="button" class="console-close" id="console-close">Close</button>
      </div>
      <div class="console-scroll" id="console-scroll">
        <div class="console-out" id="console-out" role="log" aria-live="polite"></div>
        <form class="console-line" id="console-form" autocomplete="off">
          <label for="console-input"><span aria-hidden="true">&gt;</span><span class="sr-only">R command</span></label>
          <input id="console-input" type="text" spellcheck="false" autocapitalize="off" autocorrect="off">
        </form>
      </div>
    </div>
  </div>

  <script src="assets/js/site.js"></script>
</body>
</html>
'''


def page_head(color, eyebrow, title, deck):
    # With no headline, the label itself becomes the page's h1.
    if title:
        top = f'''      <p class="eyebrow">{eyebrow}</p>
      <h1>{title}</h1>'''
    else:
        top = f'''      <h1 class="eyebrow">{eyebrow}</h1>'''
    return f'''    <header class="page-head" style="--sec: var(--c-{color})">
{top}
      <p class="deck">{deck}</p>
    </header>
'''


BODY = {}

BODY["index.html"] = '''  <main id="main" class="landing wrap">
    <div class="landing-text">
      <h1>Anitesh Sandhu</h1>
      <p class="role">Ph.D. student, Political Science and International Affairs<span class="sep" aria-hidden="true"> &middot; </span><br class="br-sm">University of Georgia</p>
      <p class="lede">I study natural gas price volatility and how the state regulators who set utility rates make their decisions. I use time-series volatility models, vote-level regression, and text analysis.</p>
      <p class="intro">I am a first-year Ph.D. student on the methodology track and an Energy Analyst at UGA&rsquo;s Benson-Bertsch Center for International Trade and Security. I have also worked in the energy industry, on LNG and oil market risk and on a land drilling rig refurbishment project.</p>
    </div>
    <aside class="landing-side" aria-label="Photo and contact">
      <img class="portrait" src="assets/img/headshot.jpg" alt="Portrait of Anitesh Sandhu" width="260" height="260">
      <dl class="contact-card">
        <div><dt>Email</dt><dd><a href="mailto:as43537@uga.edu">as43537@uga.edu</a></dd></div>
        <div><dt>CV</dt><dd><a href="files/cv.pdf">Download (PDF)</a></dd></div>
        <div><dt>GitHub</dt><dd><a href="https://github.com/ani-sdhu">ani-sdhu</a></dd></div>
        <div><dt>LinkedIn</dt><dd><a href="https://www.linkedin.com/in/anisandhu/">anisandhu</a></dd></div>
      </dl>
    </aside>
  </main>
'''

BODY["research.html"] = '''  <main id="main" class="page wrap">
''' + page_head("research", "Research", "How energy markets and their regulators behave",
                "I study how natural gas prices respond to weather shocks and how the state commissions that set utility rates make their decisions.") + '''
    <section class="box box-split" aria-labelledby="h-pos">
      <div class="box-label">
        <h2 class="kicker" id="h-pos">Current position</h2>
        <p class="note">University of Georgia<br>Aug. 2025 to present</p>
      </div>
      <div>
        <p class="work-title">Energy Analyst, Benson-Bertsch Center for International Trade and Security</p>
        <p>I build price forecasting models, R tools for collecting EIA data, a pipeline that maps electricity sources for U.S. military installations, and a scraper for state energy legislation. I also write two-page briefs on energy resources for general audiences.</p>
      </div>
    </section>

    <h2 class="kicker">In progress</h2>
    <div class="papers">
      <article class="paper box">
        <p class="status">In progress</p>
        <h3>Partisanship and decision-making on state public service commissions</h3>
        <dl class="abstract">
          <div><dt>Question</dt><dd>Does partisanship shape how state utility commissioners vote?</dd></div>
          <div><dt>Data</dt><dd>Commissioner votes from three kinds of commission: elected partisan, appointed with party-balance rules, and appointed without them.</dd></div>
          <div><dt>Method</dt><dd>Vote-level regression with vote fixed effects to estimate the partisan gap.</dd></div>
        </dl>
      </article>
      <article class="paper box">
        <p class="status">In progress</p>
        <h3>Weather shocks and natural gas price volatility: a five-state panel</h3>
        <dl class="abstract">
          <div><dt>Question</dt><dd>How do weather surprises move the volatility of natural gas prices?</dd></div>
          <div><dt>Data</dt><dd>Delaware, Florida, Georgia, Maryland, and Ohio, with heating and cooling degree day surprises and daily Henry Hub spot prices.</dd></div>
          <div><dt>Method</dt><dd>EGARCH and EGARCH-X models with weather as an exogenous regressor, and a companion HAR-RV model.</dd></div>
        </dl>
      </article>
      <article class="paper box">
        <p class="status">In progress</p>
        <h3>The strategic deployment of rhetoric by states</h3>
        <dl class="abstract">
          <div><dt>Question</dt><dd>Does the way states use rhetoric strategically help predict political violence?</dd></div>
          <div><dt>Presented</dt><dd>Southeast Undergraduate Research Conference, Athens, GA, 2023.</dd></div>
        </dl>
      </article>
    </div>

    <div class="split">
      <section aria-labelledby="h-cap">
        <h2 class="kicker" id="h-cap">Master&rsquo;s capstone</h2>
        <p class="work-title">The Impact of Communication on U.S.-Saudi Gas Market Shock and Interaction</p>
        <p class="note">Master of International Policy, University of Georgia, 2026</p>

        <h2 class="kicker" id="h-rep">Policy reports</h2>
        <ul class="refs">
          <li>&ldquo;V for Voting: An Analysis of Democratic Backsliding in South America.&rdquo; U.S. Department of State, Foreign Service Institute, 2024.</li>
          <li>&ldquo;DPRK: Forced Labor and Supply Chain Analysis.&rdquo; U.S. Department of State, Bureau of East Asian and Pacific Affairs, 2024.</li>
        </ul>
      </section>
      <section id="methods" aria-labelledby="h-methods" class="box">
        <h2 class="kicker" id="h-methods">Methods and data</h2>
        <dl class="table">
          <div><dt>Volatility</dt><dd>EGARCH, EGARCH-X, HAR-RV</dd></div>
          <div><dt>Regression</dt><dd>Panel regression with fixed effects</dd></div>
          <div><dt>Text</dt><dd>Natural language processing</dd></div>
          <div><dt>Data</dt><dd>EIA (API v2, SEDS), BEA, Census, FRED, NOAA/NCEI</dd></div>
          <div><dt>Software</dt><dd>R, Python, Quarto, LaTeX</dd></div>
        </dl>
      </section>
    </div>

  </main>
'''

BODY["projects.html"] = '''  <main id="main" class="page wrap">
''' + page_head("projects", "Projects", "Tools for working with energy data",
                "Datasets and applications I have built to make public energy data easier to join, explore, and use in research.") + '''
    <div class="features">
      <article class="feature">
        <p class="figure"><span class="num">10,000+</span><span class="unit">links between balancing authorities, regions, and counties</span></p>
        <div>
          <h2><a href="https://github.com/ani-sdhu/Grid-Translate">GridTranslate</a></h2>
          <p class="note">Crosswalk dataset</p>
          <p>Grid data is reported by balancing authority, reliability oversight is organized by NERC Regional Entity, and most social science data is reported by county. GridTranslate links each balancing authority to its regional entity and to the counties it serves, so grid data can be joined to economic and political data.</p>
          <p class="more"><a href="https://github.com/ani-sdhu/Grid-Translate">View on GitHub</a></p>
        </div>
      </article>
      <article class="feature">
        <p class="figure"><span class="num">EIA + FRED</span><span class="unit">energy and economic series in one place</span></p>
        <div>
          <h2>Energy and Economic Data Explorer</h2>
          <p class="note">Dash and Plotly application, Hugging Face Spaces</p>
          <p>A web application that combines U.S. Energy Information Administration and Federal Reserve Economic Data series for the Benson-Bertsch Center&rsquo;s energy research program.</p>
        </div>
      </article>
    </div>
  </main>
'''

BODY["teaching.html"] = '''  <main id="main" class="page wrap">
''' + page_head("teaching", "Teaching", "Teaching American Government",
                "I am a teaching assistant at the University of Georgia, where I lead breakout sessions for an introductory course.") + '''
    <article class="course">
      <p class="course-code">POLS 1101</p>
      <div>
        <h2>American Government</h2>
        <dl class="table">
          <div><dt>Role</dt><dd>Teaching assistant</dd></div>
          <div><dt>Term</dt><dd>Fall 2026</dd></div>
          <div><dt>Instructor</dt><dd>Dr. Michael Lynch</dd></div>
          <div><dt>Institution</dt><dd>University of Georgia</dd></div>
          <div><dt>What I do</dt><dd>Lead breakout sessions</dd></div>
          <div><dt>Training</dt><dd>GradTeach Certificate, Center for Teaching and Learning</dd></div>
        </dl>
      </div>
    </article>
  </main>
'''

BODY["education.html"] = '''  <main id="main" class="page wrap">
''' + page_head("education", "Education", None,
                "I completed the B.S. and the Master of International Policy together through UGA&rsquo;s Double Dawgs program, and began the Ph.D. in 2026.") + '''
    <ol class="timeline">
      <li>
        <p class="when">2026 to 2031</p>
        <div><h2>Ph.D., Political Science and International Affairs</h2><p class="note">University of Georgia, expected 2031</p><p>Methodology track, energy emphasis.</p></div>
      </li>
      <li>
        <p class="when">2026</p>
        <div><h2>Master of International Policy, Honors</h2><p class="note">University of Georgia</p><p>Capstone: <em>The Impact of Communication on U.S.-Saudi Gas Market Shock and Interaction.</em></p></div>
      </li>
      <li>
        <p class="when">2025</p>
        <div><h2>B.S., Political Science and International Affairs</h2><p class="note">University of Georgia, <em>cum laude</em></p></div>
      </li>
    </ol>

    <section class="certs" aria-labelledby="h-certs">
      <h2 class="kicker" id="h-certs">Certificates</h2>
      <dl class="table">
        <div><dt>2027, expected</dt><dd>Certificate in Data Analysis and Policy, University of Georgia</dd></div>
        <div><dt>Teaching</dt><dd>GradTeach Certificate, Center for Teaching and Learning, University of Georgia</dd></div>
      </dl>
    </section>
    <p class="more"><a href="files/cv.pdf">Full CV (PDF)</a></p>
  </main>
'''

BODY["industry.html"] = '''  <main id="main" class="page wrap">
''' + page_head("industry", "Industry", "Work in the energy industry",
                "Alongside my studies I have worked on the commercial side of energy, in oil and LNG markets and on drilling equipment.") + '''
    <div class="features">
      <article class="feature">
        <p class="figure"><span class="num">LNG + oil</span><span class="unit">market risk, export controls, and contracts</span></p>
        <div>
          <h2>Scanoleum</h2>
          <p class="note">Milpitas, CA &middot; 2020 to present</p>
          <p>I advise on LNG and oil market risk, export controls, and commercial contracts.</p>
        </div>
      </article>
      <article class="feature">
        <p class="figure"><span class="num">11</span><span class="unit">land drilling rigs refurbished</span></p>
        <div>
          <h2>Phronteseas</h2>
          <p class="note">Project engineer &middot; 2023</p>
          <p>I worked on the refurbishment of 11 land drilling rigs, rated 750 to 2,000 horsepower, for Kuwait Drilling Company, handling specifications, data visualization, and contract review with vendors and manufacturers.</p>
        </div>
      </article>
    </div>
  </main>
'''

BODY["contact.html"] = '''  <main id="main" class="page wrap">
''' + page_head("contact", "Contact", "Get in touch",
                "Email is the quickest way to reach me.") + '''
    <p class="contact-big"><a href="mailto:as43537@uga.edu">as43537@uga.edu</a></p>
    <dl class="table contact-table">
      <div><dt>CV</dt><dd><a href="files/cv.pdf">Download the full CV (PDF)</a></dd></div>
      <div><dt>GitHub</dt><dd><a href="https://github.com/ani-sdhu">github.com/ani-sdhu</a></dd></div>
      <div><dt>LinkedIn</dt><dd><a href="https://www.linkedin.com/in/anisandhu/">linkedin.com/in/anisandhu</a></dd></div>
      <div><dt>Address</dt><dd>University of Georgia, Athens, GA</dd></div>
    </dl>
  </main>
'''

os.makedirs(OUT, exist_ok=True)
for f, label, c, suffix, desc in PAGES:
    html = head(f, suffix, desc) + '<body class="pg-' + c + '">\n' + menu(f) + "\n" + BODY[f] + FOOT
    html = html.replace('href="files/cv.pdf"', 'href="' + CV_LINK + '"')
    assert "—" not in html, f + " has an em dash"
    open(os.path.join(OUT, f), "w").write(html)
print("built", len(PAGES), "pages")
