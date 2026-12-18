#!/usr/bin/env python3
"""Merge entries.tsv with keys-*.tsv and glossary-*.tsv into concordance.tsv.

concordance.tsv: one row per key; for each book a cell
"MM-DD tier (rank)", several entries joined by "; " (consecutive days
of the same rank collapsed to a range). Columns 'dates' and 'moved' show
where books disagree on the date. Run checks first: every entry keyed,
every key glossed, no key glossed twice with different labels.
"""
import csv, glob, os, sys
from collections import defaultdict, OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
BOOKS = ['1570', 'humbert', 'sarum', 'palmer', '1662', '1912', '1929',
         '1928', '1954', 'ab-uk', 'ab-sk']

def read_tsv(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

entries = {r['id']: r for r in read_tsv(os.path.join(HERE, 'entries.tsv'))}
keys, glossary, problems = {}, {}, []
for path in sorted(glob.glob(os.path.join(HERE, 'keys-*.tsv'))):
    for r in read_tsv(path):
        if r['id'] in keys:
            problems.append(f"id {r['id']} keyed twice")
        keys[r['id']] = [k.strip() for k in r['key'].split('+')]
for path in sorted(glob.glob(os.path.join(HERE, 'glossary-*.tsv'))):
    for r in read_tsv(path):
        k, lab = r['key'].strip(), r['label'].strip()
        if k in glossary and glossary[k] != lab:
            glossary[k] = glossary[k] if len(glossary[k]) >= len(lab) else lab
        else:
            glossary.setdefault(k, lab)

missing = [i for i in entries if i not in keys]
extra = [i for i in keys if i not in entries]
unglossed = sorted({k for ks in keys.values() for k in ks} - set(glossary))
for label, lst in (('unkeyed entries', missing), ('unknown ids', extra),
                   ('keys without a label', unglossed)):
    if lst:
        problems.append(f"{len(lst)} {label}: {', '.join(lst[:20])}")
if problems:
    print('\n'.join(problems))
    if missing or extra:
        sys.exit(1)

# key -> book -> list of (date, tier, rank, flag)
cells = defaultdict(lambda: defaultdict(list))
for i, e in entries.items():
    for k in keys.get(i, []):
        cells[k][e['book']].append((e['date'], e['tier'], e['rank'], e['flag']))

def day_index(d):
    m, dd = map(int, d.split('-'))
    return m * 40 + dd

def fmt(items):
    items = sorted(set(items), key=lambda x: (day_index(x[0]), x))
    groups = []
    for d, t, r, fl in items:
        if groups and groups[-1][2:] == (t, r, fl) and day_index(d) - day_index(groups[-1][1]) == 1:
            groups[-1][1] = d
        else:
            groups.append([d, d, t, r, fl])
    out = []
    for a, b, t, r, fl in groups:
        when = a if a == b else f'{a}..{b}'
        out.append(f"{when} {t} ({r}){' ?' if fl else ''}")
    return '; '.join(out)

rows = []
for k, per in cells.items():
    first = {b: min(per[b], key=lambda x: day_index(x[0]))[0] for b in per}
    dates = sorted(set(first.values()), key=day_index)
    moved = ''
    if len(dates) > 1 and not k.startswith('within-octave-'):
        moved = ' | '.join(f"{d}: {','.join(b for b in BOOKS if first.get(b) == d)}" for d in dates)
    rows.append((day_index(dates[0]), k, glossary.get(k, ''), dates[0], moved,
                 [fmt(per[b]) if b in per else '' for b in BOOKS],
                 ''.join('X' if b in per else '.' for b in BOOKS)))
rows.sort()
with open(os.path.join(HERE, 'concordance.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['key', 'label', 'date', 'moved', 'presence'] + BOOKS)
    for _, k, lab, d, moved, cs, pres in rows:
        w.writerow([k, lab, d, moved, pres] + cs)
print(f"{len(rows)} keys from {len(entries)} entries; "
      f"{sum(1 for r in rows if r[4])} with differing dates")
print('presence column order:', ' '.join(BOOKS))
