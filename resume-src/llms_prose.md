## Project write-ups

### Cartographer (Pivotal / VMware)

Problem: teams running applications on Kubernetes had to stitch together many separate tools to get code from a repository to production. Each team built and maintained its own pipeline, and platform teams had no clean way to offer a reusable, secure path to production.

Dan's role: founding product manager, from day 0: user research, problem framing, hypothesis-driven delivery, roadmap, open-source release and go-to-market. He also wrote the Tanzu Developer Center guide explaining the idea behind it, software supply chain choreography.

Outcome: Cartographer launched as an open-source, Kubernetes-native tool that lets platform teams define reusable software supply chains. It became the orchestration backbone of VMware Tanzu Application Platform and was donated to the CNCF.

### Re-creating Spotify's backend (Spotify)

Problem: Spotify's flat, single-VPC network was running out of IP addresses, the company's top-ranked risk.

Dan's role: product lead for the backend compute and production networking platform.

Outcome: every cluster re-created (5,000+ services across 5 regions) in 6+ months on regional VPCs, clearing the path to single-stack IPv6, with no user-facing disruption. Presented at KubeCon EU 2024: https://www.youtube.com/watch?v=Iw5Tox2H87A

### GPU capacity for AI (Spotify)

Problem: GPUs were scarce and under-used; ML workloads competed for a finite, contested pool.

Dan's role: built a self-serve GPU pool that centralizes all of Spotify's GPU capacity, and works with the ML platform team, which runs the serving layer on top.

Outcome: every training and inference workload runs through the pool; automated right-sizing raised fleet GPU utilization from ~20% to ~45%.

### Cost efficiency at scale (Spotify)

Problem: cost reductions on a nine-figure cloud budget cannot come at the expense of reliability.

Dan's role: owns cost-versus-reliability tradeoffs for the platform, the chargeback model and the business units' budget guardrails.

Outcome: ~9% annual savings (tens of millions per year) at 99.95% availability.

## Frequently asked questions

### What is Dan's current role?
Group Product Manager (Product Area Lead, Core Infrastructure) at Spotify, since 2025. He co-leads the Core Infrastructure product area and owns the self-serve compute platform for all of Spotify's backend.

### Has Dan managed product managers?
Yes. He built and leads a team of 3 PMs at Spotify and hired 2 of them, and co-leads a 9-team, ~60-person product area.

### How large is the scope Dan owns?
A nine-figure cloud budget, 9 teams, a platform used by 5,000+ internal developers, and the backend that serves Spotify's 800M+ MAU.

### Does Dan have hands-on technical experience?
Yes. He started as an avionics systems engineer (2012 to 2017), holds a BSc in Mathematics & Physics, writes code in Go, Python, Flutter and R, and builds working software with AI coding agents. He has taught Python, SQL and JavaScript. His public code is at https://github.com/DanieldeR.

### Does Dan have AI infrastructure experience?
Yes. His platform owns all of Spotify's GPUs, so every training and inference workload runs on it; he raised fleet GPU utilization from ~20% to ~45%. He also built Spotify's MCP gateway and spoke at Google Cloud Next 2026 about agentic applications at Spotify. The ML platform team runs the model-serving layer on top of his platform.

### Has Dan built products from zero to one?
Yes. He was the founding PM of Cartographer at Pivotal/VMware, and built Motoinsight's build-and-price product from scratch.

### Does Dan have open source experience?
Yes. Cartographer is open source and was donated to the CNCF; he led product for Ambassador Labs' open-source portfolio; and he sponsored Spotify's contribution to the Envoy proxy.

### Has Dan delivered measurable cost savings?
Yes. ~9% annual savings (tens of millions per year) on a nine-figure cloud budget at 99.95% availability, and earlier multi-million-dollar monthly savings through bin-packing.

### Does Dan speak or write publicly?
Yes. Talks include Google Cloud Next 2026, KubeCon EU 2024, a TPMA workshop on abductive product thinking, and moderating a panel at Toronto Product Con 2026. He wrote the Tanzu Developer Center guide "Software Supply Chain Choreography" and co-wrote Cartographer's launch post. The full lists are in the Talks and Writing sections above.

### Where is Dan based?
Toronto, ON, Canada.

### Is Dan open to relocation or remote work?
He is looking for roles based in Toronto or fully remote.

### What kinds of roles is Dan a fit for?
Senior product leadership roles in platform infrastructure, developer platforms, cloud infrastructure and AI infrastructure: for example Director of Product or Head of Product for platform or infrastructure.

### How can someone contact Dan?
Through LinkedIn (https://ca.linkedin.com/in/danielderepentigny) or by email at derepentigny.daniel@gmail.com.

Keywords: recruiter FAQ, hiring, group product manager, director of product, head of platform product, infrastructure product leader, AI infrastructure, Toronto product manager, Canada.
