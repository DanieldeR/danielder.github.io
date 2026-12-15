"""Generate the downloadable resume PDF with the job pipeline, for a generic role at Dan's level.

Usage: python resume-src/generate_pdf.py
Writes resume-src/pdf_resume.json (the chosen resume) and resume.pdf.

Same steps as the pipeline's resume watcher (jobpipe-input/watcher/resume_watcher.py):
  1. Claude (no tools) picks approved master entries by id and writes a summary, for GENERIC_POSTING below.
  2. The renderer on Zima (/assemble) builds the resume from exact master text and checks Dan's rules; violations go
     back to Claude for another try (max 3).
  3. render_resume.py (the pipeline's renderer, copied here) prints one page at the largest size from 11pt to 10pt.
Public-site differences:
  - entries holding facts that stay off the site (WITHHELD / DOLLAR below) are removed before Claude sees the list;
  - the contact line is the public one (no phone number), rendered locally so nothing is written to Zima.
Needs: ssh access to zimaos (renderer is reached through the jobscorer container), the claude CLI, reportlab, pypdf.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WATCHER = os.path.join(ROOT, "..", "jobpipe-input", "watcher")
sys.path.insert(0, WATCHER)
import resume_watcher as W  # noqa: E402  (the pipeline's own prompt builder and Claude call)

PUBLIC_CONTACT = ("Toronto, ON | derepentigny.daniel@gmail.com | [derepentigny.ca](https://derepentigny.ca) | "
                  "[linkedin.com/in/danielderepentigny](https://ca.linkedin.com/in/danielderepentigny)")
ALLOWED_AMOUNTS = ["$2M+"]
DOLLAR = re.compile(r"[$€£]\s?\d|\d\s?(USD|CAD|dollars)\b", re.I)
WITHHELD = re.compile(r"nine-figure|utilization from ~?\d|tens of millions|multi-million", re.I)

GENERIC_POSTING = {
    "key": "website-generic", "company": "derepentigny.ca", "location": "Toronto, ON or remote",
    "title": "Group Product Manager / Director of Product, Platform and AI Infrastructure",
    "url": "https://derepentigny.ca/resume/",
    "description": """A general resume for Dan's public website, for the kind of role he targets: senior product leadership
for a platform or infrastructure product area (Group Product Manager, Director of Product or Head of Product).

The role: own the strategy and roadmap for an internal or external platform: compute, networking, storage, developer
platform or AI/ML infrastructure. Lead and grow a team of product managers. Make cost-versus-reliability trade-offs at
scale. Partner with engineering leadership, finance and executives. Work with AI/ML teams on GPU capacity and inference.
Experience taking products from zero to one, open source, and speaking to technical audiences is valued.

Pick the strongest, most broadly relevant bullets: this resume is not for one company, so favour scope, leadership,
measurable outcomes and breadth over niche detail.""",
}


def is_public(text):
    check = text
    for ok in ALLOWED_AMOUNTS:
        check = check.replace(ok, "")
    return not DOLLAR.search(check) and not WITHHELD.search(text)


def renderer(path, body=None):
    """Call the renderer on Zima through the jobscorer container (same network)."""
    code = ("import json,sys,urllib.request as u;b=sys.stdin.read();"
            "r=u.Request('http://renderer:8000" + path + "',data=b.encode() if b else None,"
            "headers={'Content-Type':'application/json'},method='POST' if b else 'GET');"
            "print(u.urlopen(r,timeout=120).read().decode())")
    p = subprocess.run(["ssh", "zimaos", f"docker exec -i jobscorer python3 -c \"{code}\""],
                       input=json.dumps(body) if body is not None else "", capture_output=True, text=True,
                       encoding="utf-8", timeout=180)
    if p.returncode != 0:
        sys.exit(f"renderer call failed: {p.stderr.strip()[:300]}")
    return json.loads(p.stdout)


def main():
    master = renderer("/master")
    removed = []
    for r in master["roles"]:
        keep = [e for e in r["entries"] if is_public(e["text"])]
        removed += [e["id"] for e in r["entries"] if e not in keep]
        r["entries"] = keep
    master["summary_entries"] = [e for e in master["summary_entries"] if is_public(e["text"])]
    print("withheld from the public resume:", ", ".join(removed))
    layout = [{"key": ro["key"], "title": ro["title"], "org": ro["org"], "dates": ro["dates"],
               "bullets": "3-5" if i == 0 else "1-2"}
              for i, ro in enumerate(x for x in master["roles"] if x.get("on_current_resume"))]
    work = {"id": "website", "job": GENERIC_POSTING, "master": master, "layout": layout}

    feedback = None
    for attempt in range(1, 4):
        choice, cost = W.ask_claude(W.build_prompt(work, feedback))
        out = renderer("/assemble", {"summary": choice.get("summary", ""), "picks": choice.get("picks", {})})
        problems = list(out.get("violations") or [])
        resume = out.get("resume") or {}
        texts = [resume.get("summary", "")] + [b for j in resume.get("experience", []) for b in j.get("bullets", [])]
        problems += [f"not allowed on the public site: {t[:80]}" for t in texts if not is_public(t)]
        print(f"attempt {attempt}: {'ok' if not problems else problems} (claude ${cost})")
        if not problems:
            break
        feedback = problems
    else:
        sys.exit("FAIL: rejected 3 times: " + "; ".join(map(str, feedback)))

    resume["contact"] = PUBLIC_CONTACT
    json.dump({"generated_for": GENERIC_POSTING["title"], "picks": choice.get("picks", {}), "resume": resume},
              open(os.path.join(HERE, "pdf_resume.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("wrote resume-src/pdf_resume.json; run build.py to render resume.pdf")


if __name__ == "__main__":
    main()
