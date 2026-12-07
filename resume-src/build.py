"""Build the public resume from resume-src/resume.json.

Usage: python resume-src/build.py
Writes:
  resume/index.html  the web page: full context on screen, the one-page resume when printed
  resume.md          text version (full context) for agents and search
  resume.pdf         the page printed by headless Chrome/Edge, so the PDF and the print are identical
Needs pypdf (pip install pypdf) and Chrome or Edge. Fails if the print is not exactly one page.
"""
import html, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://derepentigny.ca"
d = json.load(open(os.path.join(HERE, "resume.json"), encoding="utf-8"))


def md_inline(s):
    """**bold** and [text](url) -> HTML."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[(.+?)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    return s


def only_attr(x):
    return f' data-only="{x["only"]}"' if x.get("only") else ""


def li(items):
    return "\n".join(f'          <li{only_attr(i)}>{md_inline(i["t"])}</li>' for i in items)


# ---------------------------------------------------------------- HTML
contact = [f'<span>{html.escape(d["location"])}</span>',
           f'<a href="mailto:{d["email"]}">{d["email"]}</a>']
contact += [f'<a href="{l["url"]}"{only_attr(l)}>{html.escape(l["label"])}</a>' for l in d["links"]]

jobs = []
for j in d["experience"]:
    ctx = f'\n        <p class="context" data-only="screen">{md_inline(j["context"])}</p>' if j.get("context") else ""
    jobs.append(f'''      <section class="job"{only_attr(j)}>
        <h3><span class="role">{md_inline(j["title"])} <span class="sep">|</span> {md_inline(j["org"])}</span> <span class="dates">{html.escape(j["dates"])}</span></h3>{ctx}
        <ul>
{li(j["bullets"])}
        </ul>
      </section>''')

sections = []
for s in d["sections"]:
    groups = []
    for g in s["groups"]:
        label = f'\n        <h3 class="label">{html.escape(g["label"])}</h3>' if g.get("label") else ""
        groups.append(f'{label}\n        <ul>\n{li(g["items"])}\n        </ul>')
    sections.append(f'''    <section{only_attr(s)}>
      <h2>{html.escape(s["heading"])}</h2>{"".join(groups)}
    </section>''')

summary = "\n".join(f'      <p{only_attr(p)}>{md_inline(p["t"])}</p>' for p in d["summary"])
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
                        "encodingFormat": "application/pdf", "name": "One-page resume (PDF)"},
}

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(d["name"])}: Resume</title>
  <meta name="description" content="{html.escape(d["name"])}: {html.escape(d["headline"])}. Full resume with context; prints as a one-page resume.">
  <link rel="canonical" href="{SITE}/resume/">
  <link rel="alternate" type="application/pdf" href="/resume.pdf" title="One-page resume (PDF)">
  <link rel="alternate" type="text/markdown" href="/resume.md" title="Resume (markdown)">
  <link rel="icon" href="/icons/favicon.ico" type="image/x-icon">
  <link rel="preload" href="/fonts/BebasNeue-Regular.otf" as="font" type="font/otf" crossorigin>
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
  <style>
    @font-face {{ font-family: Bebas; src: url('/fonts/BebasNeue-Regular.otf'); font-display: swap; }}
    :root {{ --ink: #111; --muted: #5b5b5b; --rule: #c9c9c9; --link: #1a4fa0; --bg: #fff; --chip: #f2f2f2; }}
    * {{ box-sizing: border-box; }}
    html {{ -webkit-text-size-adjust: 100%; }}
    body {{ margin: 0; background: var(--bg); color: var(--ink);
           font: 16px/1.55 system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    a {{ color: var(--link); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    main {{ max-width: 52rem; margin: 0 auto; padding: 32px 16px 64px; }}
    .back {{ display: inline-block; font-size: .875rem; color: var(--muted); margin-bottom: 16px; }}
    h1 {{ font-family: Bebas, Helvetica, Arial, sans-serif; font-weight: normal; font-size: clamp(2.5rem, 8vw, 3.5rem);
          letter-spacing: .01em; line-height: 1; margin: 0; }}
    .headline {{ margin: 6px 0 0; font-size: 1.1rem; }}
    .contact {{ display: flex; flex-wrap: wrap; gap: 4px 14px; margin: 10px 0 0; color: var(--muted); font-size: .95rem; }}
    .contact > * {{ overflow-wrap: anywhere; }}
    .actions {{ display: flex; flex-wrap: wrap; gap: 8px 10px; align-items: center; margin: 20px 0 0; }}
    .btn {{ display: inline-block; padding: 8px 14px; border: 1.5px solid var(--ink); border-radius: 6px; color: var(--ink);
            background: transparent; font: inherit; font-size: .95rem; cursor: pointer; }}
    .btn:hover {{ background: var(--ink); color: var(--bg); text-decoration: none; }}
    .btn.primary {{ background: var(--ink); color: var(--bg); }}
    .toggle {{ display: inline-flex; align-items: center; gap: 6px; font-size: .95rem; color: var(--muted); cursor: pointer; }}
    .note {{ margin: 12px 0 0; font-size: .875rem; color: var(--muted); }}
    h2 {{ font-size: .95rem; letter-spacing: .08em; text-transform: uppercase; margin: 36px 0 10px;
          padding-bottom: 4px; border-bottom: 1.5px solid var(--rule); }}
    h3 {{ font-size: 1rem; margin: 20px 0 4px; display: flex; flex-wrap: wrap; justify-content: space-between; gap: 0 12px; }}
    h3.label {{ margin-top: 12px; }}
    .dates {{ font-weight: normal; color: var(--muted); }}
    .sep {{ color: var(--muted); font-weight: normal; }}
    .context {{ margin: 2px 0 6px; color: var(--muted); font-size: .95rem; }}
    ul {{ margin: 4px 0 0; padding-left: 1.2em; }}
    li {{ margin: 3px 0; }}
    p {{ margin: 0 0 8px; }}
    [data-only="print"] {{ display: none !important; }}
    /* "One-page view" on screen: show exactly what prints */
    body.onepage [data-only="screen"] {{ display: none !important; }}
    body.onepage [data-only="print"] {{ display: revert !important; }}
    body.onepage li[data-only="print"] {{ display: list-item !important; }}

    @page {{ size: letter; margin: 0.4in 0.6in; }}
    @media print {{
      :root {{ --ink: #000; --muted: #555; --rule: #999; }}
      body {{ font: 10pt/1.25 Helvetica, Arial, sans-serif; }}
      main {{ max-width: none; padding: 0; }}
      .no-print, [data-only="screen"] {{ display: none !important; }}
      [data-only="print"] {{ display: revert !important; }}
      li[data-only="print"] {{ display: list-item !important; }}
      h1 {{ font-family: Helvetica, Arial, sans-serif; font-weight: bold; font-size: 18pt; letter-spacing: 0; }}
      .headline {{ display: none; }}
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
      a {{ color: var(--link); text-decoration: none; }}
      section, li {{ break-inside: avoid; }}
      ul.education {{ list-style: none; padding-left: 0; }}
    }}
  </style>
</head>
<body>
  <main>
    <a class="back no-print" href="/">&larr; derepentigny.ca</a>
    <header>
      <h1>{html.escape(d["name"])}</h1>
      <p class="headline">{html.escape(d["headline"])}</p>
      <div class="contact">
        {(chr(10) + "        ").join(contact)}
      </div>
      <div class="actions no-print">
        <a class="btn primary" href="/resume.pdf" download>Download PDF</a>
        <button class="btn" type="button" onclick="window.print()">Print</button>
        <label class="toggle"><input type="checkbox" id="onepage"> One-page view</label>
      </div>
      <p class="note no-print">This page has more detail than the one-page resume. Printing it, or the PDF, gives the one-page version.</p>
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
  </main>
  <script>
    (function () {{
      var box = document.getElementById("onepage");
      function apply() {{ document.body.classList.toggle("onepage", box.checked); }}
      box.addEventListener("change", apply);
      if (location.hash === "#onepage") {{ box.checked = true; apply(); }}
    }})();
  </script>
  <script>
    window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};
  </script>
  <script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
os.makedirs(os.path.join(ROOT, "resume"), exist_ok=True)
page_path = os.path.join(ROOT, "resume", "index.html")
open(page_path, "w", encoding="utf-8", newline="\n").write(page)

# ---------------------------------------------------------------- Markdown (full context)
def md_items(items):
    return [f"- {i['t']}" for i in items if i.get("only") != "print"]

L = [f"# {d['name']}", "", d["headline"], "",
     " | ".join([d["location"], d["email"]] + [f"[{l['label']}]({l['url']})" for l in d["links"]]), "",
     f"One-page PDF: {SITE}/resume.pdf  ", f"Web version: {SITE}/resume/", "", "## Summary", ""]
L += [p["t"] + "\n" for p in d["summary"] if p.get("only") != "print"]
L += ["## Work Experience", ""]
for j in d["experience"]:
    L += [f"### {j['title']}, {j['org']} ({j['dates']})", ""]
    if j.get("context"):
        L += [j["context"], ""]
    L += md_items(j["bullets"]) + [""]
for s in d["sections"]:
    L += [f"## {s['heading']}", ""]
    for g in s["groups"]:
        if g.get("label"):
            L += [f"### {g['label']}", ""]
        L += md_items(g["items"]) + [""]
L += ["## Education", ""] + md_items(d["education"]) + [""]
open(os.path.join(ROOT, "resume.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L))

# ---------------------------------------------------------------- PDF via headless Chrome/Edge
candidates = [shutil.which("chrome"), shutil.which("google-chrome"), shutil.which("chromium"),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "/opt/pw-browsers/chromium"]
browser = next((c for c in candidates if c and os.path.exists(c)), None)
if not browser:
    sys.exit("No Chrome/Edge found: cannot print resume.pdf")

# Serve-root-relative URLs (/fonts, /resume.pdf) need a web root, so print through a temp copy
# that rewrites them to file paths.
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
pages = len(reader.pages)
# Public site: no specific dollar amounts anywhere in the outputs.
DOLLAR = re.compile(r"[$€£]\s?\d|\d\s?(USD|CAD|dollars)\b", re.I)
ALLOWED_AMOUNTS = ["$2M+ ARR"]  # Motoinsight; Spotify money only in approved word forms
for name, text in [("resume/index.html", page), ("resume.md", "\n".join(L)),
                   ("resume.pdf", "".join(p.extract_text() for p in reader.pages))]:
    for ok in ALLOWED_AMOUNTS:
        text = text.replace(ok, "")
    hit = DOLLAR.search(text)
    if hit:
        sys.exit(f"FAIL: {name} contains a dollar amount near: {text[max(0, hit.start()-60):hit.end()+20]!r}")
if pages != 1:
    sys.exit(f"FAIL: the print is {pages} pages. Cut words from the print (P/PO) entries and rebuild.")
print("OK: resume/index.html, resume.md, resume.pdf (1 page)")
