# How the English was made

The English of 2026 in this book was made on 24 December 2026: the *Algebra* from the Arabic, and once more from the Latin of Gerard of Cremona; the arithmetic and the rules of the astronomical tables from the Latin; Julius Ruska's treatise and Heinrich Suter's introduction and commentary from the German. Frederic Rosen's English of 1831 stands beside ours. Suter's glossary and index and the words in his tables have their English of October 2026.

## The instruction

The translator, GPT-6.2 Sol (OpenAI) at reasoning effort max, got the text in whole paragraphs, a glossary, and rules: every sentence in full, nothing added, the numbers as they stand, a mistake of the original translated as it is and reported. About the voice it got one general text, the same for the Arabic, the Latin and the German. It asks the translator to imagine the author speaking today, the same person with the same temper, and it ends with this:

> Keep the original imagery. Be exactly as formal as the author intended to sound: if the English sounds more formal than the author would have sounded to their audience then, it is too formal; if it sounds less formal, it is not formal enough.

It says nothing about al-Khwārizmī himself. The day before we had done it another way: a page on how he talks, with sentences of his and our English for them, went to the translator. That made him talk more than he does, and our sample sentences came back word for word. So we gave the same passages to the same model with five different prompts and compared: [prompts_compared.md](prompts_compared.md). The English of 23 December and the pages that belonged to it are in the history of this folder.

## The steps

1. The Arabic print of 1831 was compared word by word with the edition of Cairo 1939, and its misprints were listed. Where the print has a wrong letter or has lost a few words, the translation follows what is meant; the places are in [../../algebra_rosen/our_readings.tsv](../../algebra_rosen/our_readings.tsv) and in the appendix of the book.
2. The translation: 26 requests over the batch interface, $6.21 together. One request with a part of Suter's introduction was refused by the filter of the interface, for no reason that we can see in the text; divided in two, it went through.
3. Programs compared the numbers, page marks, notes, links, formulas and Arabic words with the originals.
4. Four readers (Claude Opus 5.6 at effort high) read the *Algebra* from the Arabic and from the Latin, the rules of the tables, Ruska's treatise and Suter's introduction and commentary whole beside the originals. To see how well they read, changes of meaning had been put into their copies in 42 places; they found all 42. Their 96 other findings were decided one by one (Claude Opus 5.6 at effort max), who also read the arithmetic whole beside the Latin. Slips of the originals that the translator had reported were reckoned again or looked up, and the real ones have a note.
5. Wherever the original seemed to have a slip, the sums were done again. What the numbers show to be meant stands in the English; a note or the list in the appendix says so.

No person has proofread the English.

| Work | Words of the original | Words of the English | Cost of the translation |
|---|---|---|---|
| *Algebra*, from the Arabic | 20,400 | 32,700 | $1.30 |
| *Algebra*, from Gerard's Latin | 10,300 | 13,200 | $0.51 |
| Arithmetic, from the Latin | 6,700 | 8,800 | $0.25 |
| Rules of the tables, from the Latin | 8,800 | 12,300 | $0.53 |
| Ruska's treatise, from the German | 39,100 | 43,700 | $1.53 |
| Suter's foreword, introduction and commentary, from the German | 37,700 | 41,200 | $2.08 |

## What we noticed

- In the preface the Arabic says that the scholars' pains are small beside the good name they leave. Rosen has it the other way round, and so had two of the five trial versions. A good prompt does not replace reading the translation beside the original.
- The programs passed every number, link and Arabic word. The readers still found places to mend, mostly technical words that changed within a chapter.
- Many slips of the originals show only in the sums: a ninth for two ninths, 440 for 444. The translator reported most of them. Somebody still has to do every sum.
- We were not sure whether the English should say God or Allah. It says God, because the version we preferred as a whole says so; *in shāʾ Allāh* stays, as inshallah. If you know more about this than we do, please tell us in an [issue](https://github.com/KokunoYumeto/al-khwarizmi-public/issues).

## Files

| File | Content |
|---|---|
| [prompts_compared.md](prompts_compared.md) | the same passages of al-Khwārizmī and al-Battānī under five prompts, and what each prompt gave |
| [translation_general_example.txt](translation_general_example.txt) | the fifth prompt of that trial, whole, as it was sent for the *Algebra* |
| `instructions_algebra_arabic.txt`, `instructions_algebra_latin.txt`, `instructions_arithmetic_latin.txt`, `instructions_tables_latin.txt`, `instructions_ruska_german.txt`, `instructions_suter_german.txt` | the instructions as they were sent, each with its glossary |
| `instructions_reading.txt` | the brief for the readers |

To do the same for another book, take the instructions and exchange the glossary, the names and the examples of small words. Everything in this folder is dedicated to the public domain (CC0 1.0).
