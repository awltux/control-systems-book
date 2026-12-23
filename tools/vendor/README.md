# Vendored Math Runtime

`katex.min.js` is KaTeX 0.16.47, used only by `tools/prepare_math.mjs` at build time. The build converts the book's LaTeX delimiters to static MathML, so the generated HTML and PDF do not load KaTeX or any other script at reading time.

KaTeX is MIT licensed. See [KATEX_LICENSE.txt](KATEX_LICENSE.txt). The upstream project is <https://katex.org>.
