# al-Khwārizmī's *Algebra* in the English of Frederic Rosen (1831)

Frederic Rosen (1805–1837) printed the Arabic text of al-Khwārizmī's *Kitāb al-jabr wa-l-muqābala* for the first time, from the manuscript in the Bodleian Library at Oxford, with an English translation: *The Algebra of Mohammed ben Musa*, London, printed for the Oriental Translation Fund, 1831. His translation has the whole work: the equations with their proofs by figures, multiplication, addition and division, the questions, trade, the measurement of figures, and the long book on legacies, which the medieval Latin versions leave out. At the foot of the pages stands a commentary in the notation of modern algebra.

**Complete:** the English half of the book: the preface (pp. v–xvi), the translation (pp. 1–174) with all notes at the foot of the pages and the eighteen figures, and the notes at the end (pp. 175–208) with their Arabic, Persian and Sanskrit. **Still to come:** Rosen's Arabic text (122 pages).

## Read

- [rosen_1831_en.pdf](rosen_1831_en.pdf): 87 pages. The numbers in the right margin are the pages of the print; those in brackets in the left margin are the pages of the Arabic text, where Rosen gives them. At the end stand the corrections to the print, and the sources and credits.

## How it is made

- The translation was put together from five digitised copies of the book, word by word. Where they disagreed, the page image was looked at. The text was then read whole once.
- The preface, all the notes at the foot of the pages and the notes at the end were read in the page images.
- Every equation of the commentary that has numbers was computed again (`check_notes.py`): 546 equations hold. Fifteen lines do not hold for the numbers of their example: most of them are general formulas or another case of the problem, two (p. 94) keep the author's own denominator, and two (p. 48) rest on a misprint, which is listed.
- Misprints are corrected in the text and listed with the reading of the print in [corrections.tsv](corrections.tsv); corrections in the commentary are listed at the end of the PDF. Rosen's spelling of names and terms is kept. His notes, marked with stars and daggers on each page, are numbered through in the PDF.
- The figures are drawn again after the print, to the scale of the numbers in the text.

## Files

| File | Content |
|---|---|
| `preface.txt`, `algebra_en.txt`, `endnotes.txt` | the text: `H1`–`H3` headings, `P` a paragraph, `F` the place of a figure, `[p 12]` the beginning of a page of the print, `{f:9}` a page of the Arabic text; in the end notes also `A` an Arabic passage, `V` Persian and Arabic verse, `S` Sanskrit verse, `D` a displayed line |
| `notes.txt` | the notes at the foot of the pages, in LaTeX, with page and mark |
| `corrections.tsv` | page, reading of the print, corrected reading |
| `figures.tex` | the eighteen figures (TikZ) |
| `check_notes.py` | the check of the equations (needs SymPy) |
| `tex/` | the LaTeX source of the PDF: `pdflatex rosen_1831_en.tex`, three runs |

The page images looked at are those of the copy of the University of Toronto, [archive.org/details/algebraofmohamme00khuwuoft](https://archive.org/details/algebraofmohamme00khuwuoft).

## Credits and licence

al-Khwārizmī (fl. c. 820) and Frederic Rosen (1805–1837): the text, in the public domain. The transcription, the corrections and the drawings were made by AI (Claude Opus 5.6 at effort max, December 2026), under the coordination of Floris Alderliefste; no person has proofread them. They are dedicated to the public domain (CC0 1.0). The letter shapes in `tex/ar-glyphs.tex` (Amiri, The Amiri Project Authors) and `tex/sa-glyphs.tex` (Shobhika, Indian Institute of Technology Bombay) are data of these fonts and stay under the SIL Open Font License 1.1, which stands at the head of the two files.
