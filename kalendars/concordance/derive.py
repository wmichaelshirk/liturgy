#!/usr/bin/env python3
"""Derivation comparisons from concordance.tsv.

  derive.py OUTFILE TITLE PARENT:CHILD [PARENT:CHILD ...] [--union P1,P2:CHILD]

For each PARENT:CHILD pair: ADDED (in child, not parent), SUBTRACTED (in
parent, not child), MOVED (both, different dates), TIER CHANGED (both, same
date or moved, different tier). --union compares a child with two parents
together: new in neither parent / dropped from one or both.
"""
import csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {'1570': '1570 Roman Breviary', 'humbert': 'Humbert', 'sarum': 'Sarum 1531',
         'palmer': 'Palmer 1930', '1662': '1662 BCP', '1912': '1912 Scottish BCP',
         '1928': '1928 Proposed BCP', '1929': '1929 Scottish BCP',
         '1954': '1954 South African BCP', 'ab-uk': 'Anglican Breviary (UK)',
         'ab-sk': 'Anglican Breviary (SK)'}
rows = list(csv.DictReader(open(os.path.join(HERE, 'concordance.tsv'), encoding='utf-8'), delimiter='\t'))

def parse(cell):
    out = []
    for p in re.split(r'; (?=\d\d-\d\d )', cell) if cell else []:
        m = re.match(r'(\S+) (\S+) \((.*)\)( \?)?$', p)
        if m: out.append((m.group(1), m.group(2), m.group(3), bool(m.group(4))))
    return out

def show(r, b):
    return '; '.join(f"{d} {rk}{' ?' if q else ''}" for d, t, rk, q in parse(r[b]))

def head(r, b=None):
    d = parse(r[b])[0][0] if b and r[b] else r['date']
    return f"{d}  {r['label']}  [{r['key']}]"

def bydate(lst, b):
    return sorted(lst, key=lambda r: tuple(map(int, (parse(r[b])[0][0] if r[b] else r['date']).split('-'))))

def pair(parent, child):
    P, C = NAMES[parent], NAMES[child]
    add = [r for r in rows if r[child] and not r[parent]]
    sub = [r for r in rows if r[parent] and not r[child]]
    both = [r for r in rows if r[parent] and r[child]]
    add, sub, both = bydate(add, child), bydate(sub, parent), bydate(both, parent)
    moved, tier = [], []
    for r in both:
        p, c = parse(r[parent]), parse(r[child])
        if {x[0] for x in p} != {x[0] for x in c}: moved.append(r)
        if {x[1] for x in p} != {x[1] for x in c}: tier.append(r)
    title = f'{P}  ->  {C}'
    L = [title, '=' * len(title),
         f'Added {len(add)}, subtracted {len(sub)}, kept {len(both)} '
         f'(of which moved {len(moved)}, tier changed {len(tier)})', '']
    L += [f'ADDED in {C} ({len(add)})', '-' * 20]
    L += [f"{head(r, child)}\n       {show(r, child)}" for r in add] + ['']
    L += [f'SUBTRACTED from {P} ({len(sub)})', '-' * 20]
    L += [f"{head(r, parent)}\n       {show(r, parent)}" for r in sub] + ['']
    L += [f'MOVED ({len(moved)})', '-' * 20]
    L += [f"{head(r, parent)}\n       {P}: {show(r, parent)}  ->  {C}: {show(r, child)}" for r in moved] + ['']
    L += [f'TIER CHANGED ({len(tier)})', '-' * 20]
    L += [f"{head(r, parent)}\n       {P}: {show(r, parent)} [{'/'.join(sorted({x[1] for x in parse(r[parent])}))}]"
          f"  ->  {C}: {show(r, child)} [{'/'.join(sorted({x[1] for x in parse(r[child])}))}]" for r in tier] + ['']
    return L

def union(parents, child):
    a, b = parents
    A, B, C = NAMES[a], NAMES[b], NAMES[child]
    new = bydate([r for r in rows if r[child] and not r[a] and not r[b]], child)
    groups = [(f'in both {A} and {B}', [r for r in rows if r[a] and r[b] and not r[child]], (a,)),
              (f'in {A} only', [r for r in rows if r[a] and not r[b] and not r[child]], (a,)),
              (f'in {B} only', [r for r in rows if r[b] and not r[a] and not r[child]], (b,))]
    title = f'{A} + {B}  ->  {C}'
    L = [title, '=' * len(title),
         f'New in {C} (in neither parent): {len(new)}; dropped: '
         + ', '.join(f'{len(g)} {n}' for n, g, _ in groups), '']
    L += [f'NEW in {C}, in neither parent ({len(new)})', '-' * 20]
    L += [f"{head(r, child)}\n       {show(r, child)}" for r in new] + ['']
    for n, g, src in groups:
        L += [f'DROPPED by {C}: {n} ({len(g)})', '-' * 20]
        L += [f"{head(r, src[0])}\n       {show(r, src[0])}" for r in g] + ['']
    return L

args = sys.argv[1:]
out, title, rest = args[0], args[1], args[2:]
L = [title, 'Source: concordance/concordance.tsv (rebuild with concordance/derive.py)',
     'Entries include vigils/fasts, commemorations and calendar notes. Each entry:',
     'date, label, [key]; then the date(s) and rank as printed in the book named.',
     'Moves are kept feasts on a different date; tier changes use the tiers in',
     'comparison.txt (major / middle / minor / commemoration / vigil/fast / unranked).', '']
i = 0
while i < len(rest):
    if rest[i] == '--union':
        ps, c = rest[i + 1].split(':'); L += union(ps.split(','), c); i += 2
    else:
        p, c = rest[i].split(':'); L += pair(p, c); i += 1
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
open(out, 'w', encoding='utf-8').write('\n'.join(L))
print('\n'.join(l for l in L if l and l[0] not in ' -=' and not l[:2].isdigit()))
