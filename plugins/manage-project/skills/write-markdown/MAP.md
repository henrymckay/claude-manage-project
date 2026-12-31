# Map of `write-markdown`

Makes a written document answer the question its reader comes with, in words they know, then lays it out.
**It loads** before a README, a guide, a report, a letter, a long pull request, a `CLAUDE.md` or a prompt.
**Beside it:** a `PLAN.md` takes its form from `plan-project`; a page's or message's own words are `design-interface`'s; what a report must contain is `review-project`'s; a skill's text is also `write-plugin`'s; chat replies are the user's output style.

| Section | What it gets Claude to do | Not here, but in | Tests |
|---|---|---|---|
| Description | Loads on "write this up" and "draft the letter" |  | untested |
| Write the document (opening) | Keep a project's own style, and know what this skill does not cover | the rules for a skill's text: `write-plugin` | untested |
| The reader | Lay the document out on the reader's question, in words they have met, read it again as somebody who has not seen the work, and lose nothing in a rewrite unsaid | what a report must contain: `review-project`, Hand it over | untested |
| Words | Keep each line true, needed, concrete and in the imperative where it instructs |  | untested |
| Structure | Give each section something no other has, under a short heading |  | untested |
| Formatting | Lay lines out so that a change shows as one line |  | untested |
| Code blocks | Give commands that run as pasted |  | untested |
| For humans | Put things where a person looks, one idea at a time, in the house style |  | untested |
| `references/for-claude.md` | Give a model the aim and reasons, the costliest rule first, within a word budget |  | untested |

**What Claude does differently:** Claude starts from what the reader wants to know and must do, coins no terms, reads the whole again as a stranger, and says what a shortening left out.

Every row reads "untested" until whoever holds the tests fills in that column, since the one who wrote the text has not seen them.
