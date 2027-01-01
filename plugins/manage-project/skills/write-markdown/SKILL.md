---
name: write-markdown
description: >-
  Writing a document somebody will read: what that reader wants to know first, in their words and not the work's, then the house style for Markdown, and instructions written for Claude. Load it before a README, guide, report, letter, long pull request, CLAUDE.md or prompt, before reading the project it describes — even if the user just says "write this up", "draft the letter" or "tidy up this README".
---

# Write the document

Makes a document answer the question its reader comes with, in words they know, then lays it out.
**In an existing project match its documents' style** when adding to them; the style here is for one you start, rewrite or restyle, or where the user asks.

## The reader

1. **Before the first line, write down who reads it, the question they come with, and what they must do or decide.**
   That comes first, and the rest is laid out on their question (who does what on which day), not on how the work was done.
2. **Use no term they have not met**: a name coined during the work gives way to plain words, or is explained where it first stands; an acronym is expanded there, unless it is better known than its expansion (`API`, `CLI`, `HTTP`, `URL`).
3. **Follow the form of its kind.**
   A letter, a form or a claim keeps its own conventions, with no heading, bullet, bold or emoji unless that kind uses them, and of what follows takes only Words; the rest is for Markdown.
4. **Put each thing where its reader looks**: a maintainer's warning has no place in the setup path a new user reads.
5. **Read the whole again as somebody who has not seen the work, in place among its neighbours**, for its length and order as well as its truth, and mend the whole, never only the sentence complained of or the lines a change touched.
6. **Lose nothing in a rewrite unsaid**: hold a shortening, a rewrite or a merge against the old text with `git diff --word-diff`, and put back each clause that went, or name it to the user as left out, their own preferences first.

**Then choose the style of a Markdown document by who reads it**, since polish that helps a person wastes a model's context, and density that suits a model loses a person:

- **A person** (a README, a guide, a report, a changelog, an issue or pull request) skims, jumps to headings and copies code: `references/for-humans.md`.
- **A model** (`SKILL.md`, `CLAUDE.md`, an agent's instructions, a prompt) reads every word: `references/for-claude.md`.

## Words

- **Leave every line you keep true**: check each command, path and name against the project, in the part you edit or, when asked to shorten or rewrite, the whole file, and correct a stale one in the same edit, since one only reported still misleads.
  Where the mismatch may be the project's own bug, say so and leave the file; where the project does not show the right one, ask.
- **Every word earns its place**: cut filler, lead-ins ("It covers:" before a list that plainly elaborates the line above) and what the context already says (in a Claude Code repository, "any Claude Code plugins" is "any plugins").
- **Match the density of the neighbours**: read the comparable sections first and write to their scale, since sentences that each pass alone can still make a section three times as long.
  Push depth to a linked page or a reference file, and leave a pointer.
- **Be concrete**: a short example beats a paragraph describing one.
- **Write instructions in the imperative**, every sentence of the passage, since a step that slips into narration breaks the sequence; one saying what something is stays declarative.
- **Use British spelling** (organise, colour, behaviour); code keeps its own (`serialize`).

## Structure

- **Give each section something no other has**, and merge or cut a line that cannot say what it adds: sections may point to each other, never repeat each other, since a repeat drifts and the reader must guess which copy holds.
- **Nesting past `###`** usually means the document should split.
- **Headings are short labels in sentence case**, in the fewest exact words ("Toolchain", not "Toolchain Summary").
  A task section takes an imperative ("Set up on a new machine"), the `#` title of a how-to included; a catalogue section, or a document that names a thing, a noun ("Requirements").
- **Put a list with no order of its own in alphabetical order**, and keep one that means something (steps, priority, dependency).
- **Prefer a list to a table**, which is for comparison: one whose later columns only describe the first is a list in disguise.

## Formatting

- **One sentence a line**, never a hard wrap at a column, so that a reworded one is a one-line diff.
  In a GitHub issue, pull request or comment every newline shows as a line break, so there keep each paragraph on one line.
- **A top-level bullet's further sentences sit flush left**, a nested or numbered item's indented; a bold label stays on the line of its first sentence.
- **Bold the few words a scanner must not miss**, never a whole sentence; italics for a term being defined, or light stress; no underline, which needs raw HTML and reads as a link.
- **Put code in backticks**: filenames, commands, flags, identifiers, and the names of packages and tools, linked or not and in prose too ("`fastapi` validates the body"), in the code's spelling (`polars`, `numpy`).
  Only a proper noun that is not the package goes without: a company (Posit), a service (Redis), a product's formal name (Shiny for Python).

## Code blocks

- **Make a runnable block run as pasted**: commands as the reader will type them, single spaces, no columns lined up, no comments, the explanation in prose.
  A teaching example may keep its teaching comments.
- **Put a space between a flag and its value** (`--import-mode importlib`), and `=` only where a space would be misread.
- **Hold an example to its language's conventions**, in Python `write-python`, down to what `ruff` accepts, since the reader copies it and learns the habit the project's linter rejects.
