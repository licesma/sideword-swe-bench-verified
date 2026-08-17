---
style: plain
---

## <module> {lead}
Check the plot docstring

## b#arg:(x, 2, 4)/item:x {trail}
cartesian plot

## e#arg:exp(-x)/arg:-x {trail}
cartesian plot (and coloring, see below)

## f#arg:sin(x)/arg:x {trail}
3d parametric line plot

## g#arg:(x, -5, 5)/item:x {trail}
3d surface cartesian plot

## h#arg:(u, 0, 10)/item:u {trail}
3d parametric surface plot

## <module>#assign:e[0].line_color {lead}
Some aesthetics

## param_line_2d {lead}
Some more stuff on aesthetics - coloring wrt coordinates or parameters

## <module>#assign:param_line_2d[0].line_color {trail}
parametric

## <module>#assign:param_line_2d[1].line_color {trail}
coordinates

## <module>#assign:param_line_3d[0].line_color {trail}
parametric

## <module>#assign:param_line_3d[1].line_color {trail}
first and second coordinates

## <module>#assign:param_line_3d[2].line_color {trail}
all coordinates
