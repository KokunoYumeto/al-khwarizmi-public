# al-Khwārizmī: Arithmetic, Algebra, Astronomical Tables

One book with three works of al-Khwārizmī (fl. c. 820), in the languages in which they have come down to us and in English, with the older editions and studies that opened them to modern readers. 908 pages.

**[Read the PDF](al-khwarizmi_ar_la_de_en.pdf)**

## What it holds

| Part | Text | PDF pages |
|---|---|---|
| Arithmetic | *Algoritmi de numero Indorum*: the Latin of the twelfth century after Boncompagni (1857), with an English translation | Latin 10, English 20 |
| Algebra | the chapters in all their versions, side by side | 30 |
| | the Arabic text after Frederic Rosen (1831) with a new English translation, and Rosen’s own translation with his preface and notes | Arabic 31, English 80, Rosen 124 |
| | the Latin of Gerard of Cremona after Libri (1838), with an English translation | Latin 207, English 224 |
| | Julius Ruska, *Zur ältesten arabischen Algebra und Rechenkunst* (1917), with an English translation | German 242, English 313 |
| Astronomical tables | the 37 chapters of rules and the 116 tables in the Latin of Adelard of Bath, after Maslama of Córdoba, with the introduction and commentary of Heinrich Suter (1914), and an English translation | Latin 384, German 532, English 632 |
| Appendix | notes on the text of the arithmetic, corrected misprints, a glossary in Arabic, Latin, German and English with references, numbers and signs, Rosen’s English beside ours with the instruction to the translator, sources and credits | 873–908 |

The numbers in the margins are the pages of the old prints; each opens the same page in the other language.

## Files

| File | Content |
|---|---|
| `al-khwarizmi_ar_la_de_en.pdf` | the book |
| `tex/` | its LaTeX source. One run of `pdflatex main.tex` sets the whole book, because the page numbers and links are stored in two files. After a change of the text, take the line `\usepackage{onepass}` out of `main.tex` and run pdfLaTeX until the references settle. |
| `voice/` | how the English of 2026 was made: the instructions as they were sent, the same passages under five prompts, the readings and the costs |
| `glossary.tsv` | the glossary, one term a line, with the page of the work that each term is taken from |

The Arabic, Hebrew and Sanskrit letters are drawn from shapes in the files `tex/*-glyphs.tex`, so no fonts for these scripts are needed. The text in the source is ordinary Unicode.

## How it was made

- **Arithmetic:** transcribed line by line from the print and compared, word by word, with the pictures of the Cambridge manuscript: [../arithmetic/](../arithmetic/).
- **Algebra, Rosen:** [../algebra_rosen/](../algebra_rosen/). **Gerard of Cremona:** [../algebra_gerard/](../algebra_gerard/). **Ruska:** [../algebra_ruska/](../algebra_ruska/).
- **Astronomical tables:** transcribed line by line, and many of the tables computed again: [../zij/](../zij/).

These folders have the texts as data, the lists of corrections and the programs of the checks. In the book the misprints of the prints are corrected in the text and listed in the appendix with the printed reading; the line-by-line transcriptions of the arithmetic and of the tables keep the print as it is.

To translate the book into another language, start from `ar-la.tex`, `ro-ar.tex`, `ge-la.tex` and `zi-la.tex`, the texts of the works, with the English files `ar-en.tex`, `ro-ne.tex` (ours) and `ro-en.tex` (Rosen’s), `ge-en.tex` and `zi-en.tex` beside them; `rk-de.tex` and `zi-de.tex` hold the German studies. Build a glossary with references in the target language first. Leave the commands `\Pg`, `\PgA`, `\PgE`, `\Go`, `\GoX`, `\GoA` and `\Vm` and all formulas where they stand, because they carry the pages, the links and the readings.

## Credits and licence

The works of al-Khwārizmī, Gerard of Cremona and Adelard of Bath and the editions and studies of Rosen, Libri, Boncompagni, Suter and Ruska are in the public domain in the European Union and in the United States. The transcriptions, the English translations other than Rosen's, the notes, the drawings and the typesetting were made by AI under the coordination of Floris Alderliefste: Claude Opus 5.5 at effort max transcribed the arithmetic and Suter's volume and translated Suter's glossary and index and Boncompagni's Italian (October 2026); GPT-6.2 Sol at reasoning effort max translated the Arabic *Algebra*, the three Latin works, Ruska’s treatise and Suter’s introduction and commentary (24 December 2026); Google Gemini 4 Neon at extra high effort and Google Gemini 4 Carbon at high effort compiled the 816-quotation primary Arabic glossary ([../algebra_rosen/old_readers/](../algebra_rosen/old_readers/)) and aligned the *Algebra* terminology and 93-row glossary (25–26 December 2026); Claude Opus 5.6 read these translations whole beside the originals (effort high; the arithmetic at effort max) and decided every finding (effort max); Claude Opus 5.6 at effort max also made the rest and set the book (December 2026). They are dedicated to the public domain (CC0 1.0). The letter shapes in `tex/ar-glyphs.tex` (Amiri, The Amiri Project Authors), `tex/he-glyphs.tex` (Noto Serif Hebrew, The Noto Project Authors) and `tex/sa-glyphs.tex` (Shobhika, Indian Institute of Technology Bombay) are data from these fonts and remain under the SIL Open Font License 1.1, whose text stands at the head of each file.
