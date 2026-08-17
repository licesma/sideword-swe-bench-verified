---
style: plain
---

## <module> {doc}

============
Oscilloscope
============

Emulates an oscilloscope.


## Scope.update#if:lastt > self.tdata[0] + self.maxt {trail}
reset the arrays

## emitter {doc}
return a random value with probability p, else 0

## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility

## ani {lead}
pass a generator in "emitter" to produce data for the update func
