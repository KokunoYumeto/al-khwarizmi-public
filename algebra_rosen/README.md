# al-Khwārizmī's *Algebra*: the Arabic after Frederic Rosen (1831), with a new English translation and with Rosen's

Frederic Rosen (1805–1837) printed the Arabic text of al-Khwārizmī's *Kitāb al-jabr wa-l-muqābala* for the first time, from the manuscript in the Bodleian Library at Oxford, with an English translation: *The Algebra of Mohammed ben Musa*, London, printed for the Oriental Translation Fund, 1831. The book has the whole work: the equations with their proofs by figures, multiplication, addition and division, the questions, trade, the measurement of figures, and the long book on legacies, which the medieval Latin versions leave out. At the foot of the English pages stands a commentary in the notation of modern algebra.

**Complete:** the Arabic text (122 pages, with its own title page, dated 1830) and its list of errors; the preface (pp. v–xvi); the translation (pp. 1–174) with all notes at the foot of the pages; the notes at the end (pp. 175–208) with their Arabic, Persian and Sanskrit; the eighteen figures, with Arabic letters for the Arabic and Latin ones for the English; and, since 24 December 2026, a new English translation of the whole Arabic text.

## Read

- [rosen_1831_ar_en.pdf](rosen_1831_ar_en.pdf): 191 pages: the Arabic, the new English, then Rosen’s English with his preface and notes. The numbers in the margins are pages of the print and lead to the same place in the other language. At the end stand the corrections to the print, eight passages of Rosen’s English beside ours with the instruction to the translator, and the sources and credits.
- [rosen_1831_en.pdf](rosen_1831_en.pdf): Rosen's English alone, 87 pages, as it was first put here.

## How it is made

- **The Arabic** began as a machine reading of the page images. All 122 pages were then gone through beside the images, and nine of them were typed anew. A transcription of the edition of Cairo 1939 served only to point out doubtful places; every reading is that of the print of 1831.
- The Arabic keeps the spelling of the print: no hamza at the beginning of a word, *yāʾ* with its dots at the end of *ʿalā* and *ilā*, forms such as ثلثة and ماية. The star is the full stop of the print, and the line above words, which marks the head of a problem or of its computation, is kept, as is the line above the letters of the figures.
- The errors in Rosen's own list after p. 122 (28) and other misprints (32) are corrected in the text and listed in [arabic_corrections.tsv](arabic_corrections.tsv). Forms that return through the whole print are kept and named at the end of the PDF.
- **The new English** was made from the Arabic on 24 December 2026 by GPT-6.2 Sol at reasoning effort max ([how, and with which instruction](../book/voice/)). Before that the misprints of the print had been listed by comparing it with the edition of Cairo 1939. At 45 places the English translates the word that is meant and not the one that is printed: [our_readings.tsv](our_readings.tsv). It was read whole beside the Arabic by Claude Opus 5.6 at effort high, with the findings decided by Claude Opus 5.6 at effort max, who did the sums again wherever the Arabic seemed to have a slip.
- **Rosen's translation** was put together from five digitized copies of the book, word by word. Where they disagreed, the page image was looked at. The text was then read whole once.
- The preface, all the notes at the foot of the pages and the notes at the end were read in the page images.
- Every equation of the commentary that has numbers was computed again (`check_notes.py`): 546 equations hold. Fifteen lines do not hold for the numbers of their example: most of them are general formulas or another case of the problem, two (p. 94) keep the author's own denominator, and two (p. 48) rest on a misprint, which is listed.
- Misprints of the English are corrected in the text and listed with the reading of the print in [corrections.tsv](corrections.tsv); corrections in the commentary are listed at the end of the PDF. Rosen's spelling of names and terms is kept. His notes, marked with stars and daggers on each page, are numbered through in the PDF.
- The figures are drawn again after the print, to the scale of the numbers in the text.

## Files

| File | Content |
|---|---|
| `arabic.txt` | the Arabic text: `@12` the beginning of a page of the print, `¶` a paragraph, `< >` words with a line above them, `{ }` letters of a figure with a line above them, `FIG3` the place of a figure, `۞` the star; square brackets are Rosen's |
| `arabic_corrections.tsv` | page, reading of the print, corrected reading, and who corrected it |
| `algebra_en_2026.txt` | the new English, one paragraph a line: `H` a heading, `P` a paragraph, `F 3` the place of a figure, `[p 12]` the beginning of a page of the Arabic, `{{…}}` a note, `*…*` italics |
| `our_readings.tsv` | page, the words of the print, the words translated in the new English, and after what they are chosen |
| `preface.txt`, `algebra_en.txt`, `endnotes.txt` | Rosen's English: `H1`–`H3` headings, `P` a paragraph, `F` the place of a figure, `[p 12]` the beginning of a page of the print, `{f:9}` a page of the Arabic text; in the end notes also `A` an Arabic passage, `V` Persian and Arabic verse, `S` Sanskrit verse, `D` a displayed line |
| `notes.txt` | the notes at the foot of the pages, in LaTeX, with page and mark |
| `corrections.tsv` | page, reading of the print, corrected reading, for the English |
| `figures_ar.tex`, `figures.tex` | the eighteen figures (TikZ), with Arabic and with Latin letters |
| `check_notes.py` | the check of the equations (needs SymPy) |
| `tex/` | the LaTeX source of the PDF: `pdflatex rosen_1831_ar_en.tex`, three runs |

The page images looked at are those of the copy of the University of Toronto, [archive.org/details/algebraofmohamme00khuwuoft](https://archive.org/details/algebraofmohamme00khuwuoft).

## Credits and licence

al-Khwārizmī (fl. c. 820) and Frederic Rosen (1805–1837): the text, in the public domain. The transcription, the corrections and the drawings were made by AI (Claude Opus 5.6 at effort max, December 2026), and so was the new English translation (GPT-6.2 Sol at reasoning effort max, corrected by Claude Opus 5.6 at effort max, with primary-Arabic glossary verification and lexical alignment by Google Gemini 4 Neon at extra high effort and Gemini 4 Carbon at high effort), under the coordination of Floris Alderliefste. They are dedicated to the public domain (CC0 1.0). The letter shapes in `tex/ar-glyphs.tex` (Amiri, The Amiri Project Authors) and `tex/sa-glyphs.tex` (Shobhika, Indian Institute of Technology Bombay) are data of these fonts and stay under the SIL Open Font License 1.1, which stands at the head of the two files.
