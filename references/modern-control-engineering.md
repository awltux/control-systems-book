# Modern Control Engineering — Reference Summary

| Field | Detail |
|---|---|
| Source file | [ModernControlEngineering.pdf](<ModernControlEngineering.pdf>) |
| Author | Katsuhiko Ogata |
| Edition | Fifth edition, 2010; Pearson/Prentice Hall |
| Extent | 905 PDF pages |
| Intended reader | Senior engineering students with prior differential equations, Laplace transforms, vector-matrix methods, circuits, mechanics, and introductory thermodynamics |
| Main strength for this project | Detailed, worked procedures for classical design, PID control, frequency-domain methods, and state-space design |

> Internal reference note for the *Control Systems: From Beginner to Expert* project. It summarises the source and does not grant reuse of its figures, tables, examples, or exercise text.

## 1. What the book is

Ogata's text is a systematic treatment of the analysis and design of control systems, organised around clear procedures and worked examples. The preface states that it is written for senior engineering students in electrical, mechanical, aerospace, or chemical engineering and expects a substantial mathematical and engineering background. The author describes the intended style as avoiding unnecessarily heavy mathematical argument while providing proofs where they aid understanding. The result is a book that is more procedural and equation-led than Nise's, with a particularly strong collection of worked examples and end-of-chapter problems.

The book is divided into ten chapters. It covers mathematical modelling in both transfer-function and state-space form, mechanical/electrical and fluid/thermal plants, transient and steady-state response, Routh stability, root-locus design, frequency-response design, PID and modified PID controllers, and state-space analysis and design. The final chapter includes pole placement, observers, quadratic optimal control, and an introduction to robust control. It does not include a digital-control chapter, adaptive control, or intelligent control. Its distinctive contribution for us is depth of worked calculation and its careful treatment of PID and frequency-domain design.

## 2. Chapter map

Page numbers are PDF page positions from the embedded contents.

### Chapter 1 — Introduction to Control Systems (p. 12)

Historical development, examples of control systems, closed-loop versus open-loop control, and the general problem of design and compensation. It is a conventional but compact orientation.

### Chapter 2 — Mathematical Modeling of Control Systems (p. 24)

Transfer functions and impulse-response functions, automatic control-system block diagrams, modelling in state space, state-space representation of scalar differential-equation systems, MATLAB transformations, and linearisation of nonlinear models. There is a substantial worked-example section and a problem set. The chapter establishes both the Laplace and state-space languages early.

### Chapter 3 — Mathematical Modeling of Mechanical Systems and Electrical Systems (p. 74)

Mechanical and electrical models with many worked example problems. It is the main source for translating physical laws into linear differential equations and then into transfer functions.

### Chapter 4 — Mathematical Modeling of Fluid Systems and Thermal Systems (p. 111)

Liquid-level, pneumatic, hydraulic, and thermal systems. This is one of the few supplied sources that treats process-type plants in detail, making it important for our greenhouse and water-tank examples. It includes worked examples and problems.

### Chapter 5 — Transient and Steady-State Response Analyses (p. 170)

First-, second-, and higher-order systems, MATLAB transient-response analysis, Routh's stability criterion, effects of integral and derivative control actions on performance, and steady-state errors in unity-feedback systems. The chapter connects standard inputs, time response, stability, and error analysis.

### Chapter 6 — Control Systems Analysis and Design by the Root-Locus Method (p. 280)

Root-locus construction, MATLAB plotting, positive-feedback root loci, the root-locus design approach, lead/lag/lag-lead compensators, and parallel compensation. The subsequent worked examples and problems are extensive.

### Chapter 7 — Control Systems Analysis and Design by the Frequency-Response Method (p. 409)

Bode diagrams, polar plots, log-magnitude-versus-phase plots, the Nyquist stability criterion, stability analysis, relative stability, closed-loop frequency response, experimental transfer-function determination, and lead/lag/lag-lead compensator design. It is the broadest frequency-domain treatment among the supplied books.

### Chapter 8 — PID Controllers and Modified PID Controllers (p. 578)

Ziegler-Nichols tuning, frequency-response PID design, computational optimisation of PID parameters, modified PID schemes, two-degrees-of-freedom control, and zero-placement approaches. This is the most detailed dedicated PID treatment in the reference set.

### Chapter 9 — Control Systems Analysis in State Space (p. 659)

State-space representations of transfer-function systems, MATLAB transformations, solution of the time-invariant state equation, vector-matrix results, controllability, and observability. The chapter prepares the machinery for state-space design.

### Chapter 10 — Control Systems Design in State Space (p. 733)

Pole placement, servo-system design, state observers, regulator/observer designs, quadratic optimal regulator systems, and an introductory robust-control section. The worked examples show the complete sequence from model to gain to observer.

### Appendices

Laplace-transform tables (p. 870), partial-fraction expansion (p. 878), vector-matrix algebra (p. 885), references, and an index. The appendices are directly useful for our math-reference material, subject to original presentation and permissions.

## 3. Mathematical and visual character

The source is strongly formula-centred. Its core equation families include differential equations, Laplace transforms, transfer functions, characteristic polynomials, first- and second-order standard forms, step/ramp/impulse response formulas, Routh arrays, root-locus magnitude and phase conditions, Bode/polar/Nyquist plots, PID transfer functions, state-space matrices, state-transition matrices, controllability/observability matrices, pole-placement equations, observer equations, and the algebraic Riccati equation. The derivations are often shown step by step.

The book is black-and-white and conventional in appearance. It uses line drawings of mechanical and electrical systems, block diagrams, response curves, root-locus plots, Bode/Nyquist diagrams, and tables. The supplied PDF has a very large number of vector drawings but almost no embedded image objects, meaning the figures are native line art rather than photographs. The worked examples and "Example Problems and Solutions" sections are the dominant pedagogical feature; they include full solution steps, not just answers. MATLAB commands are integrated into the text without making the mathematics dependent on MATLAB.

For a beginner, the density is high: an equation frequently occupies several consecutive lines, and the assumptions behind a model can be tucked into the preceding sentence. Our book must be more explicit about what a formula represents, its units, and when it is valid.

## 4. Strengths

- Comprehensive classical design sequence from modelling through root locus, frequency response, and PID.
- Especially strong on detailed worked examples and complete solution procedures.
- Fluid, thermal, pneumatic, and hydraulic modelling support our process-plant examples.
- Dedicated PID chapter with tuning rules, frequency-design methods, and modifications.
- State-space analysis and design are developed far enough to support optimal control and observers.
- Appendices provide practical mathematical reference material.
- The book's deliberate avoidance of excessively formal proofs makes it useful for readers who need calculation procedures after the concepts have been introduced elsewhere.

## 5. Limitations and cautions

- Assumes substantial prior mathematics and engineering; it is not suitable for readers with only secondary-school mathematics.
- No digital-control, adaptive-control, intelligent-control, or networked-control chapter. Robust control is only an introduction at the end of Chapter 10.
- The visual presentation is utilitarian; there are few photographs, project threads, or design-company contexts. Nise and Dorf are stronger on those dimensions.
- Worked examples are numerous but often dense. A reader without strong algebra can lose the physical thread.
- The source uses older edition conventions and MATLAB scripts. These are useful for reference but should not dictate our tools or interface.
- Formulas, examples, problems, tables, and figures remain copyrighted; use them to verify methods, not to stock our book.

## 6. How this book will use it

Ogata is the primary **worked-procedure and verification reference** for the classical core, process modelling, PID, and state-space design. Use it to check a derivation, a standard form, a tuning procedure, or a design sequence; use Nise or Dorf for the teaching narrative and Burns for the modern survey.

| Outline chapters | Use of Ogata |
|---|---|
| 1–3, 5 | Control-system definition, open/closed loop, transfer-function and Laplace methods |
| 6–10 | Mechanical, electrical, fluid, thermal, and process models; block diagrams; linearisation; state-space modelling |
| 12–14 | Time response, standard inputs, higher-order systems, and Routh stability |
| 15 | Routh criterion and parameter-dependent stability |
| 16–17 | Integral/derivative action, steady-state errors, tracking, and disturbance behaviour |
| 18, 22 | Root-locus analysis and lead/lag/lag-lead design |
| 19 | PID structure, Ziegler-Nichols tuning, frequency PID design, modified PID, and implementation-oriented choices |
| 20–21 | Bode, polar, log-magnitude/phase, Nyquist, margins, and relative stability |
| 24–25 | State-space solutions, transfer-function realisations, controllability, and observability |
| 26–27 | Pole placement, observers, servo design, and quadratic optimal regulation |
| 28 | Introductory robust-control material only |
| 33 | Linearisation as the bridge to nonlinear models |

**What to borrow:** the order of worked calculations, the PID design procedures, the frequency-response design algorithm, the state-space design sequence, and the appendices as models for compact reference material.

**What not to borrow:** the assumption of advanced prerequisites, the absence of digital/modern frontiers, the dense style, or any source examples, figures, tables, or wording. Calculations in our book must be independently implemented and verified.

**What it does not supply:** the beginner's on-ramp, digital implementation, intelligent or adaptive control, substantial robustness beyond an introduction, and a safety/professional-practice treatment. Those must be supplied by other sources or written as clearly labelled extensions.
