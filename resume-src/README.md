# Resume source

The public resume has three outputs, all built from `resume.json`:

- `/resume/` (resume/index.html): full context on screen; printing it gives the one-page resume
- `/resume.pdf`: that page printed by headless Chrome, so the PDF and a browser print match
- `/resume.md`: full-context text version for agents and search

`resume.json` is generated from the master resume (`jobpipe-input/resume-kit/master_resume.json`),
which holds every approved fact. `from_master.py` decides which entries appear and where
(P = print and web, S = web only, PO = print only). No phone number: the page is public.

After changing the master or the selection:

    python resume-src/from_master.py
    python resume-src/build.py        # needs pypdf and Chrome/Edge; fails if the print isn't 1 page
