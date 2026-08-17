---
style: plain
---

## <module> {doc}

================
Logit Demo
================

Examples of plots with logit axes.


## <module>#for:i in range(3) {lead}
Common part, for the example, we will do the same plots on all graphs

## <module>#call:axs[0, 0].set {lead}
First line, logitscale, with standard notation

## <module>#call:axs[1, 0].set {lead}
Second line, logitscale, with survival notation (with `use_overline`), and
other format display 1/2

## <module>#call:axs[2, 0].set {lead}
Third line, linear scale
