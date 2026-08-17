---
style: plain
---

## <module> {doc}

============
Oscilloscope
============

Emulates an oscilloscope.

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## Scope.update#if:lastt >= self.tdata[0] + self.maxt {trail}
reset the arrays

## Scope.update#assign:t {lead}
This slightly more complex calculation avoids floating-point issues
from just repeatedly adding `self.dt` to the previous value.

## emitter {doc}
Return a random value in [0, 1) with probability p, else 0.

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## ani {lead}
pass a generator in "emitter" to produce data for the update func
