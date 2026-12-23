# al-Khwārizmī's *Algebra* in the Latin of Gerard of Cremona, with an English translation

Gerard of Cremona (d. 1187) translated al-Khwārizmī's *Kitāb al-jabr wa-l-muqābala* from the Arabic at Toledo. His Latin has the introduction, the six kinds of equations with the figures that prove the rules, the chapters on multiplication and on addition and subtraction, the problems and the chapter on merchants' dealings; it leaves out the measurement of figures and the legacies. Guillaume Libri printed it in his *Histoire des sciences mathématiques en Italie*, vol. I (Paris, 1838), note XII, pp. 253–297, from manuscripts of the royal library in Paris. The modern critical edition is that of Barnabas Hughes (*Mediaeval Studies* 48, 1986, pp. 211–263); it was not used here.

**Complete:** the whole Latin text of Libri's print (88 paragraphs, six figures) and a full English translation.

## Read

- [gerard_la_en.pdf](gerard_la_en.pdf): the Latin, then the English, 41 pages. The numbers in the right margin are the pages of the print, those in the left margin the paragraphs; each opens the same place in the other language. At the end stand the corrections to the print, the Latin–English terms, and the sources and credits.

## How it is made

- The Latin was put together from six machine readings of digitised copies of the book. Where they disagreed, and at every odd reading, the page image was looked at. The text was then read whole once.
- The medieval spelling of the print stays, with its varying forms. Seventy-six errors of the print or of its manuscripts are corrected in the text and listed with the reading of the print in [corrections.tsv](corrections.tsv). Words in angle brackets ⟨ ⟩ are supplied.
- The English was made anew on 23 December 2026. Gerard translated word for word; the English does not copy his manner but lets al-Khwārizmī talk as he does in his Arabic, which survives ([the page on his voice and the method](../book/voice/)). It follows the Latin paragraph by paragraph, with one term for one meaning ([glossary.tsv](glossary.tsv), with references to Karpinski's Latin glossary of 1915). *Census* is “square” for the second power and “amount” where it is the quantity that a problem is about. *Al-jabr* and *al-muqābala* keep their names, *dragma* is the dirham, and *si deus voluerit* is inshallah.
- The number words of the two texts were compared by script (`check_numbers.py`), and the reckoning of every problem was computed again (`check_problems.py`).
- The figures are drawn to scale after the text.

## Files

| File | Content |
|---|---|
| `latin.txt`, `english.txt` | the two texts, one paragraph a line with the same numbers; `[p 254]` is the beginning of a page of the print, `{{…}}` a note, `F` the place of a figure |
| `corrections.tsv` | page, reading of the print, corrected reading |
| `glossary.tsv` | the terms, with their sources |
| `figures.tex` | the six figures (TikZ) |
| `check_numbers.py`, `check_problems.py` | the two checks |
| `tex/` | the LaTeX source of the PDF: `pdflatex gerard_la_en.tex`, three runs |

## Credits and licence

al-Khwārizmī (fl. c. 820), Gerard of Cremona (d. 1187) and Guillaume Libri (1803–1869): the text, in the public domain. The transcription, the notes and the drawings were made by AI (Claude Opus 5.6 at effort max, December 2026), and so was the English translation (GPT-6.2 Sol at reasoning effort max, gone through beside the Latin and written out once more by Claude Opus 5.6 at effort max, then read whole beside the Latin by a second reader of the same model at effort high), under the coordination of Floris Alderliefste. They are dedicated to the public domain (CC0 1.0).
