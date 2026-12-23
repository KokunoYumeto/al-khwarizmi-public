# The arithmetic in English

This folder has two things: the Latin text of the treatise in English, and Boncompagni's own Italian in English.

## The Latin text

Read it in the bilingual reader, [../reader/algoritmi_la_en.pdf](../reader/algoritmi_la_en.pdf).

- [algoritmi_en.txt](algoritmi_en.txt): the translation, one line for each paragraph. The marks for pages, leaves and notes are explained at the head of the file.
- [notes.tsv](notes.tsv): 68 notes: where the print misreads the manuscript, where the manuscript itself is wrong, and the numbers of the examples, whose figures are missing in both. [small_differences.tsv](small_differences.tsv): 21 further differences between the print and the manuscript.
- [glossary.tsv](glossary.tsv): 30 terms, with references to D. E. Smith, *History of Mathematics* II (1925), L. C. Karpinski, *Robert of Chester's Latin Translation of the Algebra of al-Khowarizmi* (1915), and Smith and Karpinski, *The Hindu-Arabic Numerals* (1911).

The translation was made from the Latin alone. Where the print misreads the manuscript, it follows the manuscript. Where the manuscript has a wrong word or a wrong number, it gives what was meant, and the note gives what stands there; only the rule for multiplying fractions of the same kind (p. 18) is left as the manuscript has it. AI-translated by GPT-6.2 Sol at reasoning effort max on 23 December 2026, with a page before it on how al-Khwārizmī talks where his Arabic survives ([the pages and the method](../../book/voice/)); corrected by Claude Opus 5.6 at effort max, and read whole beside the Latin by a second reader of the same model at effort high. The numbers in the two were compared by program (`../reader/check_en.py`). The translation of 22 December, sentence by sentence and closer to the Latin wording, is in the history of this folder. No person has proofread it. Dedicated to the public domain (CC0 1.0).

## Boncompagni's Italian

Baldassarre Boncompagni printed the Latin arithmetic «Dixit Algorizmi» from the Cambridge manuscript Ii.6.5 in the first volume of his *Trattati d'aritmetica* (Rome, 1857), transcribed line by line in [../](../). His own matter is in Italian: the title page, the heading of the text, the folio marks of the manuscript in the margin and six footnotes on the lacunae of the manuscript and on its margin at the end. The files `italian_en.*` give all of it in English.

Read [italian_en.pdf](italian_en.pdf) (3 pages): each line as transcribed, beside its English.

## How it is made

- [italian_en.tsv](italian_en.tsv) has one row for each item: the lines of [../anchors.tsv](../anchors.tsv) that it covers and its English. `build_italian_en.py` stops unless every line of the title page, every line of the heading, every footnote line and every margin note has exactly one row, and writes `italian_en.tex` and `italian_en.pdf`.
- The Latin that Boncompagni quotes from the manuscript stands in italics, with an English rendering in parentheses; «guazal cora» is left as it stands.

## Credits

- Baldassarre Boncompagni: the edition (1857), in the public domain.
- The English: AI-translated (Claude Opus 5.5 at effort max), 2026. No person has proofread it. Dedicated to the public domain (CC0 1.0).
