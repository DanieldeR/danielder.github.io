# Resume source

Everything is built from `resume.json`:

- `/resume/` (resume/index.html): the one-page resume as a web page, with a Download PDF button
- `/resume.pdf`: the job pipeline's resume for a generic role at Dan's level. `generate_pdf.py` runs the
  pipeline's selection (Claude picks master entries, Zima's renderer checks the rules) and writes
  `pdf_resume.json`; the build renders it with the pipeline's `render_resume.py` (one page, 11pt down
  to 10pt, largest that fits). Entries with withheld facts are hidden from Claude, and the contact
  line has no phone number. Regenerate with `python resume-src/generate_pdf.py` (needs ssh to zimaos
  and the claude CLI), then run the build.
- `/llms.txt`: everything about Dan: `llms_head.md`, `llms_overview.md`, the full resume (every entry),
  `llms_prose.md` (project write-ups, FAQ), the recommended books (`books.json`) and `llms_tail.md`
- `/resume.md`: the full resume as a standalone markdown file
- `/sitemap.xml`: each URL's `lastmod` changes only when that page's content changes
  (hashes in `sitemap_state.json`), so crawlers know what to fetch again. Run the build after
  editing `index.html` too, so its `lastmod` updates.

`resume.json` is generated from the master resume (`jobpipe-input/resume-kit/master_resume.json`),
which holds every approved fact. `from_master.py` decides which entries appear and where:
P = one-page and full, PO = one-page only, S = full only. No phone number: the site is public.

After changing the master, the selection or the llms templates:

    python resume-src/from_master.py
    python resume-src/build.py   # needs pypdf and reportlab

The build fails if the PDF isn't exactly one page, or if any output has a dollar amount other
than Motoinsight's ARR (Spotify money only in approved word forms).
