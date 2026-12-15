"""Regenerate resume-src/resume.json from the master resume.

Usage: python resume-src/from_master.py [path/to/master_resume.json]

The master (jobpipe-input/resume-kit/master_resume.json) is the single source of truth for facts.
This file only decides WHICH approved entries appear on the public resume, and where:
  P  = on the one-page print/PDF and on the web page
  S  = web page only (extra context; hidden when printing)
  PO = print only (a shorter wording of something the web page shows in full)
Only entries with status confirmed/variant are allowed; anything else stops the build.
"""
import json, re, sys, os

# The site is public: no specific dollar amounts for Spotify (Dan, 2026-12-07). The only dollar
# amount allowed is Motoinsight's "$2M+ ARR"; DOLLAR catches anything else and stops the build.
# Dan, 2026-12-15: the cloud-budget size, the GPU utilization figures and the dollar scale of the
# savings ("tens of millions", "multi-million-dollar") stay off the site too.
# The master keeps them for private applications; PUBLIC_REWRITES drops them from the public copy,
# and WITHHELD stops the build if either one gets through.
ALLOWED_AMOUNTS = ["$2M+ ARR"]
PUBLIC_REWRITES = [  # (entry id, exact text in the master, public text)
    ("gpm-savings", " (tens of millions per year) on a nine-figure cloud budget, primarily GCP,", " on cloud infrastructure, primarily GCP,"),
    ("spm-binpack", "Delivered multi-million-dollar monthly savings", "Delivered significant monthly savings"),
    ("gpm-gpu", "; raised fleet GPU utilization from ~20% to ~45% amid scarcity", "; raised fleet GPU utilization amid scarcity"),
    ("gpm-gpu-scale", ", raising fleet GPU utilization from ~20% to ~45% amid scarcity", ", raising fleet GPU utilization amid scarcity"),
]
DOLLAR = re.compile(r"[$€£]\s?\d|\d\s?(USD|CAD|dollars)\b", re.I)
WITHHELD = re.compile(r"nine-figure|utilization from ~?\d|tens of millions|multi-million", re.I)


def public(text, eid):
    for rid, old, new in PUBLIC_REWRITES:
        if rid == eid:
            if old not in text:
                sys.exit(f"{eid}: public rewrite no longer matches the master text; update PUBLIC_REWRITES")
            text = text.replace(old, new)
    check = text
    for ok in ALLOWED_AMOUNTS:
        check = check.replace(ok, "")
    if DOLLAR.search(check):
        sys.exit(f"{eid}: contains a dollar amount, which must not be public: {text}")
    if WITHHELD.search(text):
        sys.exit(f"{eid}: contains the cloud-budget size or GPU utilization figures, kept off the site: {text}")
    return text

HERE = os.path.dirname(os.path.abspath(__file__))
MASTER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    HERE, "..", "..", "jobpipe-input", "resume-kit", "master_resume.json")

m = json.load(open(MASTER, encoding="utf-8"))
entries = {}
for r in m["roles"]:
    for e in r["entries"]:
        entries[e["id"]] = e
for k in ("summary_entries", "knowledge", "talks", "publications", "teaching", "education", "other"):
    for e in m[k]:
        entries[e["id"]] = e
roles = {r["key"]: r for r in m["roles"]}
excluded_ids = set()


def item(eid, where):
    e = entries[eid]
    if e["status"] not in ("confirmed", "variant"):
        sys.exit(f"{eid} has status {e['status']}: not usable")
    only = {"P": None, "S": "screen", "PO": "print"}[where]
    return {"id": eid, "t": public(e["text"], eid), "only": only}


def items(spec):
    return [item(eid, where) for eid, where in spec]


def job(key, spec, context=None, only=None):
    r = roles[key]
    j = {"title": r["title"], "org": r["org"], "dates": r["dates"], "bullets": items(spec)}
    if context:
        j["context"] = context
    if only:
        j["only"] = only
    return j


summary_print = (entries["sum-years"]["text"] + " Member of Spotify's Core Infrastructure senior "
                 "leadership group; owns the self-serve compute platform for all of Spotify's backend "
                 "(including real-time inference), serving 800M+ MAU: delivered ~9% annual savings "
                 "and raised fleet GPU utilization. Former owner of two "
                 "B2B product lines ($2M+ ARR); founded Cartographer at Pivotal.")
# Guard: the summary is a rewording of sum-base + sum-years. Fail if sum-base changes.
assert entries["sum-base"]["text"].startswith("Infrastructure product leader in Spotify's Core Infrastructure"), \
    "sum-base changed in the master: update summary_print"

data = {
    "name": m["contact"]["name"],
    "headline": "Group Product Manager, Core Infrastructure at Spotify",
    "location": m["contact"]["location"],
    "email": "derepentigny.daniel@gmail.com",
    "links": [
        {"label": "derepentigny.ca", "url": "https://derepentigny.ca"},
        {"label": "linkedin.com/in/danielderepentigny", "url": "https://ca.linkedin.com/in/danielderepentigny"},
        {"label": "github.com/DanieldeR", "url": "https://github.com/DanieldeR", "only": "screen"},
    ],
    "summary": [
        {"id": "sum-base+sum-years", "t": summary_print, "only": None},
        item("sum-zero-to-scale", "S"),
        item("sum-pm-teams", "S"),
    ],
    "experience": [
        job("spotify_gpm", [
            ("gpm-colead", "P"), ("gpm-savings", "P"),
            ("gpm-gpu", "PO"), ("gpm-gpu-scale", "S"),
            ("gpm-mcp", "PO"), ("gpm-mcp-scale", "S"),
            ("gpm-cpu-bcp", "PO"), ("gpm-cpu-bcp-scale", "S"),
            ("gpm-team", "S"), ("gpm-vision-2028", "S"), ("gpm-5000-devs", "S"),
            ("gpm-inference-compute", "S"), ("gpm-chargeback", "S"), ("gpm-guardrails", "S"),
            ("gpm-google-sig", "S"), ("gpm-finance", "S"), ("gpm-crm", "S"),
            ("gpm-platform-maturity", "S"), ("gpm-llm-evals", "S"),
        ], context=entries["gpm-area-teams"]["text"] + "."),
        job("spotify_spm", [
            ("spm-migration", "PO"), ("spm-migration-why", "S"),
            ("spm-binpack", "P"), ("spm-ipv6", "P"),
            ("spm-envoy-sponsor", "S"), ("spm-multicloud-discreet", "S"),
        ], context="Product lead for Spotify's backend compute (Kubernetes) platform and production networking."),
        job("ambassador", [("amb-oss", "S"), ("amb-shapeup", "S")], only="screen"),
        job("pivotal", [
            ("piv-cartographer", "P"), ("piv-partners", "PO"), ("piv-design-partners", "S"),
            ("piv-team", "S"), ("piv-gtm", "S"), ("piv-research", "S"), ("piv-orchestrator", "S"),
        ]),
        job("motoinsight", [
            ("moto-pnl", "P"), ("moto-gtm", "P"), ("moto-bp-build", "S"),
            ("moto-payment-insights", "S"), ("moto-client-dashboards", "S"), ("moto-tableau", "S"),
            ("moto-stability", "S"), ("moto-okrs", "S"), ("moto-iso", "S"),
        ]),
        job("gd", [
            ("gd-pm", "P"), ("gd-sme", "S"), ("gd-problem-reports", "S"), ("gd-docs", "S"), ("gd-lead", "S"),
        ]),
    ],
    "sections": [
        {"heading": "Talks & Teaching", "groups": [
            {"label": "Talks", "items": items([
                ("talk-tpma26", "P"), ("talk-tpc26", "S"), ("talk-ttw26", "S"), ("talk-gcn26", "P"),
                ("talk-brainstation26", "S"), ("talk-kubecon24", "P"), ("talk-productto24", "S"),
                ("talk-ai-framework", "S")])},
            {"label": "Teaching", "items": items([
                ("teach-brainstation", "P"),
                ("teach-ut", "PO"), ("teach-ut-full", "S"),
                ("teach-uoft", "PO"), ("teach-uoft-full", "S"),
                ("teach-coaching", "S"), ("mentor-community", "S")])},
        ]},
        {"heading": "Writing", "only": "screen", "groups": [
            {"label": None, "items": items([("pub-choreography-guide", "S"), ("pub-cartographer-blog", "S")])},
        ]},
        {"heading": "Skills & Languages", "only": "screen", "groups": [
            {"label": None, "items": items([
                ("other-code", "S"), ("other-ai-builds", "S"), ("other-languages", "S"), ("other-projects", "S")])},
        ]},
    ],
    "education": items([("edu-core", "P"), ("edu-cspo", "S"), ("edu-udacity", "S"), ("edu-ux", "S")]),
    "master_version": m["version"],
}

out = os.path.join(HERE, "resume.json")
json.dump(data, open(out, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(f"wrote {out} from master {m['version']}")
