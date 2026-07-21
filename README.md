# PitchPilot

PitchPilot is a reusable Codex skill that helps students turn rough project facts into clear, timed, and natural presentation materials without inventing evidence.

## Verified demo

![PitchPilot verified demo](docs/pitchpilot-verification.svg)

This image summarizes a live Codex run and the repository's automated checks. PitchPilot is a reusable Codex skill rather than a standalone graphical application.

## Why it exists

Students often know their project well but struggle to decide what to say first, fit the explanation into a time limit, answer judges directly, or remove language that sounds artificial. PitchPilot provides one repeatable workflow for these tasks.

## Features

- 30-second booth pitch
- 60-second elevator pitch
- 3-minute presentation script
- judge Q&A
- presentation checklist
- natural rewrite of AI-sounding sentences
- Korean, English, and bilingual practice output
- factuality rules that separate verified facts, prototypes, plans, targets, estimates, and assumptions
- timing estimates for Korean and English student presenters

PitchPilot does not require an external API key, server, database, or account system. It uses the model already available in the Codex session.

## Repository structure

```text
pitchpilot/
├── SKILL.md
├── README.md
├── LICENSE
├── references/
│   ├── intake.md
│   ├── pitch-structures.md
│   ├── quality-rubric.md
│   └── examples.md
├── scripts/
│   └── validate_skill.py
├── tests/
│   ├── test_validate_skill.py
│   └── test-cases.md
└── docs/superpowers/
    ├── specs/
    └── plans/
```

## Load or install

Choose the method supported by your Codex or ChatGPT workspace:

1. Upload the project folder or ZIP as a Skill where skill upload is available.
2. In Codex, open this repository and ask Codex to use the workflow in `SKILL.md` for the current task.
3. For a shared workspace release, package the skill through the workspace’s Skill or Plugin publishing flow.

Workspace availability and installation controls may vary by plan, role, and administrator settings.

## Example prompts

```text
Use PitchPilot to create a 60-second Korean pitch for invention-fair judges.
```

```text
Use PitchPilot to prepare a 30-second English booth pitch and five judge questions. Ask me for missing facts one at a time.
```

```text
Use PitchPilot to rewrite this presentation paragraph naturally without changing any facts.
```

## Information to provide

The fastest useful brief contains:

- project name
- problem
- target user
- solution
- main benefit
- audience
- output type or duration
- output language

Evidence, prototype status, technology, team roles, business model, and limitations are optional. PitchPilot asks for missing required information one question at a time.

## Validate the repository

Python 3.10 or newer is recommended. The validator uses only the Python standard library.

```bash
python3 scripts/validate_skill.py .
```

A successful run prints:

```text
PitchPilot validation passed.
```

## Run automated tests

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

The automated suite checks required files, skill metadata, Markdown references, unfinished markers, and likely secrets.

## Run manual behavior tests

Open [`tests/test-cases.md`](tests/test-cases.md) and try each scenario in Codex. The cases cover:

- complete and incomplete project briefs
- Korean, English, and bilingual output
- unsupported claims
- content that exceeds the speaking time
- natural rewriting

## Demonstration flow

A concise demo video can use this sequence:

1. Show the repository structure and `SKILL.md`.
2. Ask PitchPilot for a 60-second pitch using an incomplete project brief.
3. Show it asking one missing-information question.
4. Provide the missing fact and generate the pitch plus judge Q&A.
5. Point out the timing estimate and prototype wording.
6. Run the validator and show the passing result.
7. Explain that Codex was used to design, implement, test, and refine the reusable workflow.

## Design principles

- Facts before style
- One question at a time
- Spoken language rather than report language
- Honest prototype and limitation wording
- Small output structures matched to the requested duration
- No external service dependency

## Limitations

PitchPilot does not independently verify user-supplied facts. Its timing estimates must be checked by reading the script aloud. The first release does not create slides, record audio, save projects to the cloud, or collaborate across accounts.

## Hackathon positioning

**Suggested category:** Education

**One-line description:**

> PitchPilot is a Codex skill that helps students turn rough project ideas into clear, timed, and natural presentation scripts without inventing facts.

## License

MIT. See [`LICENSE`](LICENSE).
