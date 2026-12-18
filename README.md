# Liturgy

Liturgical books set in one style, after the Oxford University Press books of
about 1920 (G. H. Palmer's *Diurnal*, 1930, is the model). So far there is one
book, the Prayer Book. Right now it has a title page, its kalendar and the 1928
Alternative Table of Lessons.

## What you need

- **TeX Live** (2026 or close), with LuaLaTeX. The fonts come from TeX Live
  (EB Garamond, Gregorio's ornaments), except the blackletter, KJV1611, which
  is in `common/fonts/`. Nothing needs installing besides TeX Live.
- **Python 3**: turns the texts in `texts/` into LaTeX.
- **GNU Make**.
- Optional: **Ghostscript** (`gs`) for PNG proofs; **Inkscape** if you have
  your own arms in `local/` (see below).

## Building

All the books:

    make            # every book, as build/<name>/<name>.pdf
    make check      # build every book, then check each one

One book (each book's name is its folder in `books/`):

    make prayer-book          # build/prayer-book/prayer-book.pdf
    make check-prayer-book    # build it, then check it
    make proof-prayer-book    # one PNG per page, build/prayer-book/proof-NN.png

`make check` fails if a book has the wrong number of pages, an overfull line,
or a character missing from the fonts. A clean check does not mean a good page,
so look at the proofs after any change to the look.

LaTeX runs up to three times per book, as some marks (the footnote symbols in
the Table of Lessons) only settle on a later run. Everything generated goes in
`build/`; `make clean` removes it. Don't edit anything there: fix the source and
build again (`make -B` rebuilds everything).

## Where things are

- `texts/`: the texts, in plain files easy to edit and proofread (the
  kalendars, the Table of Lessons). The format of each is described at its top.
- `tools/`: scripts that turn those texts into LaTeX markup.
- `common/fonts/`: fonts not in TeX Live (with their licences).
- `common/tex/`: the shared style: `house.sty` (type, colour, folios), the
  page classes, and one package for each kind of content.
- `books/<name>/`: one book: `<name>.tex`, its own words (like the title page),
  and `book.mk` (its generated inputs and its expected page count).
- `research/`: transcriptions and comparisons behind the texts.

## Your own church: `local/`

The title page can name the church a book is set forth for, and show its arms
and press. Those belong to one church, so they are not in this repository.
Put them in `local/` (git ignores everything there but its README):

- `local/church.tex`, for example:

      \Church{Name of the Church}
      \Arms{arms}            % local/arms.svg
      \Press{Name of the Press}
      \PublicationYear{MMXXVI}   % optional; default: this year

- `local/arms.svg`. The Makefile converts it to PDF with Inkscape. If
  Inkscape isn't on your `PATH`, give its location:
  `make INKSCAPE=/path/to/inkscape`.

Without `local/`, every book still builds, and the title page just leaves out
the church, arms and press.
