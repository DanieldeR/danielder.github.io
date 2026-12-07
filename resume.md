# Daniel de Repentigny

Group Product Manager, Core Infrastructure at Spotify

Toronto, ON | derepentigny.daniel@gmail.com | [derepentigny.ca](https://derepentigny.ca) | [linkedin.com/in/danielderepentigny](https://ca.linkedin.com/in/danielderepentigny) | [github.com/DanieldeR](https://github.com/DanieldeR)

One-page resume: https://derepentigny.ca/resume/ (PDF: https://derepentigny.ca/resume.pdf)

## Summary

Product leader with 14+ years across infrastructure, platform strategy and enterprise products. Member of Spotify's Core Infrastructure senior leadership group; owns the self-serve compute platform for all of Spotify's backend (including real-time inference), serving 800M+ MAU: delivered ~9% annual savings (tens of millions per year) on a nine-figure cloud budget and raised fleet GPU utilization from ~20% to ~45%. Former owner of two B2B product lines ($2M+ ARR); founded Cartographer at Pivotal.

Track record taking infrastructure products from zero to scale, defining the policies that govern how workloads are scheduled, prioritized and allocated, and making clear trade-offs between reliability and cost.

Builds and mentors PM teams in fast-moving, ambiguous environments.

## Work Experience

### Group Product Manager (Product Area Lead, Core Infrastructure), Spotify (2025 – Present)

Own product for Spotify's core infrastructure across 9 teams: CDN, core networking (VPCs, cross-cloud, VPN), service mesh (xDS), Envoy-based edge proxy, compute (Kubernetes/GKE, GCE, edge), declarative infrastructure (Config Connector), database infrastructure (Bigtable, BigQuery), client connectivity SDKs, and performance and cost optimization.

- Co-lead Spotify's Core Infrastructure product area (9 teams, ~60 people) with a Senior Engineering Manager, accountable for strategy and cost-versus-reliability trade-offs across compute, GPUs, networking, CDN and storage; manage 3 PMs
- Delivered ~9% annual savings (tens of millions per year) on a nine-figure cloud budget, primarily GCP, while maintaining 99.95% availability
- Built a self-serve GPU pool that centralizes all of Spotify's GPU capacity, so every training and inference workload runs through it; automated right-sizing repacks over-provisioned workloads, raising fleet GPU utilization from ~20% to ~45% amid scarcity
- Built Spotify's MCP gateway, serving 100+ tools and millions of calls a month to every employee, with AI guardrails and agent identity on gRPC
- Led CPU business-continuity planning for a no-growth capacity scenario: ranked ~5,000 services by business importance (RPS, call-chain position, pod utilization) and re-engineered Spotify to fail closed, so it can shed 30% of compute with minimal user impact
- Built and lead a team of 3 PMs (2 Senior PMs and 1 PM), hiring 2 of them; each owns a large part of Spotify's compute, networking and traffic platform
- Wrote Vision 2028 for Spotify's core infrastructure, setting its AI and cost strategies
- Own the vision and multi-year roadmap for Spotify's core backend platform (compute, scheduling, networking, storage, traffic and declarative infrastructure), used by 5,000+ internal developers
- Own the GPU compute layer that runs all of Spotify's inference (recommendations, vector search and generative AI features); partner with the ML platform team, which runs the serving layer on top, to keep it efficient
- Run the chargeback model for Spotify's compute: define how platform costs are broken out and allocated to teams, with each business unit's spend recorded against its budget guardrail
- Built Spotify-wide cost levers: passed platform efficiency gains through to every business unit by lowering all budget guardrails at once, and enabled deciding which services run at all under capacity constraints
- As Spotify's Google SIG sponsor, own the ongoing relationship with Google Cloud: design partner on GKE autoscaling (HPA), Network Connectivity Center and IPv6; review reservation and committed-use-discount coverage and cost; and engage early on emerging technology such as MCP
- Partner with Finance on capacity forecasting and cost analytics that inform infrastructure investment decisions
- Introduced a CRM for the area's internal customers, shifting a lean PM team from reactive to proactive customer engagement
- Benchmark the platform against the CNCF Platform Engineering Maturity Model to steer investment in developer-facing infrastructure
- Introducing LLM evaluations for early, exploratory LLM-based infrastructure management in the product area

### Senior Product Manager, Platform R&D, Spotify (2022 – 2025)

Product lead for Spotify's backend compute (Kubernetes) platform and production networking.

- Led the re-creation of Spotify's entire backend (5,000+ services across 5 regions) on Dataplane V2 in 6+ months, splitting a flat, single-VPC network into regional VPCs and clearing the path to single-stack IPv6 before IP addresses ran out; mitigated the company's top-ranked risk with no user-facing disruption
- Delivered multi-million-dollar monthly savings through bin-packing at 99.95% availability; defined quota policies for multi-tenant workloads
- Drove Spotify-wide IPv6 deployment, coordinating infrastructure, product and security stakeholders
- Sponsored Spotify's contribution to the Envoy proxy (CNCF) open-source project
- Led a multi-cloud optionality study on moving Spotify's backend from GCP to AWS, strengthening Spotify's position in cloud contract negotiations

### Senior Product Manager, Ambassador Labs (Jan 2022 – Jul 2022)

- Led product for the open-source portfolio (Telepresence, Emissary Ingress) and enterprise suite (Ambassador Cloud, Edge Stack)
- Ran discovery, prioritization and Shape Up design of enterprise features for Ambassador Cloud

### Senior Product Manager, Cloud R&D, Pivotal (acquired by VMware) (2019 – 2022)

- Founded Cartographer ([cartographer.sh](https://cartographer.sh)), a Kubernetes-native supply-chain product, and took it from 0 to 1 through open-source launch and CNCF donation; it became the core of VMware Tanzu Application Platform
- Sourced and ran a customer advisory group of 5+ enterprise design partners who used Cartographer in pre-release and shaped the roadmap; all were in line to buy VMware Tanzu Application Platform
- Built Cartographer's balanced team (engineering, product and design) from scratch
- Owned Cartographer's vision, roadmap and positioning, and led its open-source go-to-market, from open-sourcing through public launch
- Led market and competitive research, customer interviews, and usability and validation sessions for Cartographer
- Positioned Cartographer as the orchestration backbone of VMware Tanzu Application Platform, the Kubernetes-native successor to Cloud Foundry's 'cf push' experience, with other teams' components plugging into it

### Product Manager, Motoinsight (2017 – 2019)

- Owned two B2B product lines totaling $2M+ ARR: a white-label build-and-price platform sold to multiple automotive customers, and Payment Insights, used by Canada's major banks; contributed to revenue targets
- Led go-to-market for the productized build-and-price solutions sold to major Canadian OEMs, growing the platform to ~200K MAU
- Built the build-and-price product from scratch (data model, API and payment calculation), then productized it and resold it to additional providers; the API covered ~90% of vehicle order guides
- Owned Payment Insights, a platform used by Canada's major banks; onboarded and trained ~140 bank users in one quarter
- Built usage dashboards for three bank clients (Desjardins, BMO, Scotiabank) and reviewed them with each client
- Introduced Tableau and its backend data infrastructure across all business units, enabling self-serve analytics and metric definition
- Paused feature work on Payment Insights to stabilize the platform, adding test coverage and cutting production incidents
- Set product vision, strategy, roadmap and success metrics (OKRs and KPIs) for each product in the portfolio; ran prioritization and Scrum
- Co-authored the company's ISO policies, including the business continuity plan, and created ISO training materials

### Avionics Systems Engineer, General Dynamics Mission Systems (2012 – 2017)

- Operated as de facto PM for the CH-148 helicopter's communications subsystems: requirements, design trade-offs and stakeholders across engineering, government and customer
- Subject matter expert for communications integration, meeting military specification and government airworthiness requirements
- Identified and resolved 500+ problem reports, working with multiple engineering groups on integration issues
- Owned ~30 system design and development documents
- Led junior engineers and co-op students, setting goals and giving feedback; led a small team publishing documents integral to aircraft delivery

## Talks & Teaching

### Talks

- **TPMA 2026 (workshop)** – [Abductive Product Thinking: The Job AI Can't Take](https://www.tpma.ca/event/abductive-product-thinking-the-job-ai-cant-take)
- **Toronto Product Con 2026 (panel moderator)** – The PM Career Fork: IC vs. People Management
- **Toronto Tech Week 2026 (host and speaker)** – [Setting the Stage: Infrastructure for the Next Wave of LLMs](https://luma.com/2hymiess), at Spotify Toronto
- **Google Cloud Next 2026** – [The Journey to Agentic Applications at Spotify](https://www.googlecloudevents.com/next-vegas/session/3908786/the-journey-to-agentic-applications-at-spotify)
- **BrainStation Leaders in Product 2026 (panelist)** – [Building Products That Power Daily Life](https://brainstation.io/events/leadership/leaders-in-product-20260217)
- **KubeCon EU 2024** – [How Spotify Re-Created Our Entire Backend Without Skipping a Beat](https://www.youtube.com/watch?v=Iw5Tox2H87A)
- **ProductTO 2024 (discussion facilitator)** – Product management for internal platforms
- Created 'abductive product thinking', a framework for splitting product work between AI and people (AI handles inductive and deductive work; people own abductive judgment), taught as a keynote and hands-on workshop for the Toronto Product Management Association

### Teaching

- **BrainStation** – Product Management Instructor (2025 – present)
- **University of Texas at Austin** – Product Management Instructor (2021 – 2022): taught a 15-student product management cohort
- **University of Toronto SCS** – Data Science & Analytics Instructor (2019 – 2022): taught 5+ cohorts (~300 students) of the 24-week Data Analytics Boot Camp, covering Python, SQL and databases, JavaScript and D3, R, Tableau, and machine learning
- Managed teaching assistants and gave students 1:1 career coaching and resume feedback
- Active mentor in the Toronto product community

## Writing

- **VMware Tanzu Developer Center (2021)** – [Software Supply Chain Choreography](https://web.archive.org/web/20211004224254/https://tanzu.vmware.com/developer/guides/supply-chain-choreography/): why an event-driven choreographer beats an orchestrator for the path to production
- **VMware Tanzu blog (October 2021, with James Ma)** – [Building Paths to Production with Cartographer](https://blogs.vmware.com/tanzu/building-paths-to-production-cartographer/): the open-source launch post for Cartographer

## Skills & Languages

- Writes code in Go, Python, Flutter and R
- Builds with AI coding agents: MCP servers connecting Claude to personal data, a Flutter mobile app, self-hosted services and an AI-scored job-search pipeline
- Languages: French (bilingual), Mandarin (professional working proficiency)
- Side projects: Ironman race recommender (scraped ~5M race results); D3.js visualization of US flight delays since 1985

## Education

- BSc, Mathematics & Physics, University of Ottawa (2007 – 2011) · Product Management, BrainStation (2017)
- Certified Scrum Product Owner (Scrum Alliance, 2016)
- Data Analyst Nanodegree (Udacity, 2016)
- Foundations of UX Design (RED Academy, 2017)
