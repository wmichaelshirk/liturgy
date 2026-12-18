% The pocket books: Prayer Book, Primer. Palmer's Diurnal is the model.
% A book may change the page with \geometry{...} after \documentclass.
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{pocket}[2026/12/17 Pocket book]
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax
\LoadClass[10pt,twoside]{article}

% ---- Page: foolscap octavo, 4 1/4 x 6 3/4 in
\RequirePackage[paperwidth=4.25in, paperheight=6.75in,
  inner=0.5in, outer=0.42in, top=0.42in, bottom=0.62in,
  footskip=0.28in, nohead]{geometry}

\RequirePackage{house}
\endinput
