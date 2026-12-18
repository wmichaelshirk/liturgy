#!/usr/bin/env python3
"""Extract every dated entry from the kalendar files into entries.tsv,
with a broad tier computed by the rules in comparison.txt."""
import re, os, csv
HERE = os.path.dirname(os.path.abspath(__file__))
KAL = os.path.join(os.path.dirname(HERE), 'sources')
FILES = {  # column id -> file
 '1570':'1570-tridentine-breviary.txt', 'humbert':'dominican-humbert.txt',
 '1662':'1662-bcp.txt', '1912':'1912-scottish-bcp.txt', '1928':'1928-proposed-bcp.txt',
 '1929':'1929-scottish-bcp.txt', '1954':'1954-south-african-bcp.txt',
 'sarum':'sarum.txt', 'palmer':'sarum-palmer.txt',
 'ab-uk':'anglican-breviary-uk.txt', 'ab-sk':'anglican-breviary-sk.txt'}
MONTHS = ['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST',
          'SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
LINE = re.compile(r'^([0-3][0-9])  (.+)  \[([^\]]+)\]\s*$')

def tier(col, rank):
    r = rank.lower()
    if 'vigil' in r or r == 'fast': return 'vigil/fast'
    if col == '1570':
        return {'duplex':'major','semiduplex':'middle','simplex':'minor',
                'commemoratio':'commemoration'}.get(r.replace(' (?)',''), '?')
    if col == 'humbert':
        if r.startswith('totum duplex') or r.startswith('duplex'): return 'major'
        if r.startswith('semiduplex') or r.startswith('simplex'): return 'middle'
        if r.startswith('iii lectiones'): return 'minor'
        if r.startswith('memoria'): return 'commemoration'
        return 'unranked'
    if col in ('1662','1912','1929'):
        if r.startswith('red-letter') or r == 'scottish proper': return 'major'
        if r.startswith('black-letter'): return 'minor'
        return 'unranked'   # State
    if col in ('1928','1954'):
        if r.startswith('greater feast'): return 'major'
        if r.startswith('lesser feast'): return 'minor'
        if r == 'commemoration': return 'commemoration'
        return 'unranked'   # Memorandum, Calendar note
    if col == 'sarum':
        if r == 'invitatorium triplex': return 'middle'          # 15 Sep, flagged
        r = re.sub(r'invitatorium (triplex|duplex|simplex),?\s*', '', r)  # invitatory grade does not set the tier
        if 'duplex' in r or 'principale' in r: return 'major'
        if r.startswith('memoria') or 'mediae lectiones' in r: return 'commemoration'
        if 'ix lectiones' in r: return 'middle'
        if 'cum nocturno' in r: return 'minor'
        if 'iii lectiones cum regimine chori' in r: return 'middle'
        if 'iii lectiones' in r: return 'minor'
        if r.startswith('cum regimine chori'): return 'middle'   # 9 May, flagged
        return 'unranked'
    if col == 'palmer':
        if 'double' in r: return 'major'
        if r in ('nine lessons','three lessons with rulers'): return 'middle'
        if r == 'three lessons': return 'minor'
        if r == 'memory': return 'commemoration'
        return 'unranked'
    if col in ('ab-uk','ab-sk'):   # Roman system, by analogy with 1570
        if r.startswith('double') or r.startswith('greater double'): return 'major'
        if r.startswith('semidouble'): return 'middle'
        if r.startswith('simple'): return 'minor'
        if r.startswith('commemoration'): return 'commemoration'
        return 'unranked'
    return '?'

FLAG_DAYS = {('sarum','09-15'),('sarum','05-09'),('sarum','03-27')}
rows = []
for col, fn in FILES.items():
    m = None
    for ln in open(os.path.join(KAL, fn), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln in MONTHS: m = MONTHS.index(ln) + 1; continue
        if ln.startswith('Notes:'): break
        mt = LINE.match(ln)
        if m and mt:
            d, name, rank = mt.groups()
            date = f'{m:02d}-{d}'
            flag = '?' if ('(?)' in name or '(?)' in rank or (col, date) in FLAG_DAYS) else ''
            rows.append([f'{col}:{len(rows)+1:04d}', col, date, name.strip(), rank, tier(col, rank), flag])
with open(os.path.join(HERE, 'entries.tsv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['id','book','date','name','rank','tier','flag'])
    w.writerows(rows)
print(len(rows), 'entries')
