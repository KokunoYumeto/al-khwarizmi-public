# English translation of Suter's edition of al-Khwārizmī's astronomical tables: the Latin canons and the German matter

Heinrich Suter's *Die astronomischen Tafeln des Muḥammed ibn Mūsā al-Khwārizmī in der Bearbeitung des Maslama ibn Aḥmed al-Madjrīṭī und der latein. Uebersetzung des Athelhard von Bath* (Copenhagen, 1914), on the preliminary work of A. Bjørnbo and R. Besthorn, gives the Latin text and tables of the recension with Suter's foreword, introduction, commentary, additions, glossary and index in German. This folder translates the canons, the 37 chapters of rules for the use of the tables, from the Latin, and all of Suter's German. The canons and the tables were first translated into English by O. Neugebauer (*The Astronomical Tables of al-Khwārizmī*, Copenhagen, 1962), with his own commentary; the translation here was made from the Latin, without use of his. Suter's German has not been translated before. Read [suter_en.pdf](suter_en.pdf).

**Complete:** the title page, the contents, the foreword and the introduction (pp. I–XXV), the Latin canons (pp. 1–31), the commentary (pp. 32–106), the additions and corrections with the slip of further corrections and the list of misprints (pp. 233–237), the glossary (pp. 239–248) and the index of names and subjects (pp. 249–255). Suter's corrections to his commentary are made in the translation of the commentary, each with a translator's note giving the reading of the print. The tables themselves (pp. 109–231, figures under Latin headings) and the apparatus of variant readings stand in [../tafeln_1914_latin.pdf](../tafeln_1914_latin.pdf).

## How it is made

- The source is the line-by-line transcription of the edition in [../anchors.tsv](../anchors.tsv) and [../pages/](../pages/). Every printed line of the canons and of Suter's German is translated, in the order of the book; nothing is summarized or left out. Each block of the English names the lines it translates; `build_suter_en.py` checks that every line of a unit belongs to a block and that every one of Suter's footnotes is called once.
- The canons were translated on 24 December 2026 ([how, and with which instruction](../../book/voice/)). Adelard keeps close to the words of the Arabic; the English follows the sense and not his word order. Suter's German is in modern English. Arabic names and words in the running text are given in a modern transliteration (al-Majrīṭī, Yazdegerd, Ibn al-Qifṭī, *zīj*); the forms of the Latin text and of the manuscripts are kept as printed. Bibliographical references keep their titles in the original languages.
- The glossary and the index keep Suter's transcription of Arabic (his *dj* is *j*, his *ḳ* is *q*) and the order of the German. In the index the German headwords are translated, with the German in square brackets.
- The words of the Latin text and of the manuscripts that Suter quotes, and the other Latin, French and Italian that he quotes, keep the original words, followed by an English translation in parentheses. Greek stands as printed.
- In the canons the Arabic words that the Latin keeps stand in italics as Suter prints them, and his square brackets, which enclose what only some of the manuscripts have, are kept; where the manuscripts give two versions of a passage (chapters 7 and 15), both are translated. The notes to the canons explain a word, or give a correction from Suter's commentary with its page.
- Suter's footnotes are numbered as footnotes. The translator's notes are lettered; they record a misprint set right, with the reading of the print, and a slip in Suter's reckoning, checked against his numbers.
- The sixteen drawings of the commentary, with its eighteen figures, are drawn again after the print.
- The pages of Suter's book stand in the margin.

## Files

| File | Content |
|---|---|
| `figures.py`, `figures.tex` | the figures of the commentary in TikZ, drawn after the print; the script computes the circles, the chords and the feet of the perpendiculars |
| `units.tsv` | the units of the translation, in the order of the book, with the lines of the German that each covers |
| `text/*.txt` | one file per unit: each block of English with the lines it translates, Suter's footnotes and the translator's notes; the format is described at the head of `build_suter_en.py` |
| `build_suter_en.py`, `make_pdf.py` | check the coverage of the lines and the footnotes and build the PDF deterministically |
| `alignment.tsv` | every block of the English with its lines and pages |
| `checkpoint.json` | the units done and a checksum over their files |

## Comparison with the original

The canons were read whole beside the Latin after they were translated (Claude Opus 5.6 at effort high), and their numbers compared with it by script (24 December 2026); the findings were decided by Claude Opus 5.6 at effort max. The foreword, the introduction, the commentary, the additions, the glossary and the words of the index were read whole against the German (22 December 2026); the numbers, the tables and the formulas were compared by script, and the differences looked at. This reading was made by Claude Opus 5.6 at effort max.

## Licence

The Latin text is in the public domain, and so is Suter's work (Suter died in 1922, Bjørnbo in 1911). The translation is AI-translated, 2026: the canons by GPT-6.2 Sol at reasoning effort max, corrected by Claude Opus 5.6 at effort max, Suter's German by Claude Opus 5.5 at effort max; no person has proofread it. It is dedicated to the public domain (CC0 1.0).
