# Algoritmi de numero Indorum — Boncompagni's edition (Rome, 1857), line by line

The Latin arithmetic that begins «Dixit algorizmi», a twelfth-century Latin text connected with the lost arithmetic of Muḥammad ibn Mūsā al-Khwārizmī, transcribed from the edition of Baldassarre Boncompagni, *Trattati d'aritmetica* I (Rome: Tipografia delle scienze fisiche e matematiche, 1857), printed from the manuscript Cambridge, University Library, Ii.6.5, ff. 102r–109v as the edition numbers them. The copy is that of the Bayerische Staatsbibliothek, Munich (4 Math.u. 9 u-1/2), the editor's presentation copy to the Royal Library in Munich, digitized by the Munich Digitization Center (bsb10525392, 30 frames). Every printed line is one line here, with its anchor `AK02-F###-L##` (frame, line); the lines of the editor's footnotes have the anchors `AK02-F###-N##`.

**Status (2026-10-21): all 30 frames transcribed.** The library's cover, the printed wrapper with the title, the leaves before the text, the whole text of printed pp. 1–23 with the editor's footnotes, and the blank back of the last leaf. The text covers the invocation, the purpose of the book, the nine letters, one as the root of number, the differences, the places of the units, tens, hundreds and thousands with their figures, the example 325, the carrying of ten units to the next place, the names of the places up to the thirteenth, the reading of a number of sixteen places, addition and subtraction with the examples 6422 less 3211 and 1144 less 144, halving and doubling, multiplication with the example 2326 by 214, the proof by casting out nines, division with the examples 46468 by 324 and 1800 by 9, with a shortening for the circles left in the number divided, the sexagesimal fractions and their places, the multiplication of fractions with the examples six minutes by seven minutes, seven seconds by nine minutes, one and a half by one and a half, and two degrees 45 minutes by three degrees 10 minutes 30 seconds, the division of fractions with the examples fifteen thirds by six thirds, ten seconds by five minutes and ten minutes by five thirds, the proof of division, the setting out of a number with its fractions, the addition, subtraction, doubling and halving of fractions, and other fractions, with the example three sevenths by four ninths; it breaks off in the example three and a half by eight and three elevenths, at the foot of fol. 109 verso of the manuscript, as the editor's last footnote reports. No person has proofread the transcription.

## What this text is

The Arabic arithmetic of al-Khwārizmī is lost. This Latin text is a witness of it, not the work itself: it was long taken for a translation of the lost treatise; the Bibliothèque nationale de France, in its authority record «Dixit Algorizmi», which cites R. Rashed's *Histoire des sciences arabes* (1997) and A. Allard's edition (1990), describes it as a composite text of the middle of the twelfth century, some of whose elements go back to authors such as Boethius and Nicomachus of Gerasa. The Cambridge manuscript is incomplete.

## Read

- [algoritmi_1857.pdf](algoritmi_1857.pdf): the transcription, frame by frame.
- [reader/algoritmi_la_en.pdf](reader/algoritmi_la_en.pdf): the Latin text and an English translation, each page linked to the other language, with notes, a Latin–English glossary with references, and a table of the numerals and signs (32 pages). The translation is AI-translated from the Latin by GPT-6.2 Sol at reasoning effort max (23 December 2026) and corrected by Claude Opus 5.6 at effort max. It lets al-Khwārizmī talk as he does where his Arabic survives, and not in the manner of the medieval Latin; it follows the manuscript where the print misreads it.
- [EN/italian_en.pdf](EN/italian_en.pdf): Boncompagni's Italian (the title page, the heading, the folio marks in the margin and the six footnotes) in English, AI-translated (Claude Opus 5.5 at effort max).

J. N. Crossley and A. S. Henry translated the text of the Cambridge manuscript into English in 1990 («Thus Spake al-Khwārizmī», *Historia Mathematica* 17, pp. 103–131). M. Folkerts edited the complete text from the manuscript in New York, with a German translation (Munich 1997). Neither was used for the translation here.

## What is reproduced

- **The Latin text** letter for letter as the edition prints it: the spelling of the manuscript that the edition keeps (u for v, e for ae and oe), the numerals in small capitals between points (`.ix.`, `.x̄.` with a bar over the x), its punctuation and its words divided at the ends of the lines. Spaces at punctuation follow the print, measured on the scan (`tools/punct.py`, which finds the points, commas, colons and semicolons by their form and measures the gaps beside them): after a mark, a space where the gap is at least 12 px or two thirds of the median word space of the line; before a mark, where it is at least 10 px. The gaps after marks fall into a group of 3–8 px and a group from about 15 px up, with a thin plateau between: gaps of 9–11 px, a hair space or none, are decided by the rule and are the least certain. Specks and pencil strokes beside a mark shorten the measured gap; such places are read on the scan. Colons and semicolons are told apart by the darkness of the tail (`tools/colons.py`), because a reader of this copy has added pencil tails to some colons.
- **The editor's apparatus**: his heading, the leaves of the manuscript printed in the margin and the vertical bar with which he marks the beginning of a leaf in the text, his «(sic)», and his footnotes, which are in Italian. Baldassarre Boncompagni died in 1894; his writing is in the public domain and is transcribed.
- **The title** on the printed wrapper.
- **Errors of the print** are kept in the line; a critical note (`critical_findings.tsv` and the last pages of the PDF) proposes the correction. There are fifty-three. Twenty-six are places where the edition misreads the manuscript: «algoritmi» for «algorizmi» at the beginning, and with it the title «Algoritmi de numero Indorum» (p. 1); «sic», thus, for «significat», signifies (pp. 4–5); .300. for 200 and .335. for 325 (pp. 4–5); «debebimus» for «delebimus», we will erase (p. 12); «proinde» for «proice», throw out (p. 13); sixteen minutes for fifteen (p. 18); forty-six seconds for forty-five (p. 21); «et» for «ex» and «idest» for «in» (p. 23); «dicque» for «Sicque» in the last footnote (p. 23); and others. Twenty-six are errors of the manuscript itself: a «mille» missing in the reading of the large number (p. 7); «cxxviii.» for «cxlviii.» (p. 16); two and a half for one and a half (p. 18); the thirty seconds left out of 11430 (p. 19); seconds for minutes in the division of ten seconds by five minutes (pp. 20–21); and others. One is in the editor's Italian.
- **The manuscript.** Claude Opus 5.6 at effort max compared the whole print, word by word, with the pictures of the manuscript Ii.6.5 that [Cambridge University Library](https://cudl.lib.cam.ac.uk/view/MS-II-00006-00005/215) has put online (22 December 2026; one reading, the doubtful places enlarged). Every difference has a line `@ms` in its page file and a row in `witness_variants.tsv`. The library counts the leaves of the text as 104 to 111; the edition as 102 to 109. The pictures are not reproduced here.

## What is not reproduced

- **Copy matter** of the Munich copy: the editor's presentation inscription, the shelfmark, the stamps and labels, and the notes and marks that a reader wrote in pencil and ink in the margins and in the text. They are recorded on each page (`copy_provenance.tsv`).

## The frames

The 30 frames are the BSB/MDZ images of bsb10525392 (IIIF manifest and inventory with SHA-256 in [../controls/arithmetic_1857/](../controls/arithmetic_1857/)); each is checked against the inventory at every build. The rights statement of the images is NoC-NC 1.0 (no copyright, non-commercial use only); the transcription reproduces the text, not the images.

## Files

| File | Content |
|---|---|
| `pages/AK02-F###.txt` | the page files: the lines, the footnotes, the observations and the records of each frame |
| `build_algoritmi.py`, `make_pdf.py` | build the TeX, the records and the ledgers, and the PDF (deterministic: two builds give the same bytes) |
| `EN/` | the English: the translation of the Latin (`algoritmi_en.txt`, one line for each paragraph) with its notes (`notes.tsv`, `small_differences.tsv`) and glossary (`glossary.tsv`), and Boncompagni's Italian |
| `reader/` | the bilingual reader with its pdfLaTeX source; `build.py` makes it from `anchors.tsv` and `EN/` |
| `records/`, `*.tsv`, `checkpoint.json` | the records of each frame and the ledgers, written by the build |
| `tools/` | the reading kit: line bands, crops, gaps between words |

## Licence

The Latin text and Boncompagni's edition are in the public domain. The transcription, records and scripts were made by AI (Claude Opus 5.5 at effort max), and so were the comparison with the manuscript, the notes and the glossary, and the reader (Claude Opus 5.6 at effort max) and the English translation of the Latin (GPT-6.2 Sol at reasoning effort max, corrected by Claude Opus 5.6 at effort max). All of this is dedicated to the public domain (CC0 1.0); no person has proofread it.
