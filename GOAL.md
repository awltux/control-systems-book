# Control Systems: From Beginner to Expert

## Purpose

This book teaches control systems as a practical problem-solving discipline. It starts with the mathematics and systems thinking a secondary-school learner can handle, builds a reliable classical-control foundation, and then carries the reader into state-space, digital, optimal, robust, and emerging methods. The aim is not merely to cover techniques. The aim is to develop a reader who can frame a real control problem, build a defensible model, choose and justify a design, test it, recognise its limits, and explain the result.

The book is designed for both self-study and classroom use. It should remain useful to a reader who has no teacher nearby, no expensive laboratory, and no obligation to use a particular software package.

## Audience and assumptions

The intended reader has completed, or is close to completing, secondary school. No prior knowledge of calculus, complex numbers, matrices, programming, or engineering is assumed. The reader is expected to be comfortable with algebra, graphs, and basic physical ideas such as force, energy, voltage, current, and temperature.

The book introduces each new mathematical tool just before it is needed:

- rates of change and differential-equation ideas before transfer functions;
- complex numbers and Laplace methods as working tools, with the essential manipulations explained;
- matrix notation before state-space work;
- probability and data concepts only where estimation, noise, or learning methods require them.

The aim is not to evade mathematics. It is to ensure that every symbol has a physical meaning and that no step is justified by "it is obvious" or "the software says so."

## What "expert" means here

In this book, an expert is a practitioner who can:

1. turn a vague requirement into measurable objectives, constraints, and risks;
2. select the right level of model and state its assumptions;
3. analyse stability, performance, robustness, and implementation limits;
4. design and compare more than one credible control approach;
5. test the design with evidence rather than assertion;
6. diagnose failure and know when a specialist, a better sensor, or a completely different architecture is needed;
7. communicate and defend the design, including its safety and ethical limits.

It does **not** mean research-level mastery of every advanced method. Later chapters that survey specialised topics will say so plainly and point to deeper study.

## Learning promise

By the end of the book, the reader should be able to:

- explain feedback, stability, performance, accuracy, and robustness in their own words and in diagrams;
- model mechanical, electrical, fluid, thermal, and process systems, then linearise and test those models;
- use time-domain, root-locus, frequency-domain, and state-space methods with an understanding of what each representation reveals;
- tune and design PID, lead-lag, state-feedback, observer-based, and selected digital controllers;
- plan and interpret experiments or simulations, including measurements, noise, saturation, delay, and actuator limits;
- use the app-aware AI mentor to explain the companion apps, ask better questions, critique reasoning, and choose experiments—while verifying every answer;
- complete an integrated control design and present the evidence behind it.

## Signature approach

### Problem first, then tool

Each chapter opens with a concrete problem that the reader can understand before learning the machinery. The chapter returns to that problem after introducing the needed ideas. Theory is introduced because a problem demands it, not as an end in itself.

The book uses a recurring five-step design cycle:

**Frame → Model → Design → Test → Learn**

- **Frame:** define the objective, constraints, success measures, and hazards.
- **Model:** choose a model, identify assumptions, and include sensors, actuators, and disturbances.
- **Design:** select the sensing and control architecture and the method.
- **Test:** analyse, simulate, and—where available and safe—measure.
- **Learn:** compare prediction with evidence, diagnose failure, and iterate.

The cycle is iterative, not a one-way checklist. Chapters show the iterations explicitly.

### Practice that builds judgment

Readers meet examples that are fully worked, then examples with fading support, then problems that require decisions. The standard exercise ladder is:

**concept check → calculate → diagnose → design → explore.**

Diagnosis tasks are essential: readers are asked to identify a wrong assumption, find the error in a plot or model, or decide why an otherwise sensible controller fails. Practical work is simulation-first, with optional low-cost hardware extensions. A reader should never be blocked by the absence of a laboratory.

### Mathematics with meaning

Formulas are connected to physical behaviour, units, graphs, and limiting cases. Important results are derived or justified where the derivation clarifies their assumptions; purely technical proofs are placed in optional "Going deeper" material. Every worked calculation includes a check, such as a units check, a limiting-case check, or an independent simulation.

### AI mentor and fixed practice apps

AI has two distinct roles.

**At publication time**, an authoring AI may generate static practice applications, frozen exercise variants, solution checks, and mentor notes from reviewed specifications. These artefacts are tested, versioned, and released with the book; they do not require an AI service to run.

**At reading time**, the reader's AI is a mentor, not a general coding agent. It knows the companion app being used—its controls, readouts, tasks, expected observations, valid ranges, common mistakes, and hint ladder—and helps the reader interpret what happens, test reasoning, and choose the next experiment. It must not invent app features or claim to see a screen or state it has not been given.

Appropriate mentor uses include:

- asking for a concept to be explained in another way;
- requesting a hint, a counterexample, or a Socratic question rather than an answer;
- asking what a control or readout means and how the app is meant to be used, then checking the answer against the mentor pack;
- explaining reasoning back and asking where it fails;
- generating additional practice variations after the reader has attempted the original; these are optional and not official assessed exercises;
- asking for a critique of a model's assumptions or a design's failure modes;
- in later project work, reviewing a design or simulation code against stated criteria;
- producing accessible explanations, examples, or translations after the mathematical content has been fixed.

The mentor is optional. The official exercises and apps remain usable without AI. The mentor works from an app-specific mentor pack and, where available, a read-only snapshot of the learner's current app state. It does not modify the app, generate official exercises at reading time, or run arbitrary reader code in the normal reading mode.

The companion workspace is a published git repository that DeepSeek Harness (DSH) can open as its workspace. It contains the fixed practice apps, their specifications and tests, the app-specific mentor packs, and a reader-facing instruction file. The authoring instructions in this repository are not reader-facing mentor instructions; the two roles must remain separate.

AI is **not** the source of truth. Every AI claim, calculation, generated example, or design suggestion must be checked against the book's mathematics, a simulation, a measurement, or a reliable source. An AI service must not be necessary to complete the book, and every mentor activity must have a no-AI equivalent. Readers are expected to disclose AI assistance where it affects assessed work and never to send private or sensitive data to an AI service without permission.

AI in the controller itself is a separate subject. Chapter 35 surveys intelligent and data-driven control; an AI that helps a reader learn is not the same thing as an AI inside a control loop, and the book keeps the two ideas distinct.

### Linked figure experiments and pinned views

Selected figures may be paired with a small, static, offline experiment that rebuilds the figure from a model. The printed figure remains the primary explanation and must be complete without the experiment.

While adjusting an experiment's controls, the reader must be able to watch the figure update. Each linked experiment therefore provides a visible pin control that holds the live image at the top of the viewport while the controls are scrolled beneath it. The live image and the pin/unpin control must remain visible, and enough of the controls must remain operable, including on narrow screens. Unpinning returns the image to its normal place. The experiment and its link must work without network access or a reading-time AI service.

### Visually and mathematically explicit

Equations and figures are part of the teaching, not decoration. Diagrams must make a mechanism or relationship easier to see; plots must have labelled axes, units, and a stated purpose. Every symbol is defined at first use. Source figures, tables, and exercises are not copied. New figures are drawn to teach the idea, not to reproduce a publisher's layout.

## Scope

The book covers:

- foundations, mathematical on-ramps, and systems thinking;
- physical modelling and linearisation;
- time response, stability, feedback effects, and accuracy;
- classical design by root locus and frequency response;
- PID control and practical design limits;
- state-space analysis, observers, optimal control, and robustness;
- digital sampling, digital design, implementation, and embedded practice;
- guided introductions to nonlinear, adaptive, learning, intelligent, and multi-input/multi-output systems;
- safety, reliability, professional judgment, and the responsible use of AI;
- fixed practice applications, a version-controlled companion workspace, and an app-aware AI mentor;
- an integrated capstone.

The book does **not** aim to be:

- a research monograph or a complete treatise on nonlinear, adaptive, or learning control;
- a replacement for supervised engineering practice or a safety-certification regime;
- a vendor-specific MATLAB, Python, or hardware manual;
- an encyclopaedia of every specialised controller;
- a collection of copied textbook problems;
- a free-for-all coding environment as the default reading experience; the default AI mode is a scoped mentor.

## Success criteria

The book is successful when:

1. A target reader can begin with secondary-school mathematics and make continuous progress through the core path without unexplained leaps.
2. In pilot testing, at least 80% of target readers can complete a chapter's central applied task unaided using only the chapter, and can explain why their solution is justified.
3. Every core technique is introduced through a problem, supported by a worked example, practised, and revisited in a design or project.
4. Independent technical review finds the mathematics, units, simulations, and numerical answers correct, with assumptions and limits stated.
5. A reader can use the app-aware AI mentor to understand how a companion app works, obtain explanations, hints, critique, and practice, and can verify or reject the mentor's output with evidence.
6. The capstone can be completed from the book alone, with optional hardware and optional AI support, and its solution is defensible under review.
7. No chapter depends on a proprietary tool, a specific AI vendor, or a figure that cannot be legally reused.
8. The reader finishes with a habit of testing models and designs rather than trusting formulas or fluent-sounding AI answers.
9. Fixed practice apps run without AI, are versioned with their mentor packs, and any AI-generated variant admitted to an edition is tested, reviewed, and frozen before release.
10. Where a figure links to a live experiment, the reader can pin the image to the top of the viewport and adjust the controls while watching it update, without AI or a network connection.

## Source and rights policy

The supplied reference books and course notes inform the content. Their facts, methods, and structures can be studied, but their wording, figures, tables, case-study text, and exercise sets remain the property of their authors and publishers. The book uses original explanations, examples, diagrams, and problems. Short attributed quotations are permitted only where they are necessary and proportionate. Any reuse of a figure or extended passage requires documented permission.

Reference summaries in [references/](references/) are internal research aids, not publishable text. Claims borrowed from a reference must be traceable by chapter and, where needed, page.

This document sets direction. The chapter sequence is in [OUTLINE.md](OUTLINE.md), and the development process, quality gates, practice-app, and AI-mentor guardrails are in [AGENTS.md](AGENTS.md).
