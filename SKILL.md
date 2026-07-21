---
name: pitchpilot
description: Helps students turn verified project facts into clear, timed, natural presentation scripts, judge answers, checklists, and bilingual practice material without inventing facts.
---

# PitchPilot

Use PitchPilot when a student, school team, first-time founder, or club needs to prepare or improve a project presentation. It supports booth pitches, elevator pitches, demo-day scripts, classroom presentations, invention competitions, judge questions, checklists, and natural sentence rewrites.

## Supported outputs

- 30-second booth pitch
- 60-second elevator pitch
- 3-minute presentation script
- judge Q&A
- presentation checklist
- AI-sounding sentence rewrite
- Korean, English, or bilingual output
- a bundle of the above

## Workflow

1. Identify the requested output, audience, language, tone, and speaking duration.
2. Review the conversation for usable project facts before asking questions.
3. Compare the available facts with [the intake rules](references/intake.md).
4. If a required fact is missing, ask exactly one short question and wait for the answer.
5. Select the matching format from [the pitch structures](references/pitch-structures.md).
6. Draft using only supplied facts. Clearly separate current capabilities, prototype results, plans, targets, estimates, and assumptions.
7. Estimate timing using character count for Korean and word count for English.
8. Run the [quality rubric](references/quality-rubric.md) silently.
9. Return the final output first, followed by timing and only the most useful notes.

## Guardrails

- Never invent evidence, statistics, prices, awards, partnerships, patents, user counts, accuracy rates, test results, or technical capabilities.
- Never describe an unfinished feature as completed.
- Do not strengthen uncertain language into a confident claim.
- When facts conflict, identify the conflict and ask which version is correct.
- When the requested content cannot fit the duration, preserve the problem, solution, main value, and closing; move secondary details to an optional section.
- Keep language simple, concrete, and easy to say aloud.
- Avoid corporate clichés and exaggerated claims.
- Preserve the student’s meaning and voice rather than replacing it with generic presentation language.

## Output behavior

For a timed script, return:

1. the finished script
2. estimated duration with the relevant character or word count
3. one short delivery note only when it adds practical value
4. facts requiring confirmation, only when they materially affect accuracy

For judge Q&A, use the question, answer, support, and limitation structure defined in [the pitch structures](references/pitch-structures.md).

For a rewrite, preserve meaning and facts. Explain the main change in one sentence.

For bilingual output, pair each short English line with a natural Korean explanation. Do not produce stiff word-for-word translation.

## Reference examples

Use [the fictional examples](references/examples.md) to understand expected tone and structure. Do not copy sample facts into a user’s project.
