# Advanced Control Engineering — Reference Summary

| Field | Detail |
|---|---|
| Source file | [Advanced Control Engineering.pdf](<Advanced Control Engineering.pdf>) |
| Author | Roland Burns |
| Edition | 1st edition, 2001; ISBN 978-0-7506-5100-4 |
| Extent | 465 PDF pages |
| Intended reader | Undergraduate engineering students and readers who already have a foundation in calculus, differential equations, and linear systems |
| Main strength for this project | A compact bridge from classical control to digital, state-space, optimal, robust, and intelligent control |

> Internal reference note for the *Control Systems: From Beginner to Expert* project. It is not a substitute for the book, and it does not grant permission to reuse the source's figures, tables, exercises, or extended text.

## 1. What the book is

Burns presents a complete undergraduate control-engineering course that moves from the historical and practical meaning of feedback to advanced design methods. The treatment is deliberately compact compared with the larger US textbooks: ideas are developed through equations, block diagrams, design procedures, and worked examples rather than extensive prose. Classical material receives substantial space, but the later chapters are the feature that matters most for this project: they cover digital implementation, state-space methods, optimal and robust design, and an introduction to intelligent control (fuzzy logic, neural networks, and genetic algorithms).

The author's engineering orientation is visible in the topics chosen. Sampling and microprocessor implementation are treated as design subjects, not afterthoughts; the optimal-control chapter connects LQR, the Kalman filter, and LQG; robust control is approached through uncertainty, sensitivity, and H-infinity ideas. The book is therefore useful as a route map for the advanced half of our book, even where we need to expand or modernise its explanations.

## 2. Chapter map

Page numbers below are PDF page positions from the embedded contents; printed page numbers differ.

### Chapter 1 — Introduction to control engineering (p. 16)

A historical opening from early automatic devices to the Watt governor and later control practice. Burns then introduces the basic control vocabulary, the role of measurement and correction, and examples from engineering systems. There is a short summary and a problem set.

### Chapter 2 — System modelling (p. 28)

Differential-equation models are derived for a simple motor vehicle and then for mechanical, electrical, thermal, and fluid systems. The chapter develops stiffness, damping, inertia, electrical-network relations, and simple lumped-parameter models. It closes with further problems. This is a concise modelling reference rather than a broad survey of every physical domain.

### Chapter 3 — Time domain analysis (p. 50)

Laplace transforms are introduced as a tool for solving and combining system equations. Transfer functions, standard test inputs, and the time responses of first-, second-, and higher-order systems follow. Step-response performance is described using rise time, settling, overshoot, and related measures.

### Chapter 4 — Closed-loop control systems (p. 78)

The chapter builds the closed-loop transfer function, uses block-diagram reduction, handles multiple inputs, and derives transfer functions for common system elements. It introduces controllers for closed-loop systems and works through case studies. It is the main bridge between component modelling and loop design.

### Chapter 5 — Classical design in the s-plane (p. 125)

Stability leads to the Routh-Hurwitz criterion. The root-locus method is then developed and used to choose parameters and compensators in the s-plane. Design examples are supported by further problems.

### Chapter 6 — Classical design in the frequency domain (p. 160)

Frequency-domain analysis starts with complex-frequency ideas and Bode diagrams. Stability analysis in the frequency domain, relationships between open- and closed-loop frequency response, and compensator design follow. The chapter ends by connecting closed-loop frequency response to time response. This is one of the strongest sections for teaching why Bode and Nyquist plots are useful and how they guide compensation.

### Chapter 7 — Digital control system design (p. 213)

Microprocessor implementation, Shannon's sampling theorem, ideal sampling, and the z-transform are introduced before digital feedback systems and stability in the z-plane are analysed. Digital compensator design is then treated. The chapter connects implementation constraints to mathematical design rather than treating digital control as only a transform exercise.

### Chapter 8 — State-space methods for control system design (p. 247)

State-space equations, time and discrete-time solutions, and multivariable-system control are developed. This chapter provides the matrix-based language needed for the optimal and robust chapters and for the state-feedback and observer material in other sources.

### Chapter 9 — Optimal and robust control system design (p. 287)

The scope is unusually broad for a single chapter: the optimal-control problem, LQR, linear-quadratic tracking, the Kalman filter, LQG, robust control, H2 and H-infinity optimal control, robust stability and performance, and multivariable robust control. The chapter provides a map of the questions and tools but compresses derivations that other texts spread over several chapters.

### Chapter 10 — Intelligent control system design (p. 340)

Intelligent control is framed through perception, cognition, and action, then illustrated with fuzzy logic control, neural-network control, and genetic algorithms used in control design. The treatment is introductory and should be labelled as a survey in our book.

### Appendices

Appendix 1 (p. 395) is a sequence of MATLAB tutorials aligned with the book's main topics. Appendix 2 (p. 439) reviews matrix algebra. The book also has references/further reading and an index.

## 3. Mathematical and visual character

This is a heavily formulaic book. The core forms include linear differential equations, Laplace-domain transfer functions, block diagrams, characteristic equations, root-locus and Bode/Nyquist constructions, z-transforms, state-space equations, Riccati equations, Kalman-filter equations, and H2/H-infinity formulations. The advanced material is genuinely equation-led even where the prose is brief.

Visually, the book uses monochrome line drawings, block diagrams, response curves, and frequency-domain plots. The supplied PDF contains many vector graphics and illustrations, but the body text has an unusable legacy text encoding: extracted text often appears as garbled characters. The embedded contents are usable, and rendered pages are legible. I inspected representative rendered pages for the introduction, modelling, Bode design, digital design, optimal control, and intelligent control. Any page-level formula or figure claim in this summary should therefore be checked against a rendered page rather than against copied PDF text.

The supplied copy also has a replaced/watermarked front section, so the author, edition, and ISBN were confirmed from the publisher's listing rather than from the PDF cover. The publisher describes the book as a first edition dated 5 October 2001 by Roland Burns: [Elsevier listing](https://shop.elsevier.com/books/advanced-control-engineering/burns/978-0-7506-5100-4).

## 4. Strengths

- Compact coverage of an unusually wide range: classical, digital, state-space, optimal, robust, and intelligent control in one volume.
- Design-oriented treatment of digital control, including sampling and implementation context.
- Clear progression into state-space methods and multivariable control.
- A useful set of MATLAB tutorials that connect calculations to the chapters.
- Many worked examples and engineering case studies, with further problems at chapter ends.
- Monochrome diagrams are generally direct and readable; the emphasis is on the block diagram or response plot rather than decorative imagery.

## 5. Limitations and cautions

- The book assumes undergraduate-level calculus, differential equations, and linear-system background. It is not a suitable substitute for our opening mathematics chapters.
- Advanced chapters are compressed. LQR, LQG, H-infinity, robust performance, fuzzy control, neural control, and genetic algorithms receive introductions, not exhaustive treatments.
- There is no dedicated adaptive-control chapter. The intelligent-control survey should not be presented as adaptive control.
- The treatment reflects a 2001 view of advanced practice; later developments and modern software workflows are outside its scope.
- End-of-chapter further problems do not appear to have a complete solutions key in the book, so new exercises and verified solutions must be written for our project.
- The supplied PDF's garbled text layer makes automated extraction unreliable. Never use copy-and-paste text as the basis of an equation without checking the rendered page.
- The front matter is not intact, and the copy carries a commercial website watermark. Treat provenance carefully and do not redistribute the PDF.

## 6. How this book will use it

Burns is most valuable as a **compact advanced route map**, especially for Parts V–VII. It should be paired with Nise for teaching structure, Ogata for detailed derivations and worked design procedures, and Dorf and Bishop for robustness and design threads.

| Outline chapters | Use of Burns |
|---|---|
| 1, 3, 4 | Historical framing, system language, and the relationship between measurement and correction |
| 6–10 | Mechanical, electrical, thermal, and fluid modelling; block diagrams; state-space entry points |
| 12–15 | Time response, standard inputs, step-response specifications, stability, and root locus |
| 16–17, 19 | Closed-loop transfer functions, controllers, and design case studies |
| 20–23 | Frequency-domain analysis, Bode/Nyquist reasoning, compensator design, and the frequency/time-response link |
| 29–30 | Sampling, z-domain modelling, digital stability, and digital compensator design |
| 24–26 | State-space solutions and multivariable control |
| 27–28 | LQR, LQG, robust control, H2/H-infinity, and robust stability/performance as a survey |
| 34–35 | Neural, fuzzy, and genetic-algorithm material as a survey; it does not provide a full adaptive-control treatment |
| 37 | Advanced case-study and MATLAB threads that can inform capstone design options |

**What to borrow:** the advanced topic sequence, the connection between sampling and implementation, the use of concrete controller-design examples, and the decision to show optimal and robust methods together with their physical motivation.

**What not to borrow:** the assumption that a short derivation is enough for a beginner; the compressed notation-level treatment of advanced topics; or any figures, tables, worked problems, or wording. All diagrams and examples in our book must be original or properly licensed.

**Where it is insufficient:** our nonlinear-control and adaptive/learning-control chapters (33–34), the practical safety and professional-practice chapter (32), and extensive treatment of networked or hierarchical systems (36) require additional sources or must be written as clearly labelled surveys. Burns supports the *language* of advanced control better than it supports a complete beginner-to-expert teaching sequence.
