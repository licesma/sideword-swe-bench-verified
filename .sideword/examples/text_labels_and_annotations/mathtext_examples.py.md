---
style: plain
---

## <module> {doc}

=================
Mathtext Examples
=================

Selected features of Matplotlib's math rendering engine.


## mathtext_demos {lead}
Selection of features following "Writing mathematical expressions" tutorial,
with randomly picked examples.

## doall#assign:mpl_grey_rgb {lead}
Colors used in Matplotlib online documentation.

## doall#assign:fig {lead}
Creating figure and axis.

## doall#assign:line_axesfrac {lead}
Gap between lines in axes coords

## doall#assign:full_demo {lead}
Plot header demonstration formula.

## doall#for:i_line, (title, demo) in enumerate(mathtext_demos.items()) {lead}
Plot feature demonstration formulae.

## <module>#if:'--latex' in sys.argv/with:open("mathtext_examples.ltx", "w") {lead}
Run: python mathtext_examples.py --latex
Need amsmath and amssymb packages.
