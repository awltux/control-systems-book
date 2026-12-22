# ECE 380 Control Systems Course Notes — Reference Summary

| Field | Detail |
|---|---|
| Source file | [ece380_ControlSystems_notes.pdf](<ece380_ControlSystems_notes.pdf>) |
| Author | Shreyas Sundaram, Department of Electrical and Computer Engineering, University of Waterloo |
| Edition / context | Course notes for ECE 380, Winter 2014; 171 PDF pages; no ISBN |
| Intended reader | University engineering students taking a first control-systems course |
| Main strength for this project | Compact, mathematically precise definitions and derivations, especially for complex numbers, Laplace methods, Bode/Nyquist reasoning, and state-space foundations |

> Internal reference note for the *Control Systems: From Beginner to Expert* project. The notes are course material with an author copyright notice; they are not reproduced here and their figures and text are not licensed for reuse.

## 1. What the notes are

These are a complete but compact set of university lecture notes. Their purpose is to teach the underlying mathematical theory, analysis, and design of control systems rather than survey applications. The author's introduction says the course deliberately deals with the theory and design of feedback systems instead of attempting to cover every application.

The notes are valuable precisely because of their economy. Definitions are stated plainly, the key equations are derived in sequence, and the reasoning behind standard criteria and plots is visible. They are less a source of real-world case studies than of exact mathematical language. The author's acknowledgements say the notes are loosely based on lecture notes by Daniel Liberzon, Sean Meyn, and Mark Spong, and on notes by Daniel Davison and Daniel Miller, as well as parts of *Feedback Control of Dynamic Systems* (5th edition) by Franklin, Powell, and Emami-Naeini. This matters for provenance: the material is not presented as an original textbook with the same production and permissions as the other references.

## 2. Chapter map

Page numbers are PDF page positions. The notes are numbered through 17 chapters; several are very short.

### Chapter 1 — Introduction (p. 9)

Dynamical systems, what control theory is, examples such as maintaining a car's speed and balancing an inverted pendulum, and a course outline. It establishes the input–system–output view and introduces feedback in a concrete way.

### Chapter 2 — Review of Complex Numbers (p. 13)

A short review of complex arithmetic, representations, and the operations needed for frequency-domain work. It is a useful reminder of the minimum mathematical toolkit required for transfer functions and phasors.

### Chapter 3 — Review of Laplace Transforms (p. 17)

The Laplace transform, inverse transforms, partial fractions, and the final-value theorem. The notes treat the transform as a working tool for solving linear differential equations.

### Chapter 4 — Linear Time-Invariant Systems (p. 25)

Linearity, time invariance, and causality; transfer functions; and frequency response. It connects differential-equation models, transfer-function notation, and sinusoidal response.

### Chapter 5 — Bode Plots (p. 33)

Rules for constructing Bode plots for constants, poles/zeros, first-order factors, second-order factors, and nonminimum-phase systems. This is a practical plotting chapter rather than a long catalogue of examples.

### Chapter 6 — Modelling and Block Diagram Manipulation (p. 45)

Mechanical, electrical, and rotational system models, followed by block-diagram manipulation and multiple-input/multiple-output configurations. It is a compact modelling bridge into the rest of the course.

### Chapter 7 — Step Responses of Linear Systems (p. 55)

First-order rise and settling behaviour, then underdamped, critically damped, and overdamped second-order responses. The chapter develops the time-response vocabulary used later.

### Chapter 8 — Performance of Second Order Step Responses (p. 63)

Rise time, peak time, peak value, overshoot, settling time, and choosing pole locations for a desired response. It is a concise counterpart to the more example-heavy treatments in Nise, Ogata, and Dorf.

### Chapter 9 — Stability of Linear Time-Invariant Systems (p. 73)

Pole-zero cancellations, stability of the unity-feedback loop, Routh-Hurwitz tests, degree of stability, and parameter-dependent stability. This is a good source for the logic behind stability tests.

### Chapter 10 — Properties of Feedback (p. 83)

Feedforward versus feedback and the benefits/costs of feedback. It provides a conceptual explanation of why feedback can reduce sensitivity and reject disturbances.

### Chapter 11 — Tracking of Reference Signals (p. 89)

Steady-state tracking, error, system type, and the relationship between loop poles at the origin and asymptotic tracking. It links the algebra of error constants to the shape of the loop transfer function.

### Chapter 12 — PID Control (p. 97)

Proportional, integral, and derivative action, PID structure, and implementation issues. The notes concentrate on what each term contributes physically and dynamically.

### Chapter 13 — Root Locus (p. 103)

Root-locus equations, phase condition, rules for the positive locus, breakaway points, gain selection, and the negative root locus. It presents the method compactly and mathematically.

### Chapter 14 — Stability Margins from Bode Plots (p. 123)

Gain and phase margin defined through the frequency response. It is a useful short bridge between Bode plots and robustness intuition.

### Chapter 15 — Compensator Design Using Bode Plots (p. 131)

Lead, lag, and lead-lag compensators and their design via frequency-response shaping. The chapter stays close to the phase and magnitude reasoning behind each compensator.

### Chapter 16 — Nyquist Plots (p. 143)

Nyquist plots, sketching, systems with poles or zeros on the imaginary axis, and stability margins from Nyquist plots. It gives a careful treatment of encirclements and imaginary-axis cases.

### Chapter 17 — Modern Control Theory: State Space Models (p. 159)

State-space models, nonlinear state-space models and Taylor linearisation, transfer functions from state-space models, poles and eigenvalues, and an overview of state-space design. It ends with a brief look at state feedback, controllability, and state estimation; the details are left to later courses.

## 3. Mathematical and visual character

This is a densely mathematical source. The equations are the main content: complex-number arithmetic, Laplace transforms, transfer functions, standard first- and second-order forms, performance formulas, Routh arrays, Bode magnitude/phase constructions, root-locus conditions, Nyquist encirclements, and state-space matrices. There is little numerical decoration.

The visual style is black-and-white LaTeX typesetting with line diagrams, block diagrams, pole-zero sketches, step responses, Bode plots, and Nyquist contours. There are no photographs and no colour. The supplied PDF contains many vector drawings but almost no image objects; the "figures" are mostly compact mathematical sketches rather than elaborate illustrations. I inspected representative rendered pages for the introduction, modelling, and tracking chapters. In a few places, formulas or symbols are clipped or placed awkwardly in the extracted text, so any equation that will be used substantively in our book must be checked on a rendered page and re-derived.

There is no exercise-and-answer apparatus. The notes contain a small number of worked examples embedded in the exposition; the PDF has no end-of-chapter problem sets, no glossary, and no solutions. That makes them excellent for checking definitions and derivations, not for measuring learner practice.

## 4. Strengths

- Exceptional conciseness: a reader can see the whole argument in a few pages.
- Careful definitions and derivations for complex numbers, Laplace methods, Bode/Nyquist reasoning, and stability.
- Strong conceptual treatment of feedback, tracking, and the final-value theorem.
- Good coverage of the exact frequency-domain questions our project will need to explain: why margins are defined as they are and what the plots show.
- The state-space chapter provides a clear on-ramp to the modern material without burying it in matrix formalism.
- The notes explicitly connect control theory to earlier mathematics, which makes them useful for our "math on-ramp" cross-checks.

## 5. Limitations and cautions

- The audience is university engineering students; the notes assume differential equations, complex numbers, and Laplace familiarity. They are not a beginner's introduction.
- There are almost no industrial examples, case studies, design trade-off discussions, or project threads.
- The notes have no comprehensive exercise sets, solution keys, or assessment materials.
- There is no substantial digital-control, robust-control, adaptive-control, nonlinear-control, or intelligent-control treatment. The state-space chapter is an introduction rather than a design course.
- The text is compact enough that a secondary-school reader could mistake a statement of a result for an explanation. Our book must supply the missing intuition, assumptions, and examples.
- The PDF is course notes with an author copyright; wording and diagrams should not be copied. The acknowledgement of earlier notes means that permission and provenance should be treated carefully.

## 6. How this book will use it

These notes are a **precision instrument** for definitions, derivations, and cross-checks. They should not set the teaching order or the tone, but they are an excellent place to verify that an explanation is mathematically honest.

| Outline chapters | Use of the notes |
|---|---|
| 3–5 | System, signal, and LTI vocabulary; transfer functions; complex numbers; Laplace as a tool |
| 6–10 | Mechanical/electrical modelling, block diagrams, linearisation, and state-space entry points |
| 12–14 | First- and second-order response; performance measures; pole placement for specifications |
| 15, 17 | Routh-Hurwitz, final-value theorem, and steady-state tracking |
| 16 | Feedback benefits and costs, sensitivity, and disturbance rejection |
| 18–22 | Root locus, Bode, margins, lead/lag compensation, and Nyquist |
| 19 | PID action and implementation issues |
| 24–25 | State-space solutions, eigenvalues, transfer functions, and the design overview |
| 33 | Taylor linearisation and the limits of linear models |

**What to borrow:** the mathematical precision, the careful definitions, the short derivations that show *why* a criterion works, and the complex-number/Laplace review structure.

**What not to borrow:** the compressed university-level tone, the lack of examples and practice, the absence of real-world context, or any wording and diagrams. Our book must add the problem-first narrative and a much slower mathematical on-ramp.

**Where it is insufficient:** project framing, practical design trade-offs, digital implementation, robust/optimal/adaptive/intelligent control, safety, and assessment. Use it alongside Nise, Ogata, Dorf and Bishop, and Burns, not instead of them.
