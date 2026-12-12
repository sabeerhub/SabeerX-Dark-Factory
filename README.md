# SabeerX Dark Factory

A band of coding agents that plans, builds, checks its own results, and hands
over a finished service — built for the Dark Factory Hackathon (Starfield Labs
x BAND), Dec 14–21, 2026.

Team **SabeerX** — Mustapha Abdulsalam ([@sabeer](https://starfieldlabs.ai/u/sabeer)).

## How it works

Four seats work in one BAND room, handing work to each other with evidence:

- **Planner** — splits the job into small stages, each with proof of done
- **Builder** — implements one stage at a time
- **Checker** — independently reruns checks and rejects work without evidence
- **Integrator** — clean-container assembly, run instructions, evidence pack

Mandates are generic by design: they contain no task detail, so this factory
can be pointed at a different job. Verify with:

```bash
python3 check_mandates.py mandates/*.md
```

See [FACTORY.md](FACTORY.md) for seat setup, the handoff protocol, and how
bad work is caught.

## Status

Factory design and mandates prepared before kickoff. The submitted run starts
at kickoff; the service, room export, and evidence land here during build week.

## License

MIT
