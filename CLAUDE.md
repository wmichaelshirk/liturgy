# Liturgy: a shelf of books in one style

Goal: typeset liturgical books as OUP volumes of about 1920, modelled on
G. H. Palmer's *Diurnal* (OUP, 1930): pocket books (Prayer Book, Primer) and
6x9" chant books (Hymnal, Missal, Processional, Pontifical, Manual).

## Layout
- `texts/kalendars/`: our two kalendars, the ones the books use.
  - `english-use.txt` (formerly q5): Palmer's Sarum kalendar revised, for the
    breviary and missal books.
  - `prayer-book.txt` (formerly q4): 1662 enlarged, the Prayer Book's kalendar.
    Ranks in 1928's terms (Greater Feast, Lesser Feast, Commemoration, Fast).
- `research/kalendars/sources/*.txt`: transcriptions of printed books, for
  comparison only. Keep them as printed, even where the book is wrong. `*.pdf`
  beside them: the scans, kept out of git (`.gitignore`): the repository is
  public and they are not ours to publish. `sarum-palmer.txt` is still an
  input of english-use.
- `research/lessons/sources/`: the scan of the 1928 Table of Lessons (local only,
  like the kalendar scans).
  Proofread 2026-12-18; three misprints corrected (CORRECTIONS in the text
  file's header).
- `research/kalendars/comparison/`, `research/kalendars/concordance/`: research.
  Read `concordance/README.md` before changing anything there.
- `tools/english-use-kalendar.py`: generates english-use.txt's entries from
  Palmer and the concordance (not its header or Notes).
- `tools/kal2tex.py`: kalendar text -> LaTeX. Emits meaning only
  (`\Feast{rank}{name}{rest}{printed rank}`), never fonts or spacing.
- `texts/lessons/alternative-1928.txt`: the 1928 Alternative Table of Lessons,
  transcribed from `research/lessons/sources/alternative-1928.pdf` (printed pp. 30-46);
  its format is described at its top. `tools/lessons2tex.py` turns it into
  markup (`\LessonDay`, `\Lesson`, `\Ch`, `\To`, `\ToCh`); it finds the
  chapter numbers (set bold) itself.
- `texts/kalendars/day-notes.tsv`: notes Palmer prints by date (limits of
  Easter etc.), shared by every kalendar.
- `common/tex/`: style shared by the books. Found by LaTeX after the book's own
  folder, so a book can override a file by putting its own copy there.
  - `house.sty`: every book: EB Garamond, the KJV1611 blackletter
    (`\Blackletter`), the Rubric red, small caps, folios.
  - `ranks.sty`: the only place a rank gets its appearance.
  - `pocket.cls`: the pocket page (foolscap octavo); loads house.
  - `kalendar.sty`: a component: Palmer's kalendar columns, `\Feast`.
  - `lessons.sty`: a component: the table of lessons. Each day is one box on
    the main vertical list (not a longtable), so a day's footnote is an
    ordinary insert after its box and falls on that day's page. Notes are
    marked * † ‡ § ‖ ¶, starting again on each page (perpage; the Makefile
    reruns LaTeX while the log asks).
  - `titlepage.sty`: a component: the title page (red and black; Gregorio's
    ornaments via `gregoriosyms`). The words are the book's
    (`books/<name>/titlepage.tex`).
- `local/`: what belongs to one church: `church.tex` (`\Church`, `\Arms`,
  `\Press`) and its arms as SVG (made PDF in `build/local/` by Inkscape).
  Kept out of git (only its README is committed): the repository is public.
  Every book must build without it; the title page then omits those lines.
- `books/<name>/<name>.tex`: one book; `book.mk` beside it gives its generated
  inputs (`<name>_DEPS`) and expected page count (`<name>_PAGES`).
  Now only `books/prayer-book/` (title page, its kalendar, from prayer-book.txt, and the
  Table of Lessons).
- `build/`: generated. Never edit; fix the source and rebuild.

## Commands
- `make check`: build every book, then fail unless each has its page count
  (prayer-book: 37), no overfull lines, no missing glyphs. `make check-prayer-book`
  for one.
- `make proof`: PNG of each page in `build/<name>/`. Look at the pages after any
  visual change; a clean log does not mean a good page.
- `make -B KALENDAR=research/kalendars/sources/sarum-palmer.txt check`: typeset Palmer's own
  kalendar, to compare with `research/kalendars/sources/diurnalkalendar.pdf`. It overwrites
  `build/prayer-book/`; run `make -B check` afterwards. (Known difference:
  5 Jan, where Palmer joins two memories as "*Mems.* ... and ...".)

## House style (from the Palmer scan)
- One month to a page; KL; day, dominical letter, Roman date, feast; hanging
  turnovers; folio in parentheses. The first n', id', kl' of each series is
  written out (*Nones*, *Ides*, *Kalends of March.*).
- Only the name proper takes the rank's face, up to the first comma or year.
- The rank is printed in red italic after the entry. Vigils and Memories have none.
  The Prayer Book prints no rank at all (`\usepackage[noranks]{kalendar}`):
  the four faces show it.
- Every dominical letter A is red; the KL is blackletter.
- Type: EB Garamond (TeX Live's .otf), with its own small capitals.
  Blackletter (decided 2026-12-18): KJV1611 with its `hist` feature as it is:
  long s, round r, and 1611's spellings (U for V, J for I, medial v as u).
  It replaced Haralambous's Gothic.
- A Memory or Vigil runs on in the line; a Supplement Memory (`*`) or a second
  feast has its own indented line.
- Old-style figures; spelling, abbreviations and "S." as Palmer. Period look,
  current facts: years of death follow modern scholarship (see YEARS OF DEATH
  in english-use.txt's Notes), not Palmer.
- Our departure from Palmer (he uses small caps for every Double, roman below):
  - Principal Double, *Totum duplex*, the Principal Feasts of 1928
    (Christmas, Epiphany), and the same two days in 1570: blackletter, red
  - every other Double, and the other Greater Feasts of 1928: blackletter, black
  - Nine Lessons, Three Lessons with Rulers, *Semiduplex*, and Humbert's
    *Simplex* (nine lessons, no responsory; provisional): caps and small caps
  - Three Lessons, the Roman *Simplex* (1570), Lesser Feasts, Vigils: ordinary roman
  - Memories and commemorations: the whole entry in italic (Palmer's Memories
    with "Mem.", the Prayer Book's Commemorations without)
- The Prayer Book (decided 2026-12-17): Principal Feasts (Christmas, Epiphany)
  red blackletter; Greater Feasts black blackletter; Lesser Feasts and Fasts
  roman; Commemorations italic. Fasts and Commemorations print no rank, and run
  on in the line as Vigils and Memories do.
  - Only Christmas and Epiphany are red in english-use.txt, and that is right: the
    other principal feasts are moveable or local (Feast of the Place,
    Dedication), so not in the kalendar proper.

## Working rules
- LuaLaTeX only. Fonts must come from TeX Live or `common/fonts/` (see its
  README), never `~/Library/Fonts`.
- english-use.txt's entries are generated by `tools/english-use-kalendar.py`;
  change them there and in the file, or the two will drift apart. Check with
  `python3 tools/english-use-kalendar.py OUT.txt` and compare with the file.
- Do not settle a liturgical question silently (dates, ranks, which saints).
  Raise it, and record the decision in the kalendar file's Notes.

## Status (parked 2026-12-17)
Done: the kalendar (12 pages, `make check` passes) in the agreed rank scheme;
1928 Principal Feasts recorded; added feasts on filled days made Memories;
years of death updated (YEARS OF DEATH in english-use.txt's Notes).

Under git since 2026-12-17; tag `kalendar-2026-12-17` is the kalendar as parked.

Plan (agreed 2026-12-17): one repository for several books sharing style and texts.
- Pocket books (`pocket.cls`): Book of Common Prayer, Primer.
- 6x9" chant books (`chantbook.cls`, Gregorio): Hymnal, Missal, Processional,
  Pontifical, Manual, sharing one corpus of `.gabc` files (`texts/chant/`),
  compiled by the Makefile into `build/`, never beside the sources.
- Layers: `house.sty` (every book), `ranks.sty`, components (`kalendar.sty`,
  `chant.sty`), then `books/<name>/` for trim size and contents.
- Hymnal and Processional overlap heavily (decided 2026-12-17):
  - Hymnal: hymns, processions, sequences and anthems, to sing the Prayer Book;
    follows prayer-book.txt.
  - Processional: the English Use counterpart; the same processions, sequences
    and anthems, but no hymns (those are in the Breviary); follows english-use.txt.
  - So the chant corpus is arranged by kind (`hymns/`, `processions/`,
    `sequences/`, `anthems/`), each piece in one file used by both books.
    Which day a piece is sung on belongs to each book's own contents list, not
    to the piece, since the two kalendars differ.
- Undecided: text both with and without music (hymns, the Ordinary): keep a
  plain copy, or extract the words from the `.gabc`.
- Every book is in English (decided 2026-12-17), so the Hymnal and Processional
  share the pieces themselves, words and music, not only the melodies.
- The Breviary already exists as PDFs and is not to be re-typeset. If it joins
  the shelf, it is as new pages before and after the existing PDF (front and
  back matter in the house style), joined with `pdfpages`. The new pages must
  match its trim size, and their folios must fit around its own.

Priorities (2026-12-17):
- First: the Prayer Book, built up slowly. Add its content a part at a time,
  proofread each part, and keep the styles clean and maintainable: every new
  kind of text gets its meaning-level markup and one place for its look, as the
  kalendar does with kal2tex/ranks.sty.
- Then, soon: the chant books, the Hymnal and Processional first.

Table of Lessons (decided 2026-12-17): it follows the kalendar in the Prayer
Book; a page left short before a brace group is acceptable. Proofread
2026-12-18.

Open, in suggested order:
1. The Prayer Book's next part (not yet chosen).
2. Check the shakier corrected years against the printed references (ODCC,
   Oxford Dictionary of Saints), Maclou c. 621 first. They were done from
   memory, not looked up.
3. Next kalendar pages: a table of moveable feasts, and a key to the ranks,
   typefaces and abbreviations.
4. Chant: `chantbook.cls`, `chant.sty`, one test page with a hymn.
5. The 1570, Humbert and Sarum kalendars build to 21-24 pages and log some
   overfull lines; fix only if they are to be printed.
