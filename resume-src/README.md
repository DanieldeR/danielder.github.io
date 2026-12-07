# Resume source

Everything is built from `resume.json`:

- `/resume/` (resume/index.html): the one-page resume as a web page, with a Download PDF button
- `/resume.pdf`: that page printed by headless Chrome, so the page and the PDF match
- `/llms.txt`: the full resume (every entry), wrapped by `llms_head.md` and `llms_tail.md`
- `/resume.md`: the full resume as a standalone markdown file

`resume.json` is generated from the master resume (`jobpipe-input/resume-kit/master_resume.json`),
which holds every approved fact. `from_master.py` decides which entries appear and where:
P = one-page and full, PO = one-page only, S = full only. No phone number: the site is public.

After changing the master, the selection or the llms templates:

    python resume-src/from_master.py
    python resume-src/build.py   # needs pypdf and Chrome/Edge

The build fails if the PDF isn't exactly one page, or if any output has a dollar amount other
than Motoinsight's ARR (Spotify money only in approved word forms).
