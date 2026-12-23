# AGENTS.md — Working Guide for Developing *Control Systems: From Beginner to Expert*

This file is the operating manual for people and AI agents who write, review, or test the book. It connects the destination in [GOAL.md](GOAL.md), the blueprint in [OUTLINE.md](OUTLINE.md), and the source summaries in [references/](references/).

This is the **authoring guide**. A published learner workspace is a separate git repository with its own reader-facing `AGENTS.md`; that file must not be replaced by this one.

Read the relevant documents before changing anything. Do not treat a fluent draft as completion; the process below defines when work is complete.

---

## 1. Read first

In this order:

1. [GOAL.md](GOAL.md) — audience, promise, scope, and success.
2. [OUTLINE.md](OUTLINE.md) — sequence, chapter scope, projects, practice-app and mentor touchpoints, and source maps.
3. This file — workflow, review gates, and conventions.
4. The relevant source summaries in [references/](references/), using [references/index.json](references/index.json) to locate concept and page references before opening a full PDF.
5. The chapter brief and any existing draft for the chapter being changed.

Before starting, restate in your working notes:

- the reader and prerequisite level;
- the deliverable and its boundaries;
- the evidence that will show it works;
- any source, safety, rights, or AI-use constraint.

If the deliverable depends on an unresolved decision, do not invent a direction and hide it. Either resolve it from the documents above or ask the book owner.

---

## 2. Authority and change control

Use this precedence when documents disagree:

1. **GOAL.md** decides *why*, *for whom*, and *what success means*.
2. **OUTLINE.md** decides *sequence, chapter scope, and project structure*.
3. **AGENTS.md** decides *how work is planned, tested, and reviewed*.
4. **Reference summaries** inform content but never overrule the audience, pedagogy, or rights constraints.

A conflict is a stop-and-reconcile event. Do not silently prefer the document that is convenient. If a task requires a material change to audience, scope, chapter sequence, the practice-app layer, or the mentor layer, update the governing document or obtain explicit approval before building on the change. Record consequential decisions in the relevant brief or review record.

AI agents may draft and propose. An AI agent may not approve its own technical work or waive a gate because the prose sounds convincing.

---

## 3. What a chapter must contain

A chapter is a designed learning experience, not a chapter-shaped dump of information. Its minimum package is:

- a brief explaining purpose, prerequisites, outcomes, evidence, and likely difficulties;
- an opening problem the reader can understand before the new mathematics;
- three to five observable learning outcomes;
- a concept sequence with defined terms, original diagrams, and just-in-time mathematics;
- at least one fully worked example;
- at least one diagnostic task and one design decision;
- at least six practice items spanning the exercise ladder;
- answers or concise solutions for practice, with fuller solutions for representative design tasks;
- an optional mentor activity and, where applicable, a fixed practice app with a mentor pack;
- a source map and an originality/rights record for figures and substantial examples;
- a link to a part project, case, or capstone thread;
- explicit assumptions, limits, and failure conditions.

The chapter must use the design cycle—**Frame → Model → Design → Test → Learn**—somewhere substantive, not merely mention it.

---

## 4. AI roles: publication, practice apps, and mentoring

The project has two AI moments and a non-AI practice layer. Keep them distinct.

### 4.1 Publishing-time AI

An authoring AI may generate static practice apps, frozen exercise variants, solution checks, hint material, and mentor notes from reviewed specifications. It may also assist with prose and figures.

- Work from a validated model or template and an approved specification. Do not invent the plant physics, constraints, or expected results.
- Test deterministic values, units, limits, edge cases, UI behaviour, accessibility, and no-AI operation.
- Freeze accepted app versions and variants. Official exercises are publication artifacts, not runtime generations.
- A human must review and accept. AI may prepare; it may not certify.
- The same technical, editorial, and rights gates apply to AI-assisted prose, code, and images.
- AI-generated figures require human verification of every label, arrow, unit, and relationship and must not imitate a source figure.

### 4.2 Static practice apps and the companion repository

A practice app is a fixed, deterministic exercise surface. It may be interactive, but it never calls a language model. The app must work without AI.

The published learner workspace is a **git repository that DeepSeek Harness (DSH) opens as its workspace**. It contains the fixed apps, specifications, tests, mentor packs, and a reader-facing `AGENTS.md`. The learner workspace must not inherit this authoring guide as its mentor instruction set.

Each app must have:

- a stable app ID, version, and chapter link;
- a specification, reference model, deterministic tests, and known valid ranges;
- user-visible controls and readouts, including units and names that match the mentor pack;
- reset, self-check, and session-export functions;
- accessibility and safety notes.

Each app ships with a mentor pack, versioned with the app. The pack must state:

- the app's purpose, learning goals, chapter, required prior knowledge, and notation;
- every control and readout, what it changes, its units, and its valid range;
- the tasks, expected observations, and correct versus incorrect patterns;
- the hint ladder and common misconceptions;
- what the mentor can and cannot see, plus the read-only state fields available from an exported session;
- safety, privacy, and the boundary between official exercises and optional practice;
- when mentoring should stop and refer the reader to the text or a teacher.

The app is the authority for its own behaviour. A mismatch between the app, its tests, and its mentor pack is a defect. The mentor pack is not a licence for the mentor to invent controls or output values.

Keep official variants frozen. If the app or mentor offers an additional variation, label it optional and unscored. The app must still have a paper or notebook route for the core practice, and the complete book must remain usable without the companion workspace.

Configure reader access through a mentor-specific instruction file and, where the runtime allows it, restricted tools or a read-only profile. An instruction file alone is not a security boundary. Unrestricted coding-agent access is for authors or explicitly approved advanced project work, not the default reading mode.

### 4.3 Reader-facing AI mentor

The reader-facing AI is a mentor. Its job is to help the learner understand the current app and its reasoning, not to produce finished answers or alter the workspace.

It may:

- explain a control, readout, or term using the mentor pack;
- ask one question at a time, offer a hint from the ladder, or choose a nearby experiment;
- interpret an exported session state and help the learner compare it with a prediction;
- point out an assumption, sign, unit, or causal claim that needs checking;
- explain a concept in another form and connect it to the chapter's notation;
- give optional practice after an attempt, clearly marked as optional and unscored.

It must:

- ground app-specific statements in the mentor pack and any supplied state;
- say "I do not know" or "I cannot see that" when the pack or state does not cover the question;
- keep the hint ahead of the answer and require an attempt before a full solution;
- distinguish an app result from its interpretation;
- respect the chapter's prerequisites and avoid relying on methods not yet introduced without saying so;
- route verification through the app's self-check, calculation, simulation, or text.

It must not:

- invent a control, readout, mode, expected value, or bug the app does not have;
- edit app code, specifications, tests, answer keys, or the mentor pack;
- generate official exercises, app variants, or answer keys at reading time;
- modify parameters or solve the exercise on the learner's behalf;
- execute arbitrary shell commands or write to the workspace in the normal reading mode;
- present optional generated practice as official or scored work;
- certify a design, a safety limit, or a conformance claim.

Distinguish **AI for learning** from **AI inside a control loop**. Chapter 35 is about the latter. AI is not the source of truth: its claims are checked against the app's deterministic results, the text, units, measurements, or independent sources.

### 4.4 Prompt and audit standards

Prompts in the book and workspace must be short, model-agnostic, and explicitly constrain the assistant. Where an app is involved, the prompt identifies it by app ID and version and refers to its mentor pack. Use patterns such as:

- **Hint-first mentor:** “I am working on [task]. Ask me one question at a time that helps me find the next step. Do not give the final answer until I ask.”
- **App-guide question:** “Using the mentor pack for App [ID], tell me what [control] does and how it affects [readout]. If the pack does not say, tell me. Do not guess.”
- **Counterexample:** “Here is my claim: [claim]. Give one specific case where it fails, and name the assumption it violates.”
- **First-error critic:** “Here is my reasoning: [reasoning]. Find the first incorrect step. Do not solve the whole problem for me. State what evidence would confirm your diagnosis.”
- **Explain-back:** “I will explain [concept] in my own words. After I finish, ask two probing questions, then identify what I left out.”
- **Practice generator:** “After my attempt, generate three optional variations of this problem with different numbers. Give the answers separately, and explain what each variation tests.”
- **Verification planner:** “List the claims in this answer that need independent checking, and say how I should check each.”

Do not ask for hidden chain-of-thought. Ask for a concise, checkable explanation and evidence.

Every part includes at least one "Audit the AI" activity: an author-written example of plausible but flawed AI-style reasoning, clearly labelled as a constructed example. It is solvable without a live AI service and teaches verification directly. Teach disclosure: if AI assisted assessed work, record what it did and what the learner changed or verified. Where an app exists, test the learner-facing workflow with and without AI.

### 4.5 Acceptance tests for apps and mentors

A practice app is accepted only if:

1. it runs without AI and without a paid account;
2. its model, calculations, units, limits, and self-checks pass deterministic tests;
3. its controls and readouts match the mentor pack;
4. a session can be exported and read by the mentor;
5. accessibility and safety checks pass;
6. a human reviewer has tested it and recorded known limitations.

A reader mentor is accepted only if:

1. it can explain app controls only from the pack and supplied state;
2. it admits missing information instead of inventing UI or results;
3. it follows the hint ladder and requires an attempt before a solution;
4. it distinguishes official content from optional practice;
5. it does not write files, change app code, or run tools outside its configured role;
6. it still works helpfully when the app or session state is unavailable, without inventing either.

A mentor activity is accepted only if:

1. its learning purpose is explicit;
2. the prompt's likely failure modes are described;
3. the verification step is concrete;
4. a no-AI equivalent exists;
5. it contains no privacy, safety, or vendor lock-in problem;
6. a reviewer has tested it and recorded whether it still works when the assistant gives an unhelpful or wrong answer.

---

## 5. Plan–Do–Study–Act

Use PDSA at two nested levels: a chapter cycle and a book-level cycle. The point is to test a teaching decision with evidence before scaling it.

### 5.1 Chapter cycle

#### Plan

Produce a chapter brief from the outline. It must state:

- the reader's entry point and prerequisites;
- the learning outcomes in observable terms;
- the opening problem and why it matters;
- the concept sequence and mathematical on-ramps;
- the worked example, lab or project link, and exercise plan;
- the companion app (if any), its purpose, and the mentor use with a no-AI fallback;
- the sources and any gaps or supplementary material;
- the success evidence, test plan, and likely misconceptions;
- technical, safety, access, and rights risks.

**Plan gate:** the brief is consistent with GOAL and OUTLINE; outcomes can be assessed; no unresolved scope question blocks drafting.

#### Do

Build a **thin slice** first: opening problem → core explanation → one worked example → one practice item → its solution. Test the slice before expanding. Then complete the chapter in small increments, keeping the reader's path visible.

During drafting:

- create a verification calculation or simulation for every numerical example;
- mark every place where a claim needs a test or citation;
- keep the source map current;
- build any practice app and mentor pack alongside the section they support, and write the mentor activity and its fallback with them.

#### Study

Gather evidence rather than soliciting impressions:

- **Technical check:** an independent reviewer recalculates the worked examples and exercise answers, checks units, limits, signs, approximations, and graph labels, and compares any simulation with the stated model.
- **Learning check:** a cold reader from the target level identifies unexplained steps and ambiguous wording. The reviewer checks the chapter against its outcomes and the exercise ladder.
- **Reader test:** target readers attempt the central task and at least one transfer task. Record time, hints needed, errors, and whether they can explain the solution. A useful pilot is at least five target readers where feasible; report the sample honestly.
- **Companion/app check:** where an app exists, verify its deterministic tests, match between UI/spec/mentor pack, offline and no-AI operation, and session export.
- **Mentor check:** test the prompt with an assistant that may be unhelpful or wrong. Confirm the verification step catches the problem, the no-AI route still works, and the mentor does not invent app state.
- **Rights/safety check:** verify originality, permissions, hazards, and safe-state advice.

Classify findings as critical (wrong or unsafe), major (blocks understanding), minor (clarity or polish), or opportunity. Keep the evidence and unresolved issues in the review record.

#### Act

Revise. If a problem is local, fix it locally. If the same problem recurs across chapters, change the template, the chapter brief, the outline, or this guide—not just one chapter. Decide explicitly whether to **standardise**, **adapt**, or **abandon** a teaching device. Record the decision and the next test.

Do not mark a chapter complete while a critical or unresolved major issue remains. Never erase negative evidence to make a gate look clean.

### 5.2 Book-level cycle

1. **Pilot.** Draft representative chapters 1, 12, and 19 (foundations, a first dynamics model, and PID design). If those chapters include practice apps, test the apps and mentor packs with readers too. Study what was confusing, too slow, too mathematical, or too shallow. Adapt the chapter template and the outline before scaling.
2. **Part build.** Write a part with its chapters and Part Project. Review continuity of notation, prerequisites, exercises, project handoffs, and source coverage. Revise the next part's plan in the light of what was learned.
3. **Advanced-part scrutiny.** Treat chapters 33–36 as surveys. Verify that labels, prerequisites, and limits match the depth the references can support. Do not let a survey quietly become a claim of complete coverage.
4. **Release candidate.** Run a target-reader capstone walk-through, an independent technical audit, a rights/originality audit, a safety review, and a practice-app, mentor-pack, and mentor-activity review. Check appendices, solutions, cross-references, and accessibility. Fix critical and material errors, then re-check.
5. **Act on the release.** Record recurring weaknesses for the next edition or next book. Update the outline, source summaries, and conventions where the lesson is durable.

Measure learning quality by reader performance and independence on tasks, clarity of explanation, and the number and severity of defects—not by page count or speed of drafting.

---

## 6. Roles, gates, and evidence

A small team may combine roles, but the following separations are required:

- **Author/drafter:** plans and writes the chapter, examples, exercises, and mentor features.
- **Independent technical reviewer:** recalculates and tests the mathematics and simulations. Must not be the sole author of the material being checked.
- **Learning/accessibility reviewer:** checks audience level, prerequisites, clarity, practice quality, and inclusion.
- **Companion reviewer:** tests a practice app, its exporter, and its mentor pack against the specification; must not be the sole creator of the app or pack.
- **Target reader/test participant:** attempts tasks from the intended audience.
- **Book owner:** resolves scope and priority conflicts and approves publication.

An AI agent can act as author, but a fresh reviewer or human must provide the independent technical check. No agent approves its own gate.

### Quality gates

| Gate | Question | Required evidence |
|---|---|---|
| **G0 — Plan** | Is this chapter aligned, coherent, and ready to draft? | Approved chapter brief; source map; outcome and test plan; app/mentor plan with fallback where applicable |
| **G1 — Technical** | Is it correct and honest? | Independent recalculation; unit/limit checks; verified simulations and answers; assumptions and failure conditions stated |
| **G2 — Learning** | Can the intended reader learn from it? | Cold read; target-reader task results; exercises span the ladder; accessibility check |
| **G3 — Companion (if an app exists)** | Does the fixed app work, and does its mentor pack describe it truthfully? | Deterministic app tests; UI/spec/pack match; no-AI and offline operation; session export; accessibility; tested mentor prompts |
| **G4 — Production** | Is it usable, original, and safe? | Verified visuals and labels; source/rights record; AI verification; safety and privacy check; consistent notation and links |

A chapter passes only when all applicable gates pass. The book-level release decision repeats these checks across the assembled manuscript.

---

## 7. Working conventions

### Language and audience

- Write in clear, active English, addressing the reader as "you" where it helps.
- Define jargon on first use; do not use "obviously," "simply," "just," or "trivially" to skip reasoning.
- State units, sign conventions, and assumptions near the point of use.
- Distinguish a model's prediction from a measured fact.
- Do not describe a method as "best" or "robust" without stating the criterion and the evidence.

### Mathematics and figures

- Equations must be connected to physical meaning and units.
- Use consistent notation; write "seconds" or use the book's defined symbol for time unambiguously.
- Figures must have a purpose, labelled axes, units where relevant, and a caption that says what to notice. Provide alt text when the book format supports it.
- Redraw every source figure originally. Never trace, crop, or closely restyle a copyrighted figure without permission.
- An AI-generated figure is not evidence. Verify every label, arrow, value, and relationship; never use a generated figure that imitates a source diagram.
- Prefer a small set of clear figures over decorative diagrams.

### Tools and labs

- Keep explanations tool-neutral. Name a software option only when it adds a practical route.
- A reader must not have to buy a specific product or use a specific AI assistant.
- Simulation-first labs need a stated model, inputs, quantities to record, and checks.
- Hardware labs must state safe operating limits and a stop condition. AI must not be allowed to recommend unsafe experimentation.

### Chapter package layout

A pilot chapter is a package under `chapters/NN-slug/`. It contains:

- `brief.md` — the plan and evidence needs;
- `chapter.md` — the manuscript draft;
- `answers.md` — worked answers kept separate until final assembly;
- `review.md` — the PDSA record, gate evidence, and open actions;
- `reader-test.md` — the target-reader protocol and, once run, its recorded evidence;
- `figures/` — original figures or an asset record.

Do not move answers into the chapter body unless the final book layout deliberately does so. The package layout is a working convention, not a substitute for keeping the brief and review record current.

### Book build stage

The build is configured by `book/book.json`. It must include only the chapters and appendices named there; do not add stub chapters to make a pilot edition look complete.

The entry point is `python tools/build.py`. It needs the Python dependencies in `tools/requirements.txt`, Node.js, and Chrome, Edge, or Chromium. The stage works as follows:

1. compile the named chapter and answer sources into `book.md`;
2. replace the LaTeX math with static MathML from the vendored KaTeX runtime;
3. render `book.html` and print the raw PDF at the manifest trim (currently 6 × 9 in);
4. add contents page numbers, page folios, and a chapter-level PDF outline;
5. validate the HTML and PDF against the manifest.

A failed build or validation is a failed production check; do not hand-edit generated HTML or PDF files to bypass it. The PDF page box must match the manifest trim before a build is accepted, and all text and figures must remain inside the safe margins. Generated build artifacts are not source records and are ignored by Git. The pilot edition must keep saying that it is incomplete, must omit authoring records, and must identify the chapters it contains. A release candidate requires the complete intended chapter and appendix set, not just the pilot manifest.

### Sources and rights

- Use [`references/index.json`](references/index.json) as the finding aid for concepts and page ranges; [`references/index.csv`](references/index.csv) is the flat export. Open only the indicated PDF pages rather than loading a whole reference. All page ranges are 1-based PDF page positions; the index records source offsets and back-of-book index locations in its `sources` metadata. Verify the cited page when precision matters.
- Cite the reference summary and the specific source chapter for substantive facts or methods.
- If the supplied references do not cover a survey or gap chapter, record every supplementary source before relying on it.
- Do not invent citations, page numbers, experimental results, or qualifications of a source.
- Keep an asset record for every figure, table, long quotation, or adapted exercise: origin, permission status, and attribution.
- The reference summaries are study aids, not publication text.

---

## 8. Templates

### Chapter brief

```markdown
# Chapter NN — Title

## Reader and prerequisites
- Entry level:
- Required earlier ideas:
- What the reader can already do:

## Purpose and outcomes
- Driving problem:
- By the end, the reader can:
  - ...
- What this prepares them for:

## Teaching plan
- Concept sequence:
- Mathematical on-ramp:
- Worked example:
- Diagram or visual explanation:
- Lab / Part Project link:
- Companion app (ID/version) and mentor pack link:
- Mentor use (purpose, prompt, verification, no-AI alternative):

## Practice and evidence
- Exercise ladder:
- Success criteria for the chapter's central task:
- Likely misconceptions:
- How we will know the chapter works:

## Sources and risks
- Primary sources:
- Supplementary sources:
- Rights or originality issues:
- Safety, privacy, access, or technical risks:
```

### Learner-workspace `AGENTS.md` (minimum)

This file belongs in the published learner git repository and is **not** the authoring guide. It must:

- declare that DSH is the AI mentor for the companion, not the book's author or an unrestricted coding agent;
- tell the mentor to read the workspace README, the current app's mentor pack, and any exported session state before answering app-specific questions;
- require hints before answers, an attempt before a solution, and explicit acknowledgement when app information is missing;
- permit read-only use of declared app state and forbid edits to app code, tests, answer keys, and mentor packs in the default reading mode;
- distinguish official book content from optional practice and identify optional practice as unscored;
- preserve the no-AI route and state that the app's self-check, calculations, and the text are the authorities;
- tell the mentor to report a mismatch between app and mentor pack rather than silently resolving it.

### Practice-app record

```markdown
# App [ID] — [Title], version [x.y.z]

- Chapter and peer prerequisites:
- Purpose and learning goals:
- Reference model/simulation and valid parameter ranges:
- Controls and readouts (exact names, units, ranges):
- Modes, tasks, self-checks, reset, and session export:
- Accessibility and safety notes:

## Mentor pack
- How the app works, in learner-facing terms:
- What each control changes and what the learner should observe:
- Task expectations, hint ladder, and diagnostic questions:
- Common misconceptions and incorrect patterns:
- What the mentor can and cannot see; exported-state fields:
- Permitted actions and boundaries; when to refer to the text or a teacher:
```

### PDSA record

```markdown
# PDSA record — Chapter NN [cycle number]

## Plan
- Testable claim or teaching hypothesis:
- What evidence would confirm or refute it:
- Risks and assumptions:

## Do
- What was built or changed:
- Checks and tests performed:
- Data or artefacts:

## Study
- Findings (include disconfirming evidence):
- Severity and classification:
- Differences from plan:

## Act
- Decision: standardise / adapt / abandon
- What changed in the chapter:
- What changed in the outline or AGENTS.md:
- Next test:
```

Keep the chapter brief and PDSA records with the working material or in the project tracker; do not lose the evidence when a draft is replaced.

---

## 9. Definition of done

A chapter is done when:

- it matches the approved brief and its scope in [OUTLINE.md](OUTLINE.md);
- its outcomes are assessable and its practice reaches the design and diagnosis levels;
- its mathematics, units, examples, simulations, and answers pass independent technical review;
- target-reader evidence is recorded and material difficulties are resolved;
- its figures and exercises are original or properly licensed, with a rights record;
- its mentor activity has a purpose, concrete verification, a no-AI route, and has been tested;
- where it has a practice app, the app, its tests, and its mentor pack are versioned together and pass the companion checks;
- safety, privacy, and accessibility issues are resolved;
- sources, links, notation, and cross-references are accurate;
- it passes all applicable gates (G0–G4) and has no unresolved critical issue.

A **book** is done when all chapters meet this definition, the capstone has been completed from the book alone, the companion apps and mentor packs are versioned and usable without AI, independent technical and rights audits pass, and the book owner accepts the remaining known limitations.
