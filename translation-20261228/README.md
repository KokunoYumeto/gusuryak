# How the English of the *Gusuryak* was made

GPT-6.2 Sol (OpenAI, reasoning effort max) translated the whole book from the Chinese on 28 December 2026: 758 paragraphs with the words of the tables, 41,651 characters, in eleven requests through the batch API. They cost $2.32. The translator had the prompt that we use for old works since 24 December 2026, what the old Chinese books and Choi himself say about the loaded words, the glossary, and rules. All of this is in [instruction.txt](instruction.txt). It was asked to say where the text cannot be right.

Then came the readings:

1. Claude Opus 5.6 (Anthropic, effort medium) read the English beside the Chinese from beginning to end, in six shares. To see how closely it reads, 48 words and numbers had been changed in its copy. It found 46. It also named 7 other places, and all of them were mended.
2. Claude Opus 5.6 (effort max) read the whole beside the Chinese, looked up on the enlarged scan every number that did not come out, and decided on every change. 26 paragraphs have signs that are read anew because a stroke is worn away in the print; the translator's remarks had pointed to many of them.

| File | Content |
|---|---|
| `instruction.txt` | What the translator was told. |
| `english-as-returned.jsonl` | The translation as the model gave it, one paragraph a line. `\Com{...}` marks what stands in small print, `{{S1}}` a row of small numbers or a number in rods. |
| `changes.tsv` | What was changed after that, with the words before and after. |
| `notes-of-the-translator.tsv` | Its remarks: `slip` a mistake of the text, `term` the choice of a word, `doubt` a doubt. |
| `brief-for-the-reader.md` | What the reader of the finished English was told. |
| `test-with-planted-changes.tsv` | The places that had been changed in the reader's copy, and which of them were found. |
| `findings-of-the-reader.tsv` | What the reader found besides. |

The numbers of the paragraphs are those of `passages.jsonl`.
