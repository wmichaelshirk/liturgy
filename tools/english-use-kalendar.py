"""Generate the entries of texts/kalendars/english-use.txt from Palmer's kalendar
and the concordance. Writes the twelve months only: the file's header and Notes
are kept by hand.

    python3 tools/english-use-kalendar.py OUT.txt
"""
import csv,re,glob,sys,os
K=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'research','kalendars')+'/'
keys={}
for f in glob.glob(K+'concordance/keys-*.tsv'):
    for r in csv.DictReader(open(f),delimiter='\t'): keys[r['id']]=r['key']
ents=[r for r in csv.DictReader(open(K+'concordance/entries.tsv'),delimiter='\t') if r['book']=='palmer']
conc={r['key']:r for r in csv.DictReader(open(K+'concordance/concordance.tsv'),delimiter='\t')}
lines=open(K+'sources/sarum-palmer.txt').read().split('\n')
months=['JANUARY','FEBRUARY','MARCH','APRIL','MAY','JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER']
# collect palmer entry lines in order
pl=[];m=None
for L in lines:
    if L.strip() in months: m=months.index(L.strip())+1
    elif L.startswith('Notes'): break
    elif m and re.match(r'\d\d  ',L): pl.append((m,L))
assert len(pl)==len(ents),(len(pl),len(ents))
cols=[('1928','28'),('1929','29'),('1954','54'),('ab-sk','SK')]
def tag(key,base_mm_dd=None):
    parts=[conc[k] for k in key.split(' + ')]; out=[];off=[]
    for c,t in cols:
        ds=[p[:5] for r in parts if r[c] for p in re.split(r'; (?=\d\d-\d\d )',r[c])]
        if not ds: continue
        if base_mm_dd is None or base_mm_dd in ds: out.append(t)
        else: off.append((ds[0],t))
    MN=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    grp={}
    for d,t in off: grp.setdefault(d,[]).append(t)
    offs=[' '.join(ts)+f" on {int(d[3:])} {MN[int(d[:2])-1]}" for d,ts in grp.items()]
    s=' '.join(out)
    return s+('; ' if s and offs else '')+'; '.join(offs)
DROP={'edward-the-confessor','octave-day-thomas-becket','benedict-biscop','wulfstan','werburgh','oswald-of-worcester','chad','withburga','edward-king-martyr','hildelith','richard-of-chichester','alphege','john-of-beverley','aldhelm','botulph','edward-king-martyr-translation','martin-translation','thomas-becket-translation','benedict-translation','swithun-translation','oswald-king-martyr','hilda','cuthbert-translation','edith-of-wilton','ninian','ethelburga-of-barking','wilfrid','etheldreda-translation','frideswide','winifred','erkenwald-translation','edmund-of-canterbury','edmund-king-martyr','birinus',}  # osmund and brigid-of-kildare kept by choice (founder of the Use; widely venerated)
RENAME={'edward-the-confessor-translation':'S. Edward, K.C. †1066'}
# Years of death brought into line with modern scholarship, here only; sarum-palmer.txt stays as printed.
FIX={
 'francis-de-sales':('†1662','†1622','year corrected from Palmer\'s misprint 1662'),
 'lucian-of-beauvais':('†290','†c. 290','year corrected: 290; date traditional, not recorded'),
 'agnes':('†303','†c. 304','year corrected: 303; Diocletianic persecution; year not certain'),
 'polycarp':('†167','†c. 155','year corrected: 167; Martyrdom of Polycarp dated 155/156; 167 is Eusebius'),
 'brigid-of-kildare':('†525','†c. 525','year corrected: 525; annals vary, 524-528'),
 'ignatius-of-antioch':('†107','†c. 107','year corrected: 107; under Trajan; year not certain'),
 'blaise':('†316','†c. 316','year corrected: 316; year traditional'),
 'dorothy':('†303','†c. 311','year corrected: 303; usually placed c. 311'),
 'scholastica':('†543','†c. 543','year corrected: 543; year traditional'),
 'david-of-menevia':('†544','†c. 589','year corrected: 544; Welsh annals give 589 or 601; 544 is a late tradition'),
 'patrick':('†465','†5th cent.','year corrected: 465; 461 and c. 493 both argued; no consensus'),
 'cyril-of-jerusalem':('†c. 389','†c. 386','year corrected: c. 389; died 386 or 387'),
 'benedict':('†543','†c. 547','year corrected: 543; now placed c. 547'),
 'gregory-nazianzen':('†391','†c. 390','year corrected: 391; died 389 or 390'),
 'boniface-of-mainz':('†755','†754','year corrected: 755; martyred 5 June 754'),
 'alban':('†303','†3rd-4th cent.',"year corrected: 303; Bede's 304 is doubted; c. 209 and c. 250s are argued"),
 'helena-empress':('†328','†c. 330','year corrected: 328; died c. 329-330'),
 'dominic':('†1222','†1221','year corrected: 1222; died 6 Aug. 1221'),
 'lambert-of-maastricht':('†c. 709','†c. 705','year corrected: c. 709; killed c. 705-706'),
 'jerome':('†419','†420','year corrected: 419; died 30 Sept. 420'),
 'remigius + germanus-companion-of-remigius + vedast + bavo':('†c. 532','†c. 533','year corrected: c. 532; died 13 Jan. 533, or a little later'),
 'denys-of-paris':('†c. 286','†c. 250','year corrected: c. 286; Gregory of Tours puts him under Decius'),
 'crispin-and-crispinian':('†288','†c. 286','year corrected: 288; year traditional'),
 'machutus':('†565','†c. 621','year corrected: 565; usual modern date; very uncertain'),
 'gertrude-the-great':('†1292','†c. 1302','year corrected: 1292; died 17 Nov. 1301 or 1302'),
 'gregory-thaumaturgus':('†271','†c. 270','year corrected: 271; died c. 270-275'),
 'catherine-of-alexandria':('†307','†c. 305','year corrected: 307; legendary; year traditional'),
 'john-of-damascus':('†780','†c. 749','year corrected: 780; died c. 749 (Kazhdan; ODCC)'),
 'lucy':('†303','†c. 304','year corrected: 303; Diocletianic persecution; year not certain'),
}
REMARK={'osmund':'kept as compiler of the Sarum Use'}
ADD=[ # (mm,dd,key,name,rank,why)
 (2,3,'ansgar','S. Ansgar, Abp. of Hamburg, Apostle of the North. †865','Memory',''),
 (2,6,'titus','S. Titus, Bp. of Crete','Memory',''),
 (2,9,'cyril-of-alexandria','S. Cyril, Patriarch of Alexandria, D. †444','Three Lessons','Eastern Doctor'),
 (4,4,'isidore-of-seville','S. Isidore, Bp. of Seville, D. †636','Memory','Doctor'),
 (4,14,'justin-martyr','S. Justin, M. †c. 165','Three Lessons',''),
 (6,18,'ephrem-the-syrian','S. Ephrem the Syrian, Deacon, D. †373','Three Lessons','Eastern Doctor'),
 (6,28,'irenaeus','S. Irenaeus, Bp. of Lyons, M. †c. 202','Memory',''),
 (7,14,'bonaventure','S. Bonaventure, Bp. D. †1274','Three Lessons','Doctor'),
 (9,19,'theodore-of-canterbury','S. Theodore of Tarsus, Abp. of Canterbury. †690','Three Lessons',''),
 (11,7,'willibrord','S. Willibrord, Abp. of Utrecht, Apostle of Frisia. †739','Three Lessons',''),
 (12,4,'clement-of-alexandria','S. Clement of Alexandria, P. D. †c. 215','Memory',''),
 (12,16,'o-sapientia','O Sapientia','no rank given','calendar note'),
]
rows=[];dropped=[]
for (m,L),e in zip(pl,ents):
    k=keys[e['id']]; dd=L[:2]; assert e['date']==f"{m:02d}-{dd}",(e,L)
    if set(k.split(' + '))&DROP:
        assert set(k.split(' + '))<=DROP,k
        dropped.append((e['date'],L[4:].split('  [')[0],k)); continue
    name,rank=L[4:].rsplit('  [',1); rank=rank.rstrip(']')
    t=tag(k,e['date']); note=''
    if k in RENAME: note='renamed; '; name=RENAME[k]+re.sub(r'^.*?(,\s*\d+)?$',lambda mo: mo.group(1) or '',name) if False else RENAME[k]
    if k in FIX:
        old,new,why=FIX[k]; assert old in name,name
        name=name.replace(old,new); t=(t+'; ' if t else '')+why
    if k in REMARK: t=(t+'; ' if t else '')+REMARK[k]
    rows.append((m,int(dd),0,f"{dd}  {name}  [{rank}]  {{P{'; '+note.rstrip('; ') if note else ''}{'; '+t if t else ''}}}"))
for m,d,k,n,rk,why in ADD:
    t=tag(k,f"{m:02d}-{d:02d}")
    rows.append((m,d,1,f"{d:02d}  {n}  [{rk}]  {{added; {t}{'; '+why if why else ''}}}"))
rows.sort(key=lambda r:(r[0],r[1],r[2]))
out=[]
for i,mn in enumerate(months,1):
    out.append(mn); out+= [r[3] for r in rows if r[0]==i]; out.append('')
open(sys.argv[1],'w').write('\n'.join(out))
print(len(rows),'entries;',len([r for r in rows if r[2]]),'added;',len(dropped),'dropped')
for d in dropped: print(*d,sep='  ')
