Kalendar concordance

Files
- concordance.tsv  one row per feast key. Columns: key, label, date (earliest),
                   moved (dates per book where books disagree), presence (X/.
                   per book, in the column order below), then one cell per book:
                   "MM-DD tier (rank as printed)", several entries joined by "; ",
                   " ?" marking an uncertain entry. Book columns:
                   1570 humbert sarum palmer 1662 1912 1929 1928 1954 ab-uk ab-sk
- entries.tsv      every dated entry of the eleven kalendar files, with its tier.
- keys-MM-MM.tsv   key assigned to each entry (by two-month block).
- glossary-*.tsv   English label for each key.
- KEYS.md          the key conventions.
- extract.py       rebuilds entries.tsv from ../sources/*.txt (tier rules from
                   ../comparison.txt live here).
- build.py         merges entries + keys + glossaries into concordance.tsv and
                   checks that every entry is keyed.

Rebuild after editing a kalendar file: run extract.py, then build.py. Entry ids
are positional, so if lines were added or removed in a kalendar, the keys for
that file must be re-checked (build.py reports unkeyed or unknown ids).

Judgement calls worth knowing when reading results
- 29 Jun: 1662/1912/1928/1929 "St Peter" shares the key peter-and-paul; the
  Anglican narrowing to Peter alone is not shown as a deletion.
- 1 Aug: Lammas (1662-1929) is its own key, not peter-chains; 1954 restores
  St Peter's Chains.
- 26 Sep: 1662/1912 "Cyprian, Archbishop of Carthage" is keyed as Cyprian of
  Carthage (as printed), though the date is that of Cyprian and Justina
  (Cyprian of Antioch), which Sarum, 1570 and the AB keep.
- Main feasts kept on different historical days are treated as moves of one
  key: Ambrose (4 Apr death / 7 Dec ordination), Remigius (13 Jan Humbert /
  1 Oct), Ignatius of Antioch (1 Feb / 17 Dec), Hilda, Osmund (16 Jul 1954).
- Translations, depositions and ordinations are separate keys (e.g. 13 Oct is
  edward-the-confessor-translation in every book; 17 Oct is
  etheldreda-translation).
- Days within an octave share within-octave-<feast>; AB "Oct." commemorations
  26-31 Dec are all within-octave-lord-nativity.
- Uncertain identifications (name only, no epithet in the source) include
  albinus-of-angers, julian-of-le-mans, sulpicius-of-bourges, laud-of-coutances,
  justus-of-beauvais, firmin-of-amiens, germanus-companion-of-remigius,
  isidore-of-seville (AB), peter-martyr-of-verona (AB 29 Apr).
