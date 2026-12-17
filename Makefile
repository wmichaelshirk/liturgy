KALENDAR ?= kalendars/comparison/q5-proposed-palmer-kalendar.txt
TEX = cd build && TEXINPUTS=../book:.: lualatex -interaction=nonstopmode -halt-on-error

.PHONY: all check proof clean
all: build/kalendar.pdf

build/kalendar-data.tex: $(KALENDAR) book/kalendar-notes.tsv tools/kal2tex.py
	@mkdir -p build
	python3 tools/kal2tex.py $(KALENDAR) book/kalendar-notes.tsv $@

build/kalendar.pdf: build/kalendar-data.tex book/kalendar.tex book/diurnal.sty book/ranks.sty
	$(TEX) ../book/kalendar.tex > /dev/null || (tail -30 kalendar.log; false)

# one page per month, and nothing overfull or missing from the fonts
check: build/kalendar.pdf
	@grep -q '(12 pages' build/kalendar.log || (echo "FAIL: not 12 pages"; grep 'Output written' build/kalendar.log; false)
	@! grep -E 'Overfull|Missing character|^!|Font Warning' build/kalendar.log
	@echo "check: 12 pages, no overfull lines, no missing glyphs"

proof: build/kalendar.pdf
	gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=png16m -r200 -dTextAlphaBits=4 -sOutputFile=build/proof-%02d.png build/kalendar.pdf

clean:
	rm -rf build
