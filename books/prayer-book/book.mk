# The Prayer Book. So far its kalendar and the Table of Lessons.
KALENDAR ?= texts/kalendars/prayer-book.txt
prayer-book_PAGES := 37
prayer-book_DEPS := build/prayer-book/kalendar-data.tex build/prayer-book/lessons-data.tex

build/prayer-book/kalendar-data.tex: $(KALENDAR) texts/kalendars/day-notes.tsv tools/kal2tex.py
	@mkdir -p $(@D)
	python3 tools/kal2tex.py $(KALENDAR) texts/kalendars/day-notes.tsv $@

LESSONS ?= texts/lessons/alternative-1928.txt
build/prayer-book/lessons-data.tex: $(LESSONS) tools/lessons2tex.py
	@mkdir -p $(@D)
	python3 tools/lessons2tex.py $(LESSONS) $@
