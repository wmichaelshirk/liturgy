# local/: what belongs to one church

Everything here but this file is kept out of git (`.gitignore`): the
repository is public, and a church's name and arms are its own.

- `church.tex`: read by `titlepage.sty`, if present. It may say
  `\Church{...}`, `\Arms{file}`, `\Press{...}`, `\PublicationYear{...}`.
  Without it, the title page leaves out the authority, arms and press.
- `*.svg`: arms and other art. The Makefile turns each into
  `build/local/*.pdf` with Inkscape, and LaTeX finds it by its bare name.
