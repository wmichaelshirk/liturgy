# The Prayer Book. So far only its kalendar, set from english-use.txt for now.
KALENDAR ?= texts/kalendars/english-use.txt
prayer-book_PAGES := 12
prayer-book_DEPS := build/prayer-book/kalendar-data.tex

build/prayer-book/kalendar-data.tex: $(KALENDAR) texts/kalendars/day-notes.tsv tools/kal2tex.py
	@mkdir -p $(@D)
	python3 tools/kal2tex.py $(KALENDAR) texts/kalendars/day-notes.tsv $@
