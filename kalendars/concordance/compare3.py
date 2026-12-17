#!/usr/bin/env python3
"""Question 1: compare the three base kalendars (1570, Humbert, 1662).
Writes ../comparison/q1-bases.txt from concordance.tsv."""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
import sys
NAMES = {'1570': ('1570', '1570 Roman Breviary'), 'humbert': ('Humbert', 'Humbert (Dominican, c. 1256)'),
         '1662': ('1662', '1662 Book of Common Prayer'), 'sarum': ('Sarum', 'Sarum Breviary 1531'),
         'palmer': ('Palmer', "Palmer's Diurnal 1930"), '1912': ('1912', '1912 Scottish BCP'),
         '1928': ('1928', '1928 Proposed BCP'), '1929': ('1929', '1929 Scottish BCP'),
         '1954': ('1954', '1954 South African BCP'), 'ab-uk': ('AB-UK', 'Anglican Breviary, Universal Kalendar'),
         'ab-sk': ('AB-SK', 'Anglican Breviary, Simplified Kalendar')}
# usage: compare3.py OUTFILE TITLE BOOK BOOK BOOK   (defaults: question 1)
if len(sys.argv) == 6:
    OUT, TITLE, cols = sys.argv[1], sys.argv[2], sys.argv[3:]
else:
    OUT = os.path.join(os.path.dirname(HERE), 'comparison', 'q1-bases.txt')
    TITLE, cols = 'Question 1: the three base kalendars compared', ['1570', 'humbert', '1662']
BASES = [(c, NAMES[c][1]) for c in cols]
SHORT = {c: NAMES[c][0] for c in cols}

rows = list(csv.DictReader(open(os.path.join(HERE, 'concordance.tsv'), encoding='utf-8'), delimiter='\t'))

def cell_brief(cell):
    # "01-14 major (Double); ..." -> "01-14 major"  (ranges kept, ranks dropped)
    parts = []
    for p in re.split(r'; (?=\d\d-\d\d )', cell):
        m = re.match(r'(\S+) (\S+) \((.*)\)( \?)?$', p)
        if m:
            parts.append(f"{m.group(1)} {m.group(2)}{' ?' if m.group(4) else ''}")
    return ', '.join(parts)

groups = {}
for r in rows:
    have = tuple(b for b, _ in BASES if r[b])
    if have:
        groups.setdefault(have, []).append(r)

def section(title, have):
    items = groups.get(have, [])
    lines = [title, '=' * len(title), f'{len(items)} feasts', '']
    for r in items:
        cells = '  |  '.join(f"{SHORT[b]}: {cell_brief(r[b])}" for b in have)
        lines.append(f"{r['date']}  {r['label']}  [{r['key']}]")
        lines.append(f"       {cells}")
    return lines + ['']

all3 = tuple(b for b, _ in BASES)
pairs = [(cols[0], cols[1]), (cols[0], cols[2]), (cols[1], cols[2])]
singles = [(c,) for c in cols]

# tier agreement among the shared-by-all-three
agree = sum(1 for r in groups.get(all3, [])
            if len({cell_brief(r[b]).split(', ')[0].split(' ')[1] for b in all3}) == 1)

out = [TITLE,
       'Books: ' + '; '.join(n for _, n in BASES),
       'Source: concordance/concordance.tsv (rebuild with concordance/compare3.py)',
       '',
       'Summary',
       f'  In all three:            {len(groups.get(all3, []))}'
       f'   (same tier in all three: {agree})']
for p in pairs:
    out.append(f"  Only {SHORT[p[0]]} + {SHORT[p[1]]}:".ljust(27) + f"{len(groups.get(p, []))}")
for s in singles:
    out.append(f"  Only {SHORT[s[0]]}:".ljust(27) + f"{len(groups.get(s, []))}")
out += ['',
        'Each entry: earliest date, label, [key]; then each book\'s date and tier',
        '(major / middle / minor / commemoration / vigil/fast / unranked, per',
        'comparison.txt). A different date in one book is a move; "?" marks an',
        'uncertain entry; a date range is a folded octave.', '']
out += section('A. In all three', all3)
for p in pairs:
    out += section(f'B. Only in {SHORT[p[0]]} and {SHORT[p[1]]}', p)
for s in singles:
    out += section(f'C. Only in {SHORT[s[0]]}', s)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out[:14]))
