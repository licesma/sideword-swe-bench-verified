---
style: plain
---

## <module> {doc}

.. warning::
   Since heavily importing into the global namespace may result in unexpected
   behavior, the use of pylab is strongly discouraged. Use `matplotlib.pyplot`
   instead.

`pylab` is a module that includes `matplotlib.pyplot`, `numpy`, `numpy.fft`,
`numpy.linalg`, `numpy.random`, and some additional functions, all within
a single namespace. Its original purpose was to mimic a MATLAB-like way
of working by importing all functions into the global namespace. This is
considered bad style nowadays.


## <module>#import:matplotlib.mlab {lead~1}
bring all the symbols in so folks can import them from
pylab in one fell swoop

## <module>#import:matplotlib.mlab {lead~2}
\# We are still importing too many things from mlab; more cleanup is needed.

## <module>#import:datetime {lead}
don't let numpy's datetime hide stdlib

## bytes {lead}
This is needed, or bytes will be numpy.random.bytes from
"from numpy.random import *" above
