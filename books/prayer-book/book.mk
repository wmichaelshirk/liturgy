# The Prayer Book. So far only its kalendar.
KALENDAR ?= texts/kalendars/prayer-book.txt
prayer-book_PAGES := 12
prayer-book_DEPS := build/prayer-book/kalendar-data.tex

build/prayer-book/kalendar-data.tex: $(KALENDAR) texts/kalendars/day-notes.tsv tools/kal2tex.py
	@mkdir -p $(@D)
	python3 tools/kal2tex.py $(KALENDAR) texts/kalendars/day-notes.tsv $@
