# How the English was made

On 23 December 2026 the three Latin works in this book (the arithmetic, Gerard of Cremona's *Algebra*, the rules of the astronomical tables) and Julius Ruska's treatise were translated into English once more. The first English, of 22 December, was accurate, and stiff. The meaning is the same; the people who are speaking can now be heard. [Passages of both, beside the originals](samples.md).

## Why

Arabic, Latin, Persian, Sanskrit and Chinese authors have been translated for centuries in a voice that is not theirs: solemn, flowery, quaint. It comes from medieval versions made word for word, and from scholars who took it for granted that such people talked like that. Al-Khwārizmī did not. Where his Arabic survives he sits beside you with numbers and tells you what to do next, and what it comes to.

The Arabic of two of these works is lost, and the Latin that we have copies it word for word. So the translator was given a page on how he talks, made from the Arabic of his *Algebra*, with four passages of it and an English that keeps their effect, and with a list of the Arabic that stands behind the odd Latin: *scito quod* is *iʿlam anna*, "know that"; *si deus uoluerit* is *in shāʾa llāh*, "inshallah". For the rules of the tables the page describes two people, al-Khwārizmī and Adelard of Bath, who translated him and speaks up now and then himself. For Ruska it was made from his German.

What this changed: *al-jabr* and *al-muqābala*, *dirham*, *qafīz* and *inshallah* have their own names again. God is Allah where al-Khwārizmī speaks, and God where Gerard speaks about him. Numbers and words that a scribe got wrong are right in the English, with a note.

## How

1. A page on the author, made from the original alone (Claude Opus 5.6 at effort max).
2. The translation, in whole paragraphs, with a glossary for each work: GPT-6.2 Sol (OpenAI) at reasoning effort max, over the batch interface. The instructions are here exactly as they were sent.
3. The English of the three Latin works corrected, slips of the scribes put right with a note, the reckoning of every problem done again, and the *Algebra* written out once more beside the Latin (Claude Opus 5.6 at effort max).
4. All four works read whole beside the originals by a second reader (Claude Opus 5.6 at effort high, three agents). To measure the reading, 28 changes of meaning had been put into the readers' copies: "eastern" for "western", "add" for "take away". They found all 28, and 62 other places to mend, which were decided one by one (Claude Opus 5.6 at effort max).
5. Programs compared the numbers, page marks, notes, links, formulas and Arabic words with the originals.

No person has proofread the English.

| Work | Words of the original | Cost of the translation |
|---|---|---|
| Arithmetic | 6,600 | $0.27 |
| *Algebra* (Gerard) and rules of the tables (Adelard) | 18,600 | $0.99 |
| Ruska's treatise | 36,900 | $1.61 |

## What did not work

- The first English, made from the Latin sentence by sentence, was accurate and dead. "There will remain", "its rule will be that", "it is necessary that": this is Arabic syntax in Latin words in English.
- The translator began 213 of the 809 sentences of the *Algebra* with "So", because the Latin has *ergo* and *igitur* everywhere. Fifty are left.
- The programs passed Ruska's treatise: every number, link and Arabic word was in place. The readers still found 39 places to mend. In seven of them a label of our own request, "(goes on after an Arabic passage)", had come back as part of the text. In another a broken limb, which the Arabic word *al-jabr* sets, had become a fractional term: the German has one word for both.
- Some slips of the scribes the translator put right by itself, because the sums show them. Others it translated as they stand. Somebody has to do every sum.

## Files

| File | Content |
|---|---|
| [samples.md](samples.md) | passages: the original, the English of version 2, the new English |
| [alkhwarizmi.md](alkhwarizmi.md), [alkhwarizmi_tables.md](alkhwarizmi_tables.md), [ruska.md](ruska.md) | how the authors talk |
| `instructions_arithmetic.txt`, `instructions_algebra.txt`, `instructions_tables.txt`, `instructions_ruska.txt` | the instructions as they were sent, each with its glossary |
| `instructions_reading.txt` | the briefs for the second reader |

To do the same for another book or another language, take the instructions, write a page on your author from the original, and exchange the glossary. The method in general, and what we tried that did not work, is described in [METHOD.md](https://github.com/KokunoYumeto/modern-latex-manuscripts/blob/main/editions/METHOD.md). Everything in this folder is dedicated to the public domain (CC0 1.0).
