# Write for a model

For a `SKILL.md`, a `CLAUDE.md`, an agent's instructions or a prompt, in place of `SKILL.md`'s For humans.

- **Explain the why**: a model follows a rule more reliably when it knows the reason, so spend words there.
- **Give the aim and what good looks like before any steps**, and fix a step only where a failure showed that its order or completeness matters: a capable model given the goal finds a better route than a script allows.
- **Put what matters most first**: a long file is read in part and a truncation drops its tail, so the rule whose breach costs most comes early.
- **Keep the entry file lean**, and push depth into files that load only when needed.
- **Density is fine and polish is waste**: no emoji, badges, collapsible sections or full stops for consistency's sake.
  Leave dense reasoning whole rather than in sub-bullets for looks, since dashes, semicolons and parentheses read well.
- **Use bold as a label where a rule starts**, never to force compliance, which it barely does; say importance in words ("mandatory, not advisory").

**A `CLAUDE.md`, or anything else printed every session**:

- **Holds only what departs from the model's defaults or is particular to the user**: "be concise" and "match the surrounding code" are wasted lines, as is "this file contains …".
- **Phrases every line as a command.**
- **Has a word budget**, since it grows a sentence a fix and nobody restructures it: each addition says in its commit what it merged, moved or shortened to make room, and a file near its budget is rewritten whole rather than patched.
- **Is judged whole**, as a README is, for length and order as well as truth, never only by the lines a change touched.
