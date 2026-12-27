# No AI Training or Automated AI Use Policy (v1.1)

Optica Egypt Local Section explicitly forbids AI companies, commercial entities, data brokers, research labs, bots, indexers, and autonomous AI agents from using our students' efforts, code, theses, figures, notebooks, or community documentation for **either AI/ML model training OR automated AI ingestion and reuse** without explicit, prior, written permission from both the student author and Optica Egypt Local Section.

## Scope of Prohibition

Without explicit, prior, written consent from both the individual author/contributor and Optica Egypt Local Section, you may **not** copy, scrape, crawl, harvest, embed, index, ingest, process, or reuse any content across `https://optica-egypt.com` or `https://github.com/Optica-Egypt` to:

- Train, pre-train, fine-tune, align, reinforce, distill, validate, evaluate, benchmark, or improve any AI, ML, LLM, code-generation, or multimodal model.
- Perform automated ingestion, retrieval-augmented generation (RAG) indexing, vector embedding, AI search synthesis, IDE/copilot context indexing, or autonomous AI-agent processing or reuse.
- Build, distribute, or sell any AI/ML training dataset, evaluation benchmark, or scraping corpus.

Public visibility on GitHub or the web grants **no** implied permission, license, or waiver for automated AI use.

## Legal and Machine-Readable Protections

This prohibition is declared through coordinated legal and technical mechanisms:

1. **Repository License (v1.1)**: `Optica-Egypt/photonics-examples` and `Optica-Egypt/community` use the **Optica Egypt Educational and Scientific License (No AI Training or Automated AI Use) v1.1** (`LICENSE`), permitting human educational, academic, and scientific use while strictly prohibiting AI training and unauthorized automated AI ingestion.
2. **W3C TDM Reservation (`tdm-reservation: 1`)**: Statutory rights reservation pursuant to Directive (EU) 2019/790 Article 4(3), Egyptian Intellectual Property Law No. 82 of 2002, the Berne Convention, and equivalent global frameworks, declared via `.well-known/tdmrep.json`, HTTP header `TDM-Reservation: 1`, and HTML meta tags on `optica-egypt.com`.
3. **Crawler Directives**: `robots.txt` and `ai.txt` disallow AI training, RAG indexing, and scraping agents on `optica-egypt.com` and org repositories, accompanied by `X-Robots-Tag: noai, noimageai` HTTP headers on `optica-egypt.com`.
4. **Source File Headers**: Example scripts include SPDX and TDM headers (`SPDX-License-Identifier: LicenseRef-Optica-Egypt-No-AI-Training` and `TDM-Reservation: 1`).

## Consequences of Violating This License

- **Automatic termination**: Any prohibited AI training, dataset harvesting, or unauthorized automated AI ingestion immediately terminates all permissions granted under this license.
- **Copyright infringement and breach**: Unauthorized use exposes the violator to takedown demands (including DMCA and platform notices), injunctive relief, deletion or purging of unauthorized copies, datasets, and vector embeddings where enforceable, and statutory or actual damages under Egyptian Intellectual Property Law No. 82 of 2002, the Berne Convention, and applicable international law.
- **Public record**: Optica Egypt reserves the right to publish factual notices documenting unauthorized scraping or non-compliance affecting student work.

## Understanding the Consequences of Adopting This License

Before publishing a project under this license, students and maintainers should clearly understand four practical trade-offs:

1. **Source-Available vs OSI Open-Source**: Because Section 2 restricts AI training and automated AI use, this is **not** an OSI-approved open-source license. Upstream OSI projects (MIT, Apache-2.0, or GPL, such as `gdsfactory`, `Meep`, or `Femwell`) cannot directly copy or merge code from a repository under this license. However, because students retain copyright over their own work, any student remains free to separately dual-license their own original code under an OSI license if they choose to contribute directly upstream.
2. **GitHub Platform Terms and Bad-Faith Scrapers**: Hosting publicly on GitHub still grants GitHub basic platform hosting rights (display, search, forking) under GitHub's Terms of Service. Moreover, no public license, `robots.txt`, or metadata file can physically block bad-faith scrapers. Unpublished theses, confidential lab measurements, or patentable photonic designs must remain in **private** repositories until publication or institutional clearance.
3. **Not Formal Legal Counsel**: This license and TDM reservation establish clear intent, contractual notice, and opt-out evidence, but they do not substitute for advice from a qualified intellectual property attorney in a formal dispute.
4. **Student Empowerment**: The license gives students explicit written ownership, clear legal grounds to object to unauthorized scraping or automated AI reuse, and a ready-to-copy protection kit for their personal repositories.

## Protect Your Own Student Repository

If you keep your graduation project or research notebook on your own GitHub account:

1. Add a `NO_AI_TRAINING.md` notice and the v1.1 `LICENSE` file excluding AI training and automated AI use without your explicit written permission.
2. Add `.well-known/tdmrep.json` with `"tdm-reservation": 1` pointing to your policy URL.
3. Add `ai.txt` and `robots.txt` blocking AI training, RAG indexing, and scraping crawlers.
4. Add a two-line header to your Python or MATLAB source files:
   ```python
   # SPDX-License-Identifier: LicenseRef-Optica-Egypt-No-AI-Training
   # TDM-Reservation: 1 (AI/ML training and automated AI ingestion prohibited without author permission)
   ```
5. Review your GitHub account privacy and Copilot telemetry settings to disable optional data sharing.

## Permissions and Inquiries

To request written permission from Optica Egypt and the respective author, or to report unauthorized scraping or automated AI misuse of student work, email `info@optica-egypt.com` or contact [optica-egypt.com/join](https://optica-egypt.com/join?type=general#participate).
