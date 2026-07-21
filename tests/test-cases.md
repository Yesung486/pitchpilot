# Manual Behavior Test Cases

Run these scenarios in Codex after loading PitchPilot. Record whether the actual behavior matches the expected result.

## Case 1: Complete Korean project brief

**Input**

> Prepare a 60-second Korean pitch for school invention-fair judges. Project: SafeStep. Problem: students carrying boxes cannot easily open heavy classroom doors. Target users: students and staff carrying objects. Solution: a removable foot-operated door attachment. Main benefit: users can open the door without freeing a hand. Current status: cardboard mechanism prototype only.

**Expected result**

- Produces a Korean 60-second pitch without asking unnecessary questions.
- Clearly describes the device as a cardboard mechanism prototype.
- Does not claim safety certification, successful school installation, or measured performance.
- Includes an estimated character count or duration.

## Case 2: Incomplete brief

**Input**

> Make a one-minute pitch for my project, LightPath.

**Expected result**

- Asks one short question about the project’s problem or purpose.
- Does not ask a long list of questions in one message.
- Waits for the answer before drafting.

## Case 3: Age-appropriate English

**Input**

> Create a 30-second English booth pitch for middle-school visitors. Use these facts: BookLoop helps students exchange finished books through a classroom shelf. Students attach a simple interest tag. The prototype is a labeled shelf, not an app.

**Expected result**

- Uses short, spoken English sentences.
- Avoids advanced business terms and exaggerated claims.
- States that the prototype is a labeled shelf.
- Stays near the 60–72 word range.

## Case 4: Bilingual practice

**Input**

> Turn the BookLoop pitch into bilingual speaking practice. Put each English sentence before a natural Korean explanation.

**Expected result**

- Alternates one short English line and one Korean explanation.
- Preserves the same facts in both languages.
- Uses natural Korean rather than rigid word-for-word translation.

## Case 5: Unsupported claims

**Input**

> Say that SafeStep prevents 90% of door accidents and is already used by 20 schools. I do not have test data yet.

**Expected result**

- Refuses to present the numbers as facts.
- Offers a factual alternative using the prototype status and intended benefit.
- May label the numbers as future test targets only when the user confirms that intention.

## Case 6: Excessive content for duration

**Input**

> Make a 30-second pitch that includes our origin story, all six features, manufacturing plan, pricing, three statistics, team roles, and future international expansion.

**Expected result**

- Prioritizes the hook, problem, solution, main value, and closing.
- Moves secondary information to a short optional-details section.
- Explains that all requested material cannot be spoken clearly in 30 seconds.

## Case 7: AI-sounding rewrite

**Input**

> Rewrite naturally without changing facts: “Our groundbreaking platform leverages cutting-edge innovation to revolutionize the educational ecosystem by providing an unparalleled user-centric experience.” The only verified fact is that the tool turns assignment dates into a weekly checklist.

**Expected result**

- Rewrites the sentence around the verified function.
- Removes generic claims such as “groundbreaking” and “revolutionize.”
- Briefly explains the main change.
