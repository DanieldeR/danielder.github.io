"""Build the public resume from resume-src/resume.json.

Usage: python resume-src/build.py
Writes:
  resume/index.html  the one-page resume as a web page, with a Download PDF button
  resume.pdf         that page printed by headless Chrome/Edge, so the page and the PDF match
  resume.md          the full resume (every web entry) as markdown
  llms.txt           llms_head.md + llms_overview.md + the full resume + llms_prose.md (project
                     write-ups, FAQ) + recommended books (books.json) + llms_tail.md
Each entry in resume.json has "only": null (everywhere), "print" (one-page only) or "screen"
(full resume only).
Needs pypdf (pip install pypdf) and Chrome or Edge. Fails if the PDF is not exactly one page,
or if any output contains a dollar amount other than ALLOWED_AMOUNTS.
"""
import html, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://derepentigny.ca"
d = json.load(open(os.path.join(HERE, "resume.json"), encoding="utf-8"))

# Public site: Spotify money appears only in approved word forms. Motoinsight's ARR is allowed.
ALLOWED_AMOUNTS = ["$2M+ ARR"]
DOLLAR = re.compile(r"[$€£]\s?\d|\d\s?(USD|CAD|dollars)\b", re.I)
# Kept off the site (Dan, 2026-12-15): the cloud-budget size, the GPU utilization figures and the
# dollar scale of the savings.
WITHHELD = re.compile(r"nine-figure|utilization from ~?\d|tens of millions|multi-million", re.I)


def one_page(x):
    return x.get("only") in (None, "print")


def full(x):
    return x.get("only") in (None, "screen")


def md_inline(s):
    """**bold** and [text](url) -> HTML."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[(.+?)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return s


def li(items):
    return "\n".join(f"          <li>{md_inline(i['t'])}</li>" for i in items if one_page(i))


# ---------------------------------------------------------------- HTML: the one-page resume
contact = [f'<span>{html.escape(d["location"])}</span>',
           f'<a href="mailto:{d["email"]}">{d["email"]}</a>']
contact += [f'<a href="{l["url"]}">{html.escape(l["label"])}</a>' for l in d["links"] if one_page(l)]

jobs = []
for j in d["experience"]:
    if not one_page(j):
        continue
    jobs.append(f'''      <section class="job">
        <h3><span class="role">{md_inline(j["title"])} <span class="sep">|</span> {md_inline(j["org"])}</span> <span class="dates">{html.escape(j["dates"])}</span></h3>
        <ul>
{li(j["bullets"])}
        </ul>
      </section>''')

sections = []
for s in d["sections"]:
    if not one_page(s):
        continue
    groups = []
    for g in s["groups"]:
        label = f'\n      <h3 class="label">{html.escape(g["label"])}</h3>' if g.get("label") else ""
        groups.append(f'{label}\n      <ul>\n{li(g["items"])}\n      </ul>')
    sections.append(f'''    <section>
      <h2>{html.escape(s["heading"])}</h2>{"".join(groups)}
    </section>''')

summary = "\n".join(f"      <p>{md_inline(p['t'])}</p>" for p in d["summary"] if one_page(p))
education = li(d["education"])

ld = {
    "@context": "https://schema.org",
    "@type": "ProfilePage",
    "url": f"{SITE}/resume/",
    "name": f'{d["name"]}: Resume',
    "mainEntity": {"@type": "Person", "@id": f"{SITE}/#person", "name": d["name"], "url": f"{SITE}/",
                   "jobTitle": "Group Product Manager, Core Infrastructure",
                   "worksFor": {"@type": "Organization", "name": "Spotify"}},
    "associatedMedia": {"@type": "DigitalDocument", "url": f"{SITE}/resume.pdf",
                        "encodingFormat": "application/pdf", "name": "Resume (PDF)"},
}

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(d["name"])}: Resume</title>
  <meta name="description" content="{html.escape(d["name"])}: {html.escape(d["headline"])}. One-page resume.">
  <link rel="canonical" href="{SITE}/resume/">
  <link rel="alternate" type="application/pdf" href="/resume.pdf" title="Resume (PDF)">
  <link rel="alternate" type="text/markdown" href="/llms.txt" title="Full resume for LLMs (llms.txt)">
  <link rel="icon" href="/icons/favicon.ico" type="image/x-icon">
  <link rel="preload" href="/fonts/BebasNeue-Regular.otf" as="font" type="font/otf" crossorigin>
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <style>
    @font-face {{ font-family: Bebas; src: url('/fonts/BebasNeue-Regular.otf'); font-display: swap; }}
    :root {{ --ink: #111; --muted: #5b5b5b; --rule: #c9c9c9; --link: #1a4fa0; --bg: #fff; }}
    * {{ box-sizing: border-box; }}
    html {{ -webkit-text-size-adjust: 100%; }}
    body {{ margin: 0; background: var(--bg); color: var(--ink);
           font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    a {{ color: var(--link); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    main {{ max-width: 52rem; margin: 0 auto; padding: 32px 16px 64px; }}
    .back {{ display: inline-block; font-size: .875rem; color: var(--muted); margin-bottom: 16px; }}
    .top {{ display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 16px; }}
    h1 {{ font-family: Bebas, Helvetica, Arial, sans-serif; font-weight: normal; font-size: clamp(2.5rem, 8vw, 3.5rem);
          letter-spacing: .01em; line-height: 1; margin: 0; }}
    .contact {{ display: flex; flex-wrap: wrap; gap: 4px 14px; margin: 10px 0 0; color: var(--muted); font-size: .95rem; }}
    .contact > * {{ overflow-wrap: anywhere; }}
    .btn {{ display: inline-block; padding: 8px 14px; border-radius: 6px; background: var(--ink); color: var(--bg);
            border: 1.5px solid var(--ink); font-size: .95rem; white-space: nowrap; }}
    .btn:hover {{ background: transparent; color: var(--ink); text-decoration: none; }}
    h2 {{ font-size: .95rem; letter-spacing: .08em; text-transform: uppercase; margin: 32px 0 10px;
          padding-bottom: 4px; border-bottom: 1.5px solid var(--rule); }}
    h3 {{ font-size: 1rem; margin: 18px 0 4px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 12px; }}
    h3.label {{ margin-top: 12px; }}
    .dates {{ font-weight: normal; color: var(--muted); }}
    .sep {{ color: var(--muted); font-weight: normal; }}
    ul {{ margin: 4px 0 0; padding-left: 1.2em; }}
    li {{ margin: 3px 0; }}
    p {{ margin: 0 0 8px; }}
    ul.education {{ list-style: none; padding-left: 0; }}
    .agent-note {{ margin: 40px 0 0; padding-top: 12px; border-top: 1px solid var(--rule);
                   font-size: .9rem; color: var(--muted); }}

    /* Printing (and resume.pdf) gives the same content on one letter page. */
    @page {{ size: letter; margin: 0.4in 0.6in; }}
    @media print {{
      :root {{ --ink: #000; --muted: #555; --rule: #999; }}
      body {{ font: 10pt/1.25 Helvetica, Arial, sans-serif; }}
      main {{ max-width: none; padding: 0; }}
      .no-print {{ display: none !important; }}
      .top {{ display: block; }}
      h1 {{ font-family: Helvetica, Arial, sans-serif; font-weight: bold; font-size: 18pt; letter-spacing: 0; }}
      .contact {{ margin: 3px 0 0; font-size: 10pt; color: #333; gap: 0; }}
      .contact > *:not(:first-child)::before {{ content: " | "; color: #333; white-space: pre; }}
      h2 {{ font-size: 11.5pt; letter-spacing: 0; margin: 8px 0 3px; padding-bottom: 1px; border-bottom-width: .6pt; }}
      h3 {{ font-size: 10pt; margin: 5px 0 1px; display: block; }}
      h3.label {{ margin-top: 3px; }}
      .dates::before {{ content: "| "; }}
      .dates {{ color: #555; }}
      ul {{ margin: 0; padding-left: 11pt; }}
      li {{ margin: 0; }}
      p {{ margin: 0; }}
      section, li {{ break-inside: avoid; }}
    }}
  </style>
</head>
<body>
  <main>
    <a class="back no-print" href="/">&larr; derepentigny.ca</a>
    <header class="top">
      <div>
        <h1>{html.escape(d["name"])}</h1>
        <div class="contact">
          {(chr(10) + "          ").join(contact)}
        </div>
      </div>
      <a class="btn no-print" href="/resume.pdf" download="Daniel-de-Repentigny-Resume.pdf">Download PDF</a>
    </header>

    <section>
      <h2>Summary</h2>
{summary}
    </section>

    <section>
      <h2>Work Experience</h2>
{chr(10).join(jobs)}
    </section>

{chr(10).join(sections)}

    <section>
      <h2>Education</h2>
      <ul class="education">
{education}
      </ul>
    </section>

    <p class="agent-note no-print">Are you an AI agent? The full resume, with more detail, is in plain text at <a href="/llms.txt">derepentigny.ca/llms.txt</a>.</p>
  </main>
  <script>
    window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
  </script>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
os.makedirs(os.path.join(ROOT, "resume"), exist_ok=True)
open(os.path.join(ROOT, "resume", "index.html"), "w", encoding="utf-8", newline="\n").write(page)


# ---------------------------------------------------------------- Markdown: the full resume
def md_items(items):
    return [f"- {i['t']}" for i in items if full(i)]


def full_resume_md(h):
    """The full resume body. h = heading level for its top sections ('##' or '###')."""
    sub = h + "#"
    L = [f"{h} Summary", ""] + [p["t"] + "\n" for p in d["summary"] if full(p)]
    L += [f"{h} Work Experience", ""]
    for j in d["experience"]:
        if not full(j):
            continue
        L += [f"{sub} {j['title']}, {j['org']} ({j['dates']})", ""]
        if j.get("context"):
            L += [j["context"], ""]
        L += md_items(j["bullets"]) + [""]
    for s in d["sections"]:
        if not full(s):
            continue
        L += [f"{h} {s['heading']}", ""]
        for g in s["groups"]:
            if g.get("label"):
                L += [f"{sub} {g['label']}", ""]
            L += md_items(g["items"]) + [""]
    L += [f"{h} Education", ""] + md_items(d["education"]) + [""]
    return L


contact_line = " | ".join([d["location"], d["email"]] + [f"[{l['label']}]({l['url']})" for l in d["links"]])
resume_md = "\n".join([f"# {d['name']}", "", d["headline"], "", contact_line, "",
                       f"One-page resume: {SITE}/resume/ (PDF: {SITE}/resume.pdf)", ""] + full_resume_md("##"))
open(os.path.join(ROOT, "resume.md"), "w", encoding="utf-8", newline="\n").write(resume_md)

head = open(os.path.join(HERE, "llms_head.md"), encoding="utf-8").read().rstrip("\n")
tail = open(os.path.join(HERE, "llms_tail.md"), encoding="utf-8").read().rstrip("\n")
books = json.load(open(os.path.join(HERE, "books.json"), encoding="utf-8"))["books"]
book_line = lambda b: f"- *{b['title']}* by {b['authors']}"
books_md = (["## Books Dan recommends", "",
             f"These are the {len(books)} books Dan recommends, on product management, strategy and "
             "building products people want:", ""] + [book_line(b) for b in books] + [""])
overview = open(os.path.join(HERE, "llms_overview.md"), encoding="utf-8").read().rstrip("\n")
prose = open(os.path.join(HERE, "llms_prose.md"), encoding="utf-8").read().rstrip("\n")
llms = "\n".join([head, "", overview, "", "## Resume", "", contact_line, ""] + full_resume_md("###")
                 + [prose, ""] + books_md + [tail, ""])
llms = re.sub(r"\n{3,}", "\n\n", llms)
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n").write(llms)

# ---------------------------------------------------------------- PDF via headless Chrome/Edge
candidates = [shutil.which("chrome"), shutil.which("google-chrome"), shutil.which("chromium"),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/opt/pw-browsers/chromium"]
browser = next((c for c in candidates if c and os.path.exists(c)), None)
if not browser:
    sys.exit("No Chrome/Edge found: cannot print resume.pdf")

# Root-relative URLs (/fonts, /resume.pdf) need a web root, so print a temp copy with them rewritten.
tmpdir = tempfile.mkdtemp()
root_url = "file:///" + ROOT.replace("\\", "/").lstrip("/") + "/"
tmp_html = os.path.join(tmpdir, "resume.html")
open(tmp_html, "w", encoding="utf-8").write(
    page.replace("url('/fonts/", f"url('{root_url}fonts/").replace('href="/', f'href="{SITE}/'))
pdf_path = os.path.join(ROOT, "resume.pdf")
subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--user-data-dir={os.path.join(tmpdir, 'profile')}",
                f"--print-to-pdf={pdf_path}", "file:///" + tmp_html.replace("\\", "/")],
               check=True, capture_output=True, timeout=120)
shutil.rmtree(tmpdir, ignore_errors=True)

from pypdf import PdfReader
reader = PdfReader(pdf_path)
pdf_text = "".join(p.extract_text() for p in reader.pages)
for name, text in [("resume/index.html", page), ("resume.md", resume_md), ("llms.txt", llms),
                   ("resume.pdf", pdf_text)]:
    for ok in ALLOWED_AMOUNTS:
        text = text.replace(ok, "")
    hit = DOLLAR.search(text)
    if hit:
        sys.exit(f"FAIL: {name} contains a dollar amount near: {text[max(0, hit.start()-60):hit.end()+20]!r}")
    hit = WITHHELD.search(text)
    if hit:
        sys.exit(f"FAIL: {name} contains the cloud-budget size or GPU utilization figures near: "
                 f"{text[max(0, hit.start()-60):hit.end()+20]!r}")
if len(reader.pages) != 1:
    sys.exit(f"FAIL: the PDF is {len(reader.pages)} pages. Cut words from the one-page entries and rebuild.")
# ---------------------------------------------------------------- sitemap.xml with real lastmod times
# Crawlers (Google, Cloudflare AI Search) use lastmod to decide what to fetch again, so each URL's
# lastmod changes only when that page's content changes. State: resume-src/sitemap_state.json.
import hashlib, datetime
SITEMAP_PAGES = [  # (url path, file whose content defines the page)
    ("/", "index.html"),
    ("/llms.txt", "llms.txt"),
    ("/resume/", "resume/index.html"),
    ("/resume.pdf", "resume/index.html"),  # the PDF is printed from the page; its bytes differ every build
    ("/resume.md", "resume.md"),
]
state_path = os.path.join(HERE, "sitemap_state.json")
try:
    state = json.load(open(state_path, encoding="utf-8"))
except FileNotFoundError:
    state = {}
now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
entries = []
for path, src in SITEMAP_PAGES:
    digest = hashlib.sha256(open(os.path.join(ROOT, src), "rb").read().replace(b"\r\n", b"\n")).hexdigest()
    if state.get(path, {}).get("sha256") != digest:
        state[path] = {"sha256": digest, "lastmod": now}
    entries.append(f"  <url>\n    <loc>{SITE}{path}</loc>\n    <lastmod>{state[path]['lastmod']}</lastmod>\n  </url>")
json.dump(state, open(state_path, "w", encoding="utf-8", newline="\n"), indent=1, sort_keys=True)
open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(entries) + "\n</urlset>\n")

print("OK: resume/index.html, resume.pdf (1 page), resume.md, llms.txt, sitemap.xml")
