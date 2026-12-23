#!/usr/bin/env node
/*
 * Convert LaTeX math in the compiled Markdown to placeholder tokens.
 *
 * The placeholders survive Markdown rendering. tools/build_book.py replaces
 * them with the static MathML in the JSON map after rendering, before printing
 * the PDF. This keeps Markdown from rewriting underscores or asterisks inside
 * the MathML.
 */

import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { parseArgs } from "node:util";

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const katex = require(path.join(here, "vendor", "katex.min.js"));

const { values } = parseArgs({
  options: {
    input: { type: "string" },
    output: { type: "string" },
    map: { type: "string" },
  },
});

if (!values.input || !values.output || !values.map) {
  console.error(
    "usage: node tools/prepare_math.mjs --input book.md --output book.math.md --map book.math.json",
  );
  process.exit(2);
}

let text = fs.readFileSync(values.input, "utf8");

function protectFencedBlocks(source) {
  const lines = source.split("\n");
  const output = [];
  const blocks = [];
  let inFence = false;
  let fenceChar = "";
  let fenceLength = 0;
  let buffer = [];

  for (const line of lines) {
    if (!inFence) {
      const opening = line.match(/^\s{0,3}(`{3,}|~{3,})/);
      if (opening) {
        inFence = true;
        fenceChar = opening[1][0];
        fenceLength = opening[1].length;
        buffer = [line];
      } else {
        output.push(line);
      }
      continue;
    }

    buffer.push(line);
    const closing = line.match(/^\s{0,3}(`{3,}|~{3,})\s*$/);
    if (
      closing &&
      closing[1][0] === fenceChar &&
      closing[1].length >= fenceLength
    ) {
      const token = `@@PROTECTED_CODE_${blocks.length}@@`;
      blocks.push({ token, content: buffer.join("\n") });
      output.push(token);
      inFence = false;
      buffer = [];
    }
  }

  if (inFence) {
    const token = `@@PROTECTED_CODE_${blocks.length}@@`;
    blocks.push({ token, content: buffer.join("\n") });
    output.push(token);
  }

  return { text: output.join("\n"), blocks };
}

function protectInlineCode(source) {
  const spans = [];
  const protectedText = source.replace(/(`+)([\s\S]*?)\1/g, (match, _, code) => {
    const token = `@@PROTECTED_INLINE_${spans.length}@@`;
    spans.push({ token, content: match });
    return token;
  });
  return { text: protectedText, spans };
}

function restore(source, entries) {
  let result = source;
  for (const entry of entries) {
    if (!result.includes(entry.token)) {
      throw new Error(`missing placeholder while restoring: ${entry.token}`);
    }
    result = result.replaceAll(entry.token, entry.content);
  }
  return result;
}

const fenced = protectFencedBlocks(text);
text = fenced.text;
const inline = protectInlineCode(text);
text = inline.text;

const tokens = {};
let mathCount = 0;
const mathPattern =
  /(?<!\\)\$\$([\s\S]*?)(?<!\\)\$\$|(?<!\\)\$(?!\$)([^$\n]*?)(?<!\\)\$(?!\$)/g;

text = text.replace(mathPattern, (match, displayTex, inlineTex) => {
  const isDisplay = typeof displayTex === "string";
  const tex = (isDisplay ? displayTex : inlineTex).trim();
  const token = `@@MATH_${String(mathCount).padStart(4, "0")}@@`;
  mathCount += 1;

  const mathml = katex.renderToString(tex, {
    displayMode: isDisplay,
    output: "mathml",
    throwOnError: true,
    strict: "ignore",
  });
  const cssClass = isDisplay ? "math-display" : "math-inline";
  tokens[token] = `<span class="${cssClass}">${mathml}</span>`;
  return token;
});

text = restore(text, inline.spans);
text = restore(text, fenced.blocks);

fs.writeFileSync(values.output, text, "utf8");
fs.writeFileSync(
  values.map,
  JSON.stringify(
    {
      version: 1,
      katex: katex.version,
      tokenCount: mathCount,
      tokens,
    },
    null,
    2,
  ) + "\n",
  "utf8",
);

console.log(`Prepared ${mathCount} math expressions for static rendering.`);
