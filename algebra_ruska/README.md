# Julius Ruska on al-Khwārizmī's *Algebra* (1917), in German and English

Julius Ruska (1867–1949), *Zur ältesten arabischen Algebra und Rechenkunst*, Sitzungsberichte der Heidelberger Akademie der Wissenschaften, Philosophisch-historische Klasse, 1917, 2. Abhandlung (125 pages). Ruska reads al-Khwārizmī's *Algebra* in Arabic and tests, term by term, Rosen's translation of 1831 and what the histories of mathematics had made of it: what *aljabr* and *almuqābala* mean, how the unknown is named, how the inheritance problems are to be read, and what is known of the Arabic numerals, their names and the rule of three.

**Complete:** the whole treatise with its notes, its Arabic, Greek and Hebrew, its tables and its two indexes, in German and in a new English translation.

## Read

- [ruska_1917_de_en.pdf](ruska_1917_de_en.pdf): 146 pages, the English translation and then the German text. The numbers in the right margin are the pages of the print; each leads to the same page in the other language. The page numbers of both indexes are links. At the end stand the corrections to the print, and the sources and credits.

## How it is made

- The German text was typed from the page images and then compared word by word, by script, with the digitised text of the Internet Archive. Where the two differed in a number or a word, the page image was looked at again.
- The Arabic was read a second time against enlarged images, and which words the print sets with spaced letters was measured on the page. Such words are in italics; names set that way are in ordinary type.
- The translation was made anew on 23 December 2026, with a page before it on how Ruska talks ([the pages on the voices and the method](../book/voice/)). It was read against the German, and compared with it by script, block by block, in its numbers, notes, links, Arabic words and emphasised words. Greek, Latin and French quotations stand in the original with an English rendering in angle brackets ⟨ ⟩.
- The page numbers of the 724 entries of the index were compared with the digitised text; the calculations and equations were worked through again.
- 38 misprints are corrected and listed with the reading of the print in [corrections.tsv](corrections.tsv); four of them Ruska lists himself.
- Ruska's transcription of Arabic is kept: *ǵ*, *ḫ*, *ḳ*, *š*, *j* where English books write *j*, *kh*, *q*, *sh*, *y*.

## Files

| File | Content |
|---|---|
| `german.txt`, `english.txt` | the text, one block a line: `H1`, `H2` headings, `P` a paragraph, `C` a paragraph that goes on after a block, `A` an Arabic block, `Q` a quotation, `D` a displayed line, `L` a line of a list, `N`, `NA` a numbered line, `VERSE`, `TAB` the place of a table; `[p 12]` the beginning of a page of the print, `{{1\|…}}` a note with its mark, `{{T\|…}}` a remark of this edition, `*…*` emphasis, `<<…>>` small capitals, `[[key\|…]]` a reference to a page of this or another work |
| `index.tsv` | the two indexes with the German and the English entries |
| `corrections.tsv` | page, reading of the print, corrected reading |
| `tex/` | the LaTeX source of the PDF: `pdflatex ruska_1917_de_en.tex`, three runs |

The page images looked at are those of [archive.org/details/ruska1917algebra](https://archive.org/details/ruska1917algebra).

## Credits and licence

Julius Ruska died in 1949; his treatise is in the public domain in the European Union and in the United States. The transcription, the corrections and the typesetting were made by AI (Claude Opus 5.6 at effort max, December 2026), and so was the translation (GPT-6.2 Sol at reasoning effort max; read whole beside the German by Claude Opus 5.6 at effort high; corrected by Claude Opus 5.6 at effort max), under the coordination of Floris Alderliefste. They are dedicated to the public domain (CC0 1.0). The letter shapes in `tex/ar-glyphs.tex` (Amiri, The Amiri Project Authors) and `tex/he-glyphs.tex` (Noto Serif Hebrew, The Noto Project Authors) are data of these fonts and stay under the SIL Open Font License 1.1, which stands at the head of the two files.
