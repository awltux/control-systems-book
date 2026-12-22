# Control Systems Engineering — Reference Summary

| Field | Detail |
|---|---|
| Source file | [ControlSystemsEngineering.pdf](<ControlSystemsEngineering.pdf>) |
| Author | Norman S. Nise |
| Edition | Seventh edition, 2015; ISBN 978-1-118-17051-9 |
| Extent | 943 PDF pages |
| Intended reader | Upper-division engineering students and capable self-study readers with prior calculus, differential equations, and physics |
| Main strength for this project | The clearest teaching apparatus among the supplied texts: outcomes, worked examples, skill checks, labs, case studies, and design problems form a repeatable chapter pattern |

> Internal reference note for the *Control Systems: From Beginner to Expert* project. It summarises the source; it does not license reuse of its figures, case studies, exercises, or text.

## 1. What the book is

Nise introduces control-systems theory and practice with an explicit emphasis on analysis and design of feedback systems. The preface describes the intended audience as upper-division engineering students, while noting that it can serve self-study readers who have mathematics through differential equations and an introductory physics background. It therefore sits well above our target reader's starting point, but its *organisation* is highly relevant: every chapter begins with learning outcomes and case-study outcomes, develops ideas through worked examples and short skill-assessment checks, and ends with a summary, review questions, problems, and sometimes laboratory work.

The book's most important distinguishing feature is its coherence. A practical case—the antenna azimuth position control system—runs through the chapters and gives the design work a persistent target. A control-design process is introduced explicitly, with six stages and cross-references to the chapters that support them. The book also treats the distinction between qualitative reasoning and calculation deliberately: it asks readers to predict how a root locus or frequency response *looks* before calculating it. That combination is worth adapting, provided we simplify the mathematics radically for our audience.

## 2. Chapter map

Page numbers are PDF page positions from the embedded contents.

### Chapter 1 — Introduction (p. 21)

A history of control systems, open- and closed-loop configurations, analysis and design objectives, the design process, computer-aided design, and the work of control engineers. The chapter introduces a case study and ends with questions, problems, and a cyber-exploration laboratory. Its six-step design process is a useful model for our own design-cycle framing.

### Chapter 2 — Modeling in the Frequency Domain (p. 53)

Laplace-transform review, transfer functions, electrical networks, translational and rotational mechanical systems, gears, electromechanical systems, electrical analogs, nonlinearities, and linearisation. This is the main classical modelling chapter. The many figures of physical systems with free-body and circuit diagrams make it a useful structural reference for how to present modelling without losing the physical picture.

### Chapter 3 — Modeling in the Time Domain (p. 135)

State-space representation, converting between transfer functions and state space, time-domain solutions, linearisation, and case studies. This chapter is optional in the book's own teaching scheme, which makes it a useful model for how to introduce state space without forcing it into every earlier derivation.

### Chapter 4 — Time Response (p. 177)

Poles, zeros, first- and second-order responses, additional poles and zeros, nonlinearity effects, and state-space time solutions. It is the main source for our treatment of time constants, damping, overshoot, and settling, with a strong graphical treatment of pole location and transient response.

### Chapter 5 — Reduction of Multiple Subsystems (p. 255)

Block diagrams, feedback analysis, signal-flow graphs, Mason's rule, state-space signal-flow representations, and similarity transformations. It provides more formal methods than our readers need at first, but the block-diagram and feedback-reduction sections are clear.

### Chapter 6 — Stability (p. 319)

Routh-Hurwitz stability, special cases, additional examples, and stability in state space. The chapter is procedural and well supported with worked examples and practice.

### Chapter 7 — Steady-State Errors (p. 355)

Error analysis for unity and non-unity feedback, static error constants, system type, disturbance errors, sensitivity, and state-space steady-state errors. Useful for our accuracy chapter, though it assumes Laplace-domain fluency.

### Chapter 8 — Root Locus Techniques (p. 401)

Definition and properties of the root locus, sketching and refinement, gain selection, generalised and positive-feedback loci, and pole sensitivity. The visual sequence from rules to sketch to design decision is a strong model for our root-locus chapter.

### Chapter 9 — Design via Root Locus (p. 469)

Cascade and feedback compensation, physical realisation of compensators, and case studies. It connects root-locus analysis to actual design choices rather than leaving the method as a plotting exercise.

### Chapter 10 — Frequency Response Techniques (p. 545)

Bode plots, Nyquist diagrams, stability via Nyquist, gain and phase margins, the relationships among frequency response, time response, and steady-state error, time delay, experimental transfer-function determination, and a case study. This is a particularly useful source for teaching how different representations answer different questions.

### Chapter 11 — Design via Frequency Response (p. 633)

Gain adjustment, lag, lead, and lag-lead compensation. The design procedures are clear and include case studies and problems.

### Chapter 12 — Design via State Space (p. 669)

Controller design, controllability, observer design, observability, and integral control for steady-state error. It introduces the key state-space design pair of state feedback and observers.

### Chapter 13 — Digital Control Systems (p. 727)

Computer modelling, the z-transform, digital transfer functions, block-diagram reduction, stability, steady-state error, z-plane transient response and gain design, cascade compensation via the s-plane, and implementation. This is a more implementation-aware digital chapter than Ogata's book provides.

### Appendices and end matter

Appendices cover symbols, MATLAB, Simulink, and LabVIEW tutorials. The book ends with a glossary, answers to selected problems, and an index. The appendix tutorials and the "Cyber Exploration Laboratory" are optional computer/hardware features, not mathematical prerequisites.

## 3. Mathematical and visual character

The source is a formula-rich, graph-rich textbook. Its mathematical core includes differential equations and Laplace transforms, transfer functions, block-diagram algebra, Routh arrays, root-locus constructions, Bode and Nyquist plots, steady-state error constants, PID/compensator transfer functions, state-space matrices, and controllability/observability tests. Equations are embedded in worked procedures and are frequently connected to a graph or block diagram.

The preface advertises approximately 800 photos, diagrams, graphs, and tables. The visual style matters pedagogically: physical system pictures sit beside free-body diagrams and block diagrams; root-locus and frequency-response plots are used to make parameter changes intelligible; and chapter-opening illustrations and learning outcomes establish the target before the mathematics. The design icon, MATLAB icon, state-space icon, and lab icon explicitly mark alternate routes through the text.

The supplied PDF is figure-heavy but generally text-accessible. The summary does not reproduce its colour photographs, annotated diagrams, plots, or tables. Any diagram we create for our book must be redrawn originally and must not be a tracing or close reproduction of a source figure. Formulas and procedures can inform our explanation, but the presentation must be independently written.

## 4. Strengths

- Best-in-set teaching architecture: outcomes, examples, skill checks, case studies, labs, and design problems are consistently placed.
- Strong design integration across root locus, frequency response, state space, and digital control.
- Qualitative reasoning is taught before calculation in several key topics, which is directly relevant to our secondary-school audience.
- Broad coverage of classical methods plus a workable introduction to state-space and digital design.
- Explicit mapping of the design process to chapters gives readers a route through the book.
- Labs and computer tools are positioned as optional enhancements rather than hidden prerequisites.
- Extensive worked examples and problems provide a supply of problem *types* (not to be copied).

## 5. Limitations and cautions

- Assumes calculus, differential equations, and physics; the book would be inaccessible without substantial bridging material.
- Long, formal treatment of transfer-function algebra and compensation procedures can obscure physical intuition unless we provide a problem-led explanation first.
- Case studies and labs use particular systems (for example, antenna positioning and myDAQ/Quanser equipment) that may not be available or affordable for our readers.
- No adaptive, intelligent, or dedicated robust-control chapter. Robustness appears mainly through margins and sensitivity, which is useful but not a substitute for a robust-design survey.
- The source's depth is uneven for our purposes: it is very strong on classical and digital content and less expansive on advanced research frontiers.
- Extensive figures, case studies, and exercise sets are copyrighted; they can be used to study patterns of exposition but not copied.
- Digital labs and tool-specific appendices should not be allowed to define our book's prerequisites.

## 6. How this book will use it

Nise is the primary model for **chapter architecture and classical-control teaching**, and a major source for the main sequence. It should be the first place to inspect when designing a chapter's learning outcomes, worked-example ladder, case-study thread, or design problem.

| Outline chapters | Use of Nise |
|---|---|
| 1–3, 5 | Opening problem framing, system configurations, design objectives, and systems language |
| 2, 4 | Problem-first presentation and the explicit design cycle |
| 6–10 | Modelling, block diagrams, linearisation, and state-space entry points |
| 12–15 | Time response, pole/zero effects, stability, and Routh-Hurwitz |
| 16–17 | Feedback analysis, steady-state error, sensitivity, and tracking |
| 18–23 | Root locus, design via root locus, Bode/Nyquist, margins, and lead/lag design |
| 24–26 | State-space analysis/design, controllability, observability, and observers |
| 27–28 | State-space optimal-control entry points; Nise does not replace the robust-control sources |
| 29–30 | z-domain modelling, digital stability, digital gain/compensation design, and implementation issues |
| 31–32 | Lab and design-process patterns, plus the working engineer's perspective; these chapters still need substantial synthesis from other sources |
| 37 | Case-study and design-problem structures for the capstone |

**What to borrow:** the alignment of outcomes, examples, practice, and design; the explicit design process; the systematic movement from qualitative understanding to calculation; the use of a persistent case; and the design-problem ladder.

**What not to borrow:** the assumption of advanced mathematics, the specific systems and lab equipment, the sequence's length, the MATLAB/LabVIEW pathways as requirements, or any figures, exercises, case texts, and wording. Our chapters must be much more gradual and problem-led.

**What it does not supply:** a ready-made path for readers with only secondary-school mathematics, detailed robust/adaptive/nonlinear control, or a safety-and-professional-practice treatment. Those gaps must be handled explicitly.
