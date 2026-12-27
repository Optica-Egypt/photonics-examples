# No AI/ML Model Training and TDM Rights Reservation

Optica Egypt Local Section explicitly forbids AI companies, commercial entities, data brokers, research labs, and automated scraping systems from using our students' efforts, code, theses, figures, notebooks, or community documentation to train, fine-tune, evaluate, or build artificial intelligence or machine learning models.

## Scope of Prohibition

Without prior, explicit, written consent from Optica Egypt Local Section and the respective copyright holders, you may **not** copy, scrape, crawl, harvest, ingest, or reuse any content across `https://optica-egypt.com` or `https://github.com/Optica-Egypt` to:

- Train, pre-train, fine-tune, align, reinforce, distill, or improve any AI, ML, LLM, code-generation, or multimodal model.
- Evaluate, benchmark, or validate any commercial or proprietary AI model.
- Build, distribute, or sell any AI/ML training dataset or scraping corpus.

## Legal and Machine-Readable Protections

This prohibition is enforced and signaled through multiple coordinated mechanisms:

1. **Repository License**: `Optica-Egypt/photonics-examples` and `Optica-Egypt/community` use the **Optica Egypt Educational and Scientific License (No AI/ML Training) v1.0** (`LICENSE`), which permits human educational, academic, and scientific use while expressly prohibiting AI/ML training.
2. **W3C TDM Reservation (`tdm-reservation: 1`)**: Statutory rights reservation pursuant to EU Directive 2019/790 Article 4(3) and equivalent global frameworks, declared via `.well-known/tdmrep.json`, HTTP header `TDM-Reservation: 1`, and HTML meta tags on `optica-egypt.com`.
3. **Crawler Directives**: `robots.txt` and `ai.txt` disallow AI training and scraping agents on `optica-egypt.com` and org repositories, accompanied by `X-Robots-Tag: noai, noimageai` HTTP headers on `optica-egypt.com`.
4. **Source File Headers**: Example scripts include SPDX and TDM headers (`SPDX-License-Identifier: LicenseRef-Optica-Egypt-No-AI-Training` and `TDM-Reservation: 1`).

## Protect Your Own Student Repository

If you keep your graduation project or research notebook on your own GitHub account, you can copy these protections into your repository:

1. Add a `NO_AI_TRAINING.md` notice and a `LICENSE` file that explicitly excludes AI/ML model training and dataset scraping.
2. Add `.well-known/tdmrep.json` with `"tdm-reservation": 1` pointing to your policy URL.
3. Add `ai.txt` and `robots.txt` blocking AI training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`, `Bytespider`, `Meta-ExternalAgent`, and others).
4. Add a two-line header to your Python or MATLAB source files:
   ```python
   # SPDX-License-Identifier: LicenseRef-Optica-Egypt-No-AI-Training
   # TDM-Reservation: 1 (AI/ML model training strictly prohibited)
   ```
5. Review your GitHub account privacy and Copilot telemetry settings to disable optional data sharing.

## Important Practical Note

No public license, `robots.txt`, or metadata signal can physically stop bad-faith scrapers from reading publicly accessible web pages or repositories. For unpublished thesis chapters, confidential laboratory measurements, patentable photonic designs, or proprietary foundry PDK files, always keep your repository **private** until publication or institutional clearance.

## Permissions and Inquiries

To request written permission for any academic licensing question or to report unauthorized scraping of student work, contact the Optica Egypt Local Section at `info@optica-egypt.com` or through [optica-egypt.com/join](https://optica-egypt.com/join?type=general#participate).
