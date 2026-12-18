#!/usr/bin/env python3
"""Turn a kalendar text file into LaTeX markup for common/tex/kalendar.sty.

    kal2tex.py KALENDAR.txt NOTES.tsv OUT.tex

Emits meaning, never appearance: every feast becomes
\\Feast{rank}{name}{rest}{rank as printed}, and common/tex/ranks.sty decides how a
rank looks. Roman dates and dominical letters are computed, not stored.
Stops with an error on any line or rank it does not understand.
"""
import csv
import re
import sys
from collections import defaultdict

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
LENGTHS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# Rank as written in a kalendar file -> rank id used by ranks.sty.
# The first pattern that matches wins, so the order matters. Covers Palmer,
# Sarum 1531, 1570, Humbert, 1928 and our prayer-book.txt; any other wording
# stops the run.
RANKS = [(re.compile(p), rank) for p, rank in [
    (r"Memory|Memoria\b|Mediae lectiones|Commemoratio$", "memory"),
    (r"Commemoration$", "commemoration"),
    (r"Vigil(ia)?$", "vigil"),
    (r"Fast$", "fast"),
    (r"no rank given|Memorandum", "unranked"),
    (r"Principal Double|Totum duplex|.*principale", "principal"),
    (r"Greater Feast \(principal\)", "principal"),
    (r"Greater Feast", "greaterfeast"),
    (r"Greater Double|Majus duplex", "greater"),
    (r"Lesser Double|Minus duplex", "lesser"),
    (r"Inferior Double|Inferius duplex", "inferior"),
    (r"Duplex|Festum duplex", "double"),
    (r"Semiduplex", "semidouble"),
    (r"Nine Lessons|.*\bix lectiones", "nine"),
    (r"Three Lessons with Rulers|.*cum regimine chori|Cum regimine chori", "rulers"),
    (r"Invitatorium triplex$", "nine"),   # 15 Sep 1531; see comparison.txt
    (r"Three Lessons$|.*\biii lectiones|III lectiones", "three"),
    (r"Simplex", "simple"),
    (r"Lesser Feast", "lesserfeast"),
]]
# The same word can mean different things: Humbert's Simplex has nine lessons,
# the Roman Simplex of 1570 three. Keyed by a word in the "Kalendar:" line.
BOOK_RANKS = {"Humbert": {"simple": "ninesimplex"}}
# 1570 calls every double "Duplex". By choice, we treat these two as principal.
BOOK_DAYS = {"Pius V": {(1, 6): "principal", (12, 25): "principal"}}
RUN_ON = {"memory", "commemoration", "vigil", "fast"}
UNPRINTED = {"memory", "commemoration", "vigil", "fast", "unranked"}   # no rank printed after the entry

ENTRY = re.compile(r"(\d\d)  (.+?)  \[([^\]]+)\](?:  \{[^}]*\})?$")
# The name proper ends at the first comma, or before a year, dagger or gloss.
NAME_END = re.compile(r",| (?=\()|\.? (?=†)|\. (?=\d)")


def roman(n):
    out = ""
    for value, digits in ((10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= value:
            out, n = out + digits, n - value
    return out


def tex(s):
    s = re.sub(r"([&%$#_{}])", r"\\\1", s)
    s = s.replace("†c. ", r"†\textit{c.}~").replace("'", "’")
    s = s.replace(" †", r" \Obit{}")
    # keep "S. Name" and "B.V. Mary" together
    return re.sub(r"\b(SS?\.|B\.V\.) ", r"\1~", s)


def roman_date(month, day):
    """Return the TeX for the Roman date, as Palmer prints it."""
    nones = 7 if month in (3, 5, 7, 10) else 5
    ides = nones + 8
    if day == 1:
        return rf"\RomanWord{{{MONTHS[month - 1]}}}"
    if day == nones:
        return r"\RomanWord{Nones}"
    if day == ides:
        return r"\RomanWord{Ides}"
    if day < nones:
        n, unit = nones - day + 1, "Nones" if day == 2 else "n’"
    elif day < ides:
        n, unit = ides - day + 1, "Ides" if day == nones + 1 else "id’"
    else:
        n = LENGTHS[month - 1] + 2 - day
        if day == ides + 1:
            return rf"\RomanKalends{{{roman(n)}}}{{{MONTHS[month % 12]}}}"
        unit = "kl’"
    return (rf"\RomanFirst{{{roman(n)}}}{{{unit}}}" if unit[0].isupper()
            else rf"\RomanDay{{{roman(n)}}}{{{unit}}}")


def read_kalendar(path):
    days, month = defaultdict(list), None
    with open(path, encoding="utf-8") as f:
        title = f.readline()
    special = {k: v for book, ranks in BOOK_RANKS.items() if book in title
               for k, v in ranks.items()}
    raised = {k: v for book, dates in BOOK_DAYS.items() if book in title
              for k, v in dates.items()}
    names = [m.upper() for m in MONTHS]
    for number, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.rstrip()
        if line.startswith("Notes"):
            break
        if line in names:
            month = names.index(line) + 1
        elif month and line:
            m = ENTRY.match(line)
            if not m:
                sys.exit(f"{path}:{number}: cannot read entry: {line}")
            day, text, rank = int(m[1]), m[2], m[3]
            rank_id = next((r for p, r in RANKS if p.match(rank)), None)
            if rank_id is None:
                sys.exit(f"{path}:{number}: unknown rank: {rank}")
            if not 1 <= day <= LENGTHS[month - 1]:
                sys.exit(f"{path}:{number}: no such day: {day}")
            if rank_id == "double":
                rank_id = raised.get((month, day), rank_id)
            days[month, day].append((text, special.get(rank_id, rank_id), rank))
    if {m for m, _ in days} != set(range(1, 13)):
        sys.exit(f"{path}: not all twelve months were found")
    return days


def feast(text, rank, printed):
    star = text.startswith("*")
    text = text.lstrip("*")
    cut = NAME_END.search(text)
    name, rest = (text[:cut.start()], text[cut.start():]) if cut else (text, "")
    if not (rest or name).endswith("."):
        rest += "."
    # (principal), (proper) are editors' labels, not part of the printed rank
    printed = re.sub(r" \((principal|proper)\)$", "", printed)
    printed = "" if rank in UNPRINTED else printed
    macro = r"\Feast*" if star else r"\Feast"
    return rf"{macro}{{{rank}}}{{{tex(name)}}}{{{tex(rest)}}}{{{printed}}}"


def day_body(entries, note):
    """Palmer's rule: a Memory or Vigil (or a Commemoration or Fast) runs on in the
    line; a Supplement Memory (*), or a second feast, has its own line. So does
    a Memory that follows one of those, lest it seem part of the Supplement."""
    out, own_line = "", False
    for i, (text, rank, printed) in enumerate(entries):
        if i:
            run_on = (rank in RUN_ON and not text.startswith("*")
                      and not own_line)
            own_line = not run_on
            out += r"\RunOn " if run_on else r"\OwnLine "
        out += feast(text, rank, printed)
    if note:
        out += (r"\NoteGap " if entries else "") + rf"\DayNote{{{note}}}"
    return out


def main(kalendar, notes_path, out_path):
    days = read_kalendar(kalendar)
    with open(notes_path, encoding="utf-8") as f:
        notes = {(int(r["date"][:2]), int(r["date"][3:])): r["note"]
                 for r in csv.DictReader(f, delimiter="\t")}
    out, ordinal = [f"% GENERATED by tools/kal2tex.py from {kalendar}. Do not edit."], 0
    for month, (name, length) in enumerate(zip(MONTHS, LENGTHS), 1):
        out.append(rf"\begin{{KalMonth}}{{{name}}}")
        for day in range(1, length + 1):
            letter = "Abcdefg"[ordinal % 7]
            ordinal += 1
            body = day_body(days.get((month, day), []), notes.get((month, day)))
            out.append(rf"\KalDay{{{day}}}{{{letter}}}{{{roman_date(month, day)}}}{{{body}}}")
        if month == 2:
            out.append(r"\KalDay{29}{}{}{}")
        out.append(r"\end{KalMonth}")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print(f"{sum(map(len, days.values()))} entries, {len(notes)} notes -> {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
