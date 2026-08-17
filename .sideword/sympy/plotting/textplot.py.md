---
style: plain
---

## textplot {doc}

    Print a crude ASCII art plot of the SymPy expression 'expr' (which
    should contain a single symbol, e.g. x or something else) over the
    interval [a, b].

    Examples
    ========

    textplot(sin(t)*t, 0, 15)
    

## textplot#assign:y {lead}
Calculate function values

## textplot#assign:ma {lead}
Normalize height to screen space

## textplot#for:h in range(H - 1, -1, -1)/if:h == H - 1 {lead}
Print y values

## textplot#assign:bottom~1 {lead}
Print x values
