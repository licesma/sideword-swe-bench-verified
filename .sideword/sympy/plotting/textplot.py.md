---
style: plain
---

## is_valid {doc}
Check if a floating point number is valid

## rescale {doc}
Rescale the given array `y` to fit into the integer values
    between `0` and `H-1` for the values between ``mi`` and ``ma``.
    

## textplot_str {doc}
Generator for the lines of the plot

## textplot_str#assign:x~2 {lead}
Calculate function values

## textplot_str#for:val in x/try/except:(ValueError, TypeError, ZeroDivisionError) {lead}
Not sure what exceptions to catch here or why...

## textplot_str#assign:y_valid {lead}
Normalize height to screen space

## textplot_str#assign:margin {lead}
Draw plot

## textplot_str#for:h in range(H - 1, -1, -1)/if:h in (0, H//2, H - 1) {lead}
Print y values

## textplot_str#assign:bottom~1 {lead}
Print x values
