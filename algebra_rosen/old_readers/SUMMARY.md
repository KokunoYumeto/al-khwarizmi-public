# Arabic-to-Arabic Primary-Source Glossary (`old_readers_ar.tsv`) for al-Khwārizmī's *Algebra*

Compiled on 25 December 2026 by **Google Gemini 4 Neon at extra high effort** (`gemini-4-neon-xhigh`, verified in `transcript.jsonl` for coordinator `4d70d5ee` and all research subagents `8c922c28`, `15c7106a`, `cb071e5d`, `e049a7d5`, and `2a95fbe9`), following the methodology of `Documents/rules/EDITIONS.md` ("Words that no English word covers: a glossary in the language of the original"), `classics/voice24/oldwords.py`, and `brahmagupta_20261224/tr/oldwords_bg.py`.

> **Revision note:** This comprehensive 126-term, 816-row edition supersedes the initial 45-term, 195-row first pass (earlier `old_readers_ar.tsv`, SHA-256 `3ed86e30a7dfd7de44744f7bf69a6adee5fc7364a2a11ba68a1cbac9bdf00ef7`).

## Deliverables

All files reside strictly inside `old_readers\`:

| File | Size | SHA-256 | Role |
|---|---:|---|---|
| `old_readers_ar.tsv` | 292,896 bytes | `86df1dfb6bee82f88c857c203e18d8d11aa7b969720218eb21843dadfe05ad18` | Pure Arabic-to-Arabic TSV (`word\tplace\tquotation\tsource\tpage`), 0 English glosses or Latin letters in `word` or `quotation` |
| `build_old_readers_ar.py` | 355,954 bytes | `a96e2ac94c5644a755f0974bfd4fc48de1eb3e4eb27c0a012c9c512c9b09130f` | Standalone deterministic generator for `old_readers_ar.tsv` |
| `verify_old_readers_ar.py` | 19,568 bytes | `fd990ff449abdc75571a234d6dae14cf2de7c98dbd8abff9cde14a13a4bc0c5c` | Strict word-for-word, locus-level, hygiene, and editor-intro verifier |
| `TRANSLATION_AUDIT.md` | 42,680 bytes | `8a51c41feffcab4d9691dbb08049bfce33cf21e2097428a1b96d4cd8cab143c0` | Full audit of `ro-ne.tex` (pp. 1–122) and `alkhwarizmi/book/glossary.tsv` against `old_readers_ar.tsv` and `our_readings.tsv` |
| `sources/` (37 files) | 179,393,291 bytes | — | Saved clean premodern public-domain Arabic primary texts from OpenITI GitHub |

## Summary Counts & Deterministic Verification

- **Primary Arabic sources verified and cited:** **38** (`ro-ar.tex` at `E_PD_ALKHWARIZMI_WORKS_V4_20261225/upload/ro-ar.tex` + **37/37** premodern OpenITI texts in `sources/`, `0` unreferenced files).
- **Total target terms covered:** **126 / 126** (`0` missing, `0` extra; every term begins with `ro-ar.tex` and has **4–8** verified Arabic quotations).
- **Total verified verbatim Arabic quotations:** **816**
  - **Group 1 — Preface, Colophon & 9th-c. Abbasid prose (`ro-ar.tex` pp. 1–2, 122+):** 35 terms, 214 quotations (4–7 per term)
  - **Group 2 — Number, Arithmetic, Algebra & Proofs (`ro-ar.tex` pp. 3–47+):** 33 terms, 226 quotations (6–8 per term)
  - **Groups 3 & 4 — Commercial Dealings, Iraqi Metrology & Geometry (`ro-ar.tex` pp. 48–64+):** 28 terms, 192 quotations (6–8 per term)
  - **Group 5 — Book of Bequests & Ḥanafī *Fiqh* (`ro-ar.tex` pp. 65–122):** 30 terms, 184 quotations (5–7 per term)
- **Verification result (`verify_old_readers_ar.py`):** **PASS** (exit code `0`)
  - Schema errors: `0`
  - Latin/English characters in `word` or `quotation`: `0`
  - Residual OpenITI markup / digit / punctuation errors: `0`
  - `PageV00` or modern editor-introduction citations (`MIN_CLASSICAL_PAGE`): `0`
  - Duplicate `(word, quotation)` rows: `0`
  - Missing source files: `0`
  - Full-text word-for-word mismatches: `0`
  - Page/verse/line locus mismatches: `0`
  - Missing or unexpected terms: `0` / `0`
  - Thin terms (`<3` rows) or non-`ro-ar.tex` opening rows: `0` / `0`
  - Unreferenced files in `sources/`: `0`
- **Rosen 1831 print misprint cross-check (`alkhwarizmi/rosen/our_readings.tsv`, 45 entries):** All **32** occurrences of confirmed Rosen 1831 print misprints inside quoted `ro-ar.tex` rows preserve the verbatim `ro-ar.tex` text in `quotation` and flag the Cairo 1939 / reckoning reading in `source` (`0` unflagged).

## Primary Arabic Sources Saved & Cited (38 Texts)

| Rows | Primary Source | Saved Path / Reference | Size (bytes) |
|---:|---|---|---:|
| 226 | Muḥammad ibn Mūsā al-Khwārizmī (~825 CE), *al-Kitāb al-Mukhtaṣar fī Ḥisāb al-Jabr wa-l-Muqābala* (Rosen 1831 print) | `ro-ar.tex` (`E_PD_ALKHWARIZMI_WORKS_V4_20261225/upload/`) | 201,831 |
| 60 | Muḥammad ʿAlī al-Tahānawī (d. 1158 AH / 1745 CE), *Kashshāf iṣṭilāḥāt al-funūn* | `sources/1158IbnCaliFaruqiTahanawi.KashshafIstalahat.Shamela0002573-ara1` | 7,347,459 |
| 56 | al-Khalīl ibn Aḥmad al-Farāhīdī (d. 170 AH / ~786 CE), *Kitāb al-ʿAyn* | `sources/0170KhalilFarahidi.Cayn.Shamela0001682-ara1` | 3,734,794 |
| 50 | Ismāʿīl ibn Ḥammād al-Jawharī (d. 393 AH / 1003 CE), *al-Ṣiḥāḥ* | `sources/0393IbnHammadJawhari.SihahTajLugha.Shamela0023235-ara1` | 5,501,164 |
| 43 | Aḥmad ibn Fāris al-Qazwīnī (d. 395 AH / 1004 CE), *Muʿjam Maqāyīs al-lugha* | `sources/0395IbnFarisQazwini.MucjamMaqayis.Shamela0021710-ara1` | 3,768,378 |
| 36 | Abū ʿAbd Allāh al-Kātib al-Khwārizmī (d. 387 AH / 997 CE), *Mafātīḥ al-ʿulūm* | `sources/0387KatibKhwarizmi.MafatihCulum.Shamela0012077-ara1` | 295,306 |
| 35 | Shams al-Aʾimma al-Sarakhsī (d. 483 AH / 1090 CE), *al-Mabsūṭ* | `sources/0483IbnAhmadSarakhsi.Mabsut.Shamela0005423-ara1` | 23,965,999 |
| 27 | The Qurʾān (Tanzil Simple Clean v1.1 via OpenITI `0025AH`) | `sources/0001Quran.Mushaf.Tanzil001-ara1.mARkdown` | 810,476 |
| 25 | Ikhwān al-Ṣafāʾ (4th c. AH / 10th c. CE), *Rasāʾil* | `sources/0375IkhwanSafa.Rasail.Hindawi095926405Vols-ara1.mARkdown` | 4,487,223 |
| 24 | al-Rāghib al-Iṣfahānī (d. 502 AH / 1108 CE), *al-Mufradāt fī gharīb al-Qurʾān* | `sources/0502RaghibIsbahani.Mufradat.Shamela0023636-ara1` | 2,232,195 |
| 22 | Muḥammad ibn al-Ḥasan al-Shaybānī (d. 189 AH / 805 CE), *Kitāb al-Aṣl* | `sources/0189MuhammadShaybani.Asl.Sham19Y0014285-ara1.mARkdown` | 13,241,456 |
| 22 | al-Ḥajjāj ibn Yūsuf (~825 CE) / Abū al-ʿAbbās al-Nayrīzī (d. 310 AH / 922 CE), *Sharḥ Uṣūl Ūqlīdis* | `sources/0310AbuCabbasNayrizi.SharhUsulLiUqlidis.GRAR000056-ara1` | 193,091 |
| 19 | Ibn Khaldūn (d. 808 AH / 1406 CE), *al-Muqaddima* (in *Kitāb al-ʿIbar / Tārīkh*) | `sources/0808IbnKhaldun.Tarikh.Shamela0012320-ara1.mARkdown` | 14,129,313 |
| 19 | al-Sharīf al-Jurjānī (d. 816 AH / 1413 CE), *al-Taʿrīfāt* | `sources/0816IbnMuhammadSharifJurjani.Tacrifat.Shamela0007312-ara1` | 516,207 |
| 18 | Abū Hilāl al-ʿAskarī (d. 395 AH / 1005 CE), *al-Furūq al-lughawiyya* | `sources/0395AbuHilalCaskari.FuruqLughawiyya.Shamela0010414-ara1` | 712,577 |
| 18 | Ibn Manẓūr (d. 711 AH / 1311 CE), *Lisān al-ʿArab* | `sources/0711IbnManzurIfriqi.LisanCarab.Shamela0001687-ara1.mARkdown` | 30,670,791 |
| 16 | Thābit ibn Qurra (d. 288 AH / 901 CE), *al-Madkhal ilā ʿilm al-ʿadad* (Nicomachus) | `sources/0288ThabitIbnQurra.MadkhalLiNiqumakhus.GRAR000060-ara1` | 288,882 |
| 16 | al-Zamakhsharī (d. 538 AH / 1144 CE), *Asās al-balāgha* | `sources/0538JarAllahZamakhshari.AsasBalagha.Shamela0021568-ara1` | 3,017,493 |
| 13 | Abū al-Ḥusayn Aḥmad al-Qudūrī (d. 428 AH / 1037 CE), *Mukhtaṣar al-Qudūrī* | `sources/0428AbuHusaynQuduri.Mukhtasar.Sham19Y0124336-ara1` | 408,768 |
| 8 | Ibn Qutayba al-Dīnawarī (d. 276 AH / 889 CE), *Adab al-kātib* | `sources/0276IbnQutaybaDinawari.AdabKatib.JK000973-ara1` | 685,042 |
| 7 | Abū Yūsuf Yaʿqūb ibn Ibrāhīm (d. 182 AH / 798 CE), *Kitāb al-Kharāj* | `sources/0182AbuYusufYacqub.Kharaj.ShamAY0034334-ara1` | 625,528 |
| 7 | Muḥammad ibn Jarīr al-Ṭabarī (d. 310 AH / 923 CE), *Jāmiʿ al-bayān* | `sources/0310Tabari.JamicBayan.Shamela0007798-ara1.inProgress` | 28,941,935 |
| 6 | Abū Zakariyyā al-Farrāʾ (d. 207 AH / 822 CE), *Maʿānī al-Qurʾān* | `sources/0207IbnZiyadFarra.MacaniQuran.Shamela0023634-ara1` | 2,198,838 |
| 6 | Abū ʿUbayda Maʿmar ibn al-Muthannā (d. 209 AH / 824 CE), *Majāz al-Qurʾān* | `sources/0209AbuCubayda.MajazQuran.Shamela0023630-ara1` | 930,322 |
| 5 | Thābit ibn Qurra (d. 288 AH / 901 CE), *Kitāb Ablūniyūs fī l-makhrūṭāt* (Apollonius *Conics*) | `sources/0288ThabitIbnQurra.AbluniyusFiMakhrutat.GRAR000011-ara1` | 24,555 |
| 5 | Sibṭ al-Māridīnī (d. 895 AH / 1490–1506 CE), *Sharḥ al-Fuṣūl fī mawārīth al-umma* | `sources/0895SibtMaridini.SharhFusul.Shamela0012018-ara1` | 642,177 |
| 4 | al-Jāḥiẓ (d. 255 AH / 868 CE), *al-Bayān wa-l-tabyīn* | `sources/0255Jahiz.BayanWaTabyin.Shamela0010614-ara1.completed` | 1,620,199 |
| 3 | Abū Bakr al-Jaṣṣāṣ (d. 370 AH / 981 CE), *Sharḥ Mukhtaṣar al-Ṭaḥāwī* | `sources/0370IbnCaliJassas.SharhMukhtasarTahawi.Sham19Y0016546-ara1` | 5,582,201 |
| 3 | Abū al-Ḥasan al-Māwardī (d. 450 AH / 1058 CE), *al-Aḥkām al-sulṭāniyya* | `sources/0450AbuHasanMawardi.AhkamSultaniyya.Shamela0022881-ara1.mARkdown` | 850,606 |
| 3 | ʿAlāʾ al-Dīn al-Kāsānī (d. 587 AH / 1191 CE), *Badāʾiʿ al-ṣanāʾiʿ* | `sources/0587IbnMascudCalaDinKasani.BadaicSanaic.JK000150-ara1` | 13,867,048 |
| 3 | Burhān al-Dīn al-Marghīnānī (d. 593 AH / 1197 CE), *al-Hidāya fī sharḥ Bidāyat al-mubtadī* | `sources/0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.JK000242-ara1` | 3,326,541 |
| 2 | Sufyān al-Thawrī (d. 161 AH / 778 CE), *Kitāb al-Farāʾiḍ* | `sources/0161SufyanThawri.Faraid.Shamela0026488-ara1` | 27,567 |
| 2 | Abū Naṣr al-Fārābī (d. 339 AH / 950 CE), *al-Alfāẓ al-mustaʿmala fī l-manṭiq* | `sources/0339AbuNasrFarabi.AlfazMustacmalaFiMantiq.JK010713-ara1.completed` | 147,221 |
| 2 | Ibn al-Nadīm (d. 385 AH / 995 CE), *al-Fihrist* | `sources/0385IbnNadim.Fihrist.Shia003355-ara1.mARkdown` | 1,421,690 |
| 2 | Ibn Sīda al-Mursī (d. 458 AH / 1066 CE), *Kitāb al-ʿAdad fī l-lugha* | `sources/0458IbnSidaMursi.CadadFiLugha.JK000909-ara1` | 119,296 |
| 1 | Ibn al-Sikkīt (d. 244 AH / 858 CE), *Iṣlāḥ al-manṭiq* | `sources/0244IbnSikkit.IslahMantiq.Shamela0007508-ara1.completed` | 802,164 |
| 1 | Qudāma ibn Jaʿfar (d. 337 AH / 948 CE), *Kitāb al-Kharāj* | `sources/0337QudamaIbnJacfar.Kharaj.Shamela0011767-ara1.mARkdown` | 876,340 |
| 1 | Ibn al-Haytham (d. 430 AH / 1040 CE), *Kitāb al-Manāẓir* | `sources/0430IbnHaytham.Manazir.ALCorpus00006-ara2` | 1,382,449 |

## Source Quality Control, Exclusions & Scope Boundaries

1. **Rejected / replaced OpenITI candidates (never cited):**
   - `0189MuhammadShaybani.JamicSaghir.JK000433-ara1`: interleaves a 19th-century commentary (*al-Siʿāya* by al-Laknawī, d. 1886) with al-Shaybānī's text; removed in favor of al-Shaybānī's unannotated *Kitāb al-Aṣl*.
   - Two al-Bīrūnī Kraken OCR files (`IstikhrajAwtar`, `RashikatHind`): corrupted OCR garbage; deleted immediately upon inspection.
   - `0395AbuHilalCaskari.FuruqLughawiyya.Shamela0001736-ara1`: mixes al-ʿAskarī with a 17th-century work (al-Jazāʾirī); replaced with the pure unmixed edition `Shamela0010414-ara1`.
   - `0224QasimIbnSallam.GharibMusannaf.Shamela0001536-ara1`: OpenITI carries only the *Kitāb khalq al-insān* (human anatomy) fragment; removed so `sources/` contains zero unused files.
   - Five `JK` lexical files were swapped for cleaner `Shamela` editions (`Ibn Fāris`, `al-Rāghib`, `al-Zamakhsharī`, `al-Jurjānī`, `al-ʿAskarī`), and `MIN_CLASSICAL_PAGE` in `verify_old_readers_ar.py` enforces zero citations from modern editors' introductions.
2. **Honest corpus boundaries:**
   - Dedicated early Arabic algebra treatises after al-Khwārizmī (such as Abū Kāmil's *Kitāb fī l-jabr wa-l-muqābala*, Ibn Turk, or al-Karajī's *al-Fakhrī*) are not in OpenITI; mathematical cross-witnesses therefore rely on al-Khalīl (d. 786), al-Ḥajjāj (~825) / al-Nayrīzī (d. 922), Ibn Qutayba (d. 889), Thābit ibn Qurra (d. 901), al-Fārābī (d. 950), Ikhwān al-Ṣafāʾ (10th c.), Abū ʿAbd Allāh al-Khwārizmī (*Mafātīḥ*, d. 997), Ibn al-Haytham (d. 1040), Ibn Sīda (d. 1066), al-Sarakhsī's algebraic *dawr* solutions (d. 1090), Ibn Khaldūn (d. 1406), Sibṭ al-Māridīnī (d. 1506), and al-Tahānawī (d. 1745).
   - The exact donor-intercourse *dawr* case of `ro-ar.tex` pp. 116–120 (`وطئها الواهب`) does not occur verbatim in our saved Ḥanafī works (detailed honestly in `TRANSLATION_AUDIT.md` §2.5).
   - No files inside `E_PD_ALKHWARIZMI_WORKS_V4_20261225/`, `alkhwarizmi/book/glossary.tsv`, or any git repository were modified in this collection and audit pass. For concrete, prioritized translation and glossary improvements ready for the next revision of `al-khwarizmi-public`, see [`TRANSLATION_AUDIT.md`](TRANSLATION_AUDIT.md).
