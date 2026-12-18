# Fonts not in TeX Live

Everything else comes from TeX Live. The Makefile adds this folder to the
font path (`OPENTYPEFONTS`), so a copy installed on the machine is never used.

- `kjv1611/`: KJV1611 v3.6.1 by Fredrick R. Brennan, from
  <https://github.com/ctrlcctrlv/kjv1611> (SIL Open Font License 1.1; see its
  `LICENSE.txt`, which must stay beside the font). The house blackletter.
  Set with its `hist` feature (long s, round r, U for V, J for I).
  `common/tex/house-fonts.lua` makes sure this copy is the one used.
