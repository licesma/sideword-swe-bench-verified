---
style: plain
---

## refX {lead}
Hard-coded D65 illuminant

## husl_to_rgb {lead}
Public API

## _hrad_extremum#for:row in m/for:limit in (0.0, 1.0)/if:limit == 0.0 {lead}
This is a math hack to deal with tan quadrants, I'm too lazy to figure
out how to do this properly

## rgb_prepare#for:ch in triple/call:ret.append {lead}
Fix for Python 3 which by default rounds 4.5 down to 4.0
instead of Python 2 which is rounded to 5.0 which caused
a couple off by one errors in the tests. Tests now all pass
in Python 2 and Python 3

## xyz_to_luv#if:L == 0.0 {lead}
Black will create a divide-by-zero error
