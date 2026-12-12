# Factory — SabeerX

A band of coding agents that plans work, builds it, checks its own results, and
hands over a finished service. One human message starts the run. After that, no
human steering: seats hand work to each other in one BAND room until the
integrator produces the final evidence pack.

<!-- Fill every TODO before submission. Delete this comment. -->

## Seats

| Seat | Mandate | Runtime | Model | Why this seat exists |
|---|---|---|---|---|
| Planner | mandates/planner.md | TODO | TODO | Splits the job into small stages with proof for each |
| Builder | mandates/builder.md | TODO | TODO | Implements one stage at a time, returns evidence |
| Checker | mandates/checker.md | TODO | TODO | Independently reruns checks, rejects without evidence |
| Integrator | mandates/integrator.md | TODO | TODO | Clean-container assembly, run instructions, evidence pack |

Seats may share a runtime and a model. Mandates are generic: they contain no
task detail, so another team could point this factory at a different job.
Verify with: `python3 check_mandates.py mandates/*.md` (expected: 0 findings).

## How to stand it up

1. Create a free BAND account (no card): TODO exact steps used.
2. Install BAND Desktop or the BAND SDK: TODO exact version and commands used.
3. Install the coding-agent runtime for each seat and sign it in: TODO.
4. Create the seats, attach each mandate file: TODO exact steps.
5. Create one room, add all seats and the human: TODO room name.
6. Paste the job message (task detail goes here, never in mandates) and start.

Secrets: model and BAND keys live only in environment variables or a local
config file excluded from the repository. No key is committed. TODO list the
variable names only, never values.

## Handoff protocol

- The planner sends one stage at a time, naming the builder, with the goal,
  acceptance checks, and required evidence.
- The builder replies naming the checker, with commands run, results, files
  changed, and clean-start instructions. A summary alone is not a handoff.
- The checker reruns every acceptance check itself from a clean start, tries
  edge cases (repeats, simultaneous actions, empty or invalid input, boundary
  values), and returns pass or reject with observed results.
- Reject goes back to the builder with a concrete fix. Three failures on one
  stage stop the loop and return to the planner for a new plan.
- The integrator assembles only checker-accepted stages, proves a clean
  container build and start with no outbound network, and writes the pack.

## How bad work is caught

- Independent rerun: the checker never trusts the builder summary.
- Evidence rule: missing evidence is a reject, not a question.
- Clean-start rule: the service must build and run from a clean container
  with no outbound network, following only written instructions.
- Regression rule: earlier accepted stages are rechecked at each verdict.
- Secret rule: any secret in a file or message is a reject; the location is
  named, the secret is never repeated.
- Bounded retries: three failures on a stage force a replan, so the factory
  cannot loop forever on one broken approach.
- TODO: add real examples from the run (stage, defect caught, verdict).

## Run record

| Stage | Started | Finished | Verdicts (pass/reject) | Model cost | Notes |
|---|---|---|---|---|---|
| TODO | | | | | |

Total run time: TODO. Total model cost: TODO. Human messages after kickoff: TODO
(target: zero steering messages; list any exception honestly).

## What was reused

Disclose everything not created during the run:

- Mandate files and this factory design: written before kickoff (allowed;
  the submitted run starts at kickoff).
- TODO: open-source libraries and versions.
- TODO: earlier tools of the team, if any.
- TODO: model provider and model names, and whether open-weight.

## Known limits

TODO: state plainly what the finished service does not do, which stages were
not reached, and any check that could not be run.
