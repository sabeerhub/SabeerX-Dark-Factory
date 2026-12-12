<div align="center">

# SabeerX Dark Factory

**A band of coding agents that plans, builds, checks its own results,
and hands over a finished service.**

Dark Factory Hackathon · Starfield Labs × BAND · 14–21 December 2026

[![Hackathon](https://img.shields.io/badge/Dark%20Factory%20Hackathon-2026-111111?style=for-the-badge)](https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon)
[![Agents](https://img.shields.io/badge/BAND-4%20agent%20seats-111111?style=for-the-badge)](https://app.band.ai)
[![Mandates](https://img.shields.io/badge/mandates-generic%20%C2%B7%200%20findings-111111?style=for-the-badge)](mandates/)
[![License](https://img.shields.io/badge/license-MIT-111111?style=for-the-badge)](LICENSE)

Team **SabeerX** — built by **Mustapha Abdulsalam** ([@sabeer](https://starfieldlabs.ai/u/sabeer)), Nigeria.

</div>

---

## The idea

One human message starts the run. After that, no human steering: four coding
agents hand work to each other in one BAND room until a finished, tested
service is delivered with evidence.

Most agent demos trust the model's own summary. This factory does not. Every
stage must arrive with proof, and a dedicated Checker independently reruns the
tests before anything is accepted.

## The seats

| Seat | Role | Proof it must produce |
|---|---|---|
| **Planner** | Splits the job into small stages, each with acceptance checks | Stage list with a definition of done |
| **Builder** | Implements one stage at a time | Commands run, results, files changed |
| **Checker** | Independently reruns checks, hunts edge cases | Verdict with reproduced evidence |
| **Integrator** | Clean-container assembly and final handover | Offline start proof, run instructions, evidence pack |

## How a stage moves

```text
Job message
    │
    ▼
Planner ──► Builder ──► Checker ──► pass ──► next stage
                ▲           │
                └── fix ◄───┘  reject, with evidence
    │
    ▼
Integrator ──► clean container, no network ──► finished service
```

- Small stages, bounded retries: three failures force a replan, not a loop.
- No evidence, no acceptance. The Checker trusts reruns, not summaries.
- The service must build and start from a clean container with **no outbound
  network** — tested every stage, not once at the end.

## Generic by design

Each seat runs from a mandate file in [`mandates/`](mandates/). Mandates
contain **no task detail** — no paths, no field names, no error codes — so
another team could point this factory at a completely different job. Task
detail lives only in the job message.

Verify it yourself:

```bash
python3 check_mandates.py mandates/*.md
# checked 4 files, 0 findings
```

Full design, handoff protocol, and failure handling: **[FACTORY.md](FACTORY.md)**

## Status

| Milestone | State |
|---|---|
| Team registered, factory designed | ✅ Done |
| Mandates written and machine-checked | ✅ 0 findings |
| Agent seats created | ✅ Planner · Builder · Checker · Integrator |
| Model route verified | ✅ Small open-weight model via Groq, tested end to end |
| Runtime bridge verified | ✅ OpenCode + BAND Desktop dry-run passed |
| Practice run | 🔄 In progress — seats collaborating on a dummy job |
| Submitted run | ⏳ Starts at kickoff, 14 Dec 2026 |
| Service, room export, evidence | ⏳ Lands here during build week |

## Connect

**Mustapha Abdulsalam** — frontend developer and AI builder from Nigeria.
Founder of Sabeer Verse. Building multi-agent AI systems with React,
TypeScript, Next.js and Supabase.

| Platform | Handle |
|---|---|
| GitHub | [@sabeerhub](https://github.com/sabeerhub) |
| Starfield Labs | [@sabeer](https://starfieldlabs.ai/u/sabeer) |
| LinkedIn | [masabeer](https://www.linkedin.com/in/masabeer) |
| Instagram | [@svbeer_](https://www.instagram.com/svbeer_) |
| TikTok | [@svbeer_](https://www.tiktok.com/@svbeer_) |
| X (Twitter) | [@_svbeer](https://x.com/_svbeer) |

## License

[MIT](LICENSE) © 2026 Mustapha Abdulsalam
