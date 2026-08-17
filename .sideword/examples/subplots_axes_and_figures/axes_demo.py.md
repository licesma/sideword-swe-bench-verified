---
style: plain
---

## <module> {doc}

=========
Axes Demo
=========

Example use of ``plt.axes`` to create inset axes within the main plot axes.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## dt {lead}
create some data to use for the plot

## r#arg:-t[:1000] / 0.05 {trail}
impulse response

## s {trail}
colored noise

## <module>#call:plt.plot~1 {lead}
the main axes is subplot(111) by default

## a {lead}
this is an inset axes over the main axes

## <module>#assign:a~2 {lead}
this is another inset axes over the main axes
