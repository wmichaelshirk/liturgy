# Each book is books/<name>/<name>.tex, built in build/<name>/.
# LaTeX finds files in the book's own folder first, then local/, then common/tex/;
# fonts in TeX Live, then common/fonts/.
# LaTeX runs again (up to three times) while the log asks for a rerun:
# marks such as the footnote symbols are only right on a later run.
# A book's book.mk may add <name>_DEPS (generated inputs, with their rules)
# and <name>_PAGES (the page count `make check` insists on).
BOOKS := $(notdir $(wildcard books/*))
COMMON := $(wildcard common/tex/*) $(wildcard common/fonts/*/*.otf)
include $(wildcard books/*/book.mk)

# local/ holds what belongs to one church (not in git; see local/README.md).
# Its SVG art becomes PDF in build/local/, for every book.
INKSCAPE ?= $(or $(shell command -v inkscape),/Applications/Inkscape.app/Contents/MacOS/inkscape)
LOCAL := $(wildcard local/*.tex) $(patsubst local/%.svg,build/local/%.pdf,$(wildcard local/*.svg))
build/local/%.pdf: local/%.svg
	@mkdir -p $(@D)
	$(INKSCAPE) --export-area-drawing --export-type=pdf --export-filename=$@ $<

.PHONY: all check proof clean $(BOOKS) $(BOOKS:%=check-%) $(BOOKS:%=proof-%)
all: $(BOOKS)
check: $(BOOKS:%=check-%)
proof: $(BOOKS:%=proof-%)

define BOOK
$1: build/$1/$1.pdf

build/$1/$1.pdf: books/$1/$1.tex $$(wildcard books/$1/*.sty) $(COMMON) $(LOCAL) $$($1_DEPS)
	@mkdir -p build/$1
	cd build/$1 && export TEXINPUTS=../../books/$1:../../local:../local:../../common/tex:.: \
	  OPENTYPEFONTS=../../common/fonts//: && \
	  for run in 1 2 3; do \
	    lualatex -interaction=nonstopmode -halt-on-error ../../books/$1/$1.tex > /dev/null \
	    || { tail -30 $1.log; exit 1; }; \
	    grep -q 'Rerun' $1.log || break; \
	  done

# nothing overfull or missing from the fonts; the right number of pages
check-$1: build/$1/$1.pdf
	@! grep -E 'Overfull|Missing character|^!|Font Warning' build/$1/$1.log
	@test -z "$$($1_PAGES)" || grep -q '($$($1_PAGES) pages' build/$1/$1.log \
	  || (echo "FAIL: $1 is not $$($1_PAGES) pages"; grep 'Output written' build/$1/$1.log; false)
	@echo "check $1: $$(or $$($1_PAGES),any number of) pages, no overfull lines, no missing glyphs"

proof-$1: build/$1/$1.pdf
	gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=png16m -r200 -dTextAlphaBits=4 \
	  -sOutputFile=build/$1/proof-%02d.png build/$1/$1.pdf
endef
$(foreach b,$(BOOKS),$(eval $(call BOOK,$b)))

clean:
	rm -rf build
