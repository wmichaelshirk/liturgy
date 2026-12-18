Key conventions for the kalendar concordance

Every row of entries.tsv gets a key: one identifier for "the same feast" across
all eleven kalendars, whatever the language, wording or date.

Form
- Lowercase ASCII, words joined by hyphens. Saint first, then a distinguishing
  epithet only where needed: hilary-of-poitiers, edward-the-confessor,
  edward-king-martyr, thomas-becket, augustine-of-canterbury,
  augustine-of-hippo, gregory-the-great.
- Feasts of the Lord and of the B.V.M. lead with the subject: lord-circumcision,
  lord-epiphany, lord-transfiguration, lord-holy-name, bvm-purification,
  bvm-annunciation, bvm-visitation, bvm-assumption, bvm-nativity,
  bvm-conception, bvm-presentation, bvm-snows.
- Apostles and others with several feasts: the person, then the event:
  john-baptist-nativity, john-baptist-beheading, peter-chair-rome,
  peter-chair-antioch, peter-chains, paul-conversion, paul-commemoration,
  john-ante-portam-latinam, cross-invention, cross-exaltation,
  michael-archangel (29 Sep), michael-apparition (8 May),
  michael-in-monte-tumba (16 Oct).
- Translations, depositions, ordinations, etc. are separate feasts:
  thomas-becket-translation, cuthbert-translation, martin-translation,
  edward-the-confessor-translation, gregory-the-great-ordination.

Same feast = same key
- Same person or event, whatever the name: Childermas = Holy Innocents =
  SS. Innocentium -> holy-innocents; Candlemas = Purification ->
  bvm-purification; Frideswide = Fritheswithe = Fredeswida -> frideswide.
- A different date does not make a different key. A saint kept on 16 Nov in one
  book and 17 Nov in another has one key (that is how moves are found).
- But do not merge different people who share a name: Gabriel the Archangel
  (gabriel-archangel) vs St Gabriel Possenti (gabriel-possenti); Margaret of
  Antioch vs Margaret of Scotland; Edward king and martyr vs Edward the
  Confessor; the two Eusebiuses; the various Felixes. Use the epithet.

Combined and split entries
- If one line names several saints, give it every key that applies, joined
  by " + " in the key column: fabian + sebastian. Do this whenever ANY book
  keeps them separately; groups that are never separated anywhere keep one
  key (seven-brothers, forty-martyrs, eleven-thousand-virgins,
  holy-maccabees, cosmas-and-damian, perpetua-and-felicity,
  philip-and-james, simon-and-jude, crispin-and-crispinian).

Octaves, vigils, fasts
- Octave day of X: octave-day-<X key> (octave-day-lord-epiphany).
- Any day within an octave ("Of Oct.", "Die II infra octavam", AB "Oct."
  as a commemoration): within-octave-<X key>. All such days of one octave
  share the key; the pivot will show the date range.
- Vigil, eve or fast before X: vigil-<X key>, even where printed just
  "Vigil" or "Fast" (the feast is the next day's, or the one the gloss names).
  1570/AB "Vigil of Epiphany": vigil-lord-epiphany.

Other entries
- Calendar notes and memoranda: o-sapientia, lammas, resurrection-historical
  (27 Mar Sarum), dies-aegyptiaci not used.
- Anniversaries and services: all-souls, anniversary-<description>
  (Humbert), state-charles-martyr, state-restoration, state-gunpowder-plot.
- Commemorations of a saint who also has a feast elsewhere use that saint's
  key (a memory of St Hilary is still hilary-of-poitiers).

Output (per agent): keys-<months>.tsv with columns id<TAB>key, one row per
entries.tsv row in your months, plus glossary-<months>.tsv with columns
key<TAB>label (a short English label, one row per distinct key you used).
