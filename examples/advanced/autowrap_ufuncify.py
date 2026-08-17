#!/usr/bin/env python

import sys

from sympy.external import import_module

np = import_module('numpy')
if not np:
    sys.exit("Cannot import numpy. Exiting.")
plt = import_module('matplotlib.pyplot')
if not plt:
    sys.exit("Cannot import matplotlib.pyplot. Exiting.")

import mpmath
from sympy.utilities.autowrap import ufuncify
from sympy.utilities.lambdify import implemented_function
from sympy import symbols, legendre, pprint


def main():

    print(__doc__)

    x = symbols('x')

    grid = np.linspace(-1, 1, 1000)

    mpmath.mp.dps = 20

    print("Compiling legendre ufuncs and checking results:")

    for n in range(6):

        expr = legendre(n, x)
        print("The polynomial of degree %i is" % n)
        pprint(expr)

        binary_poly = ufuncify(x, expr)

        polyvector = binary_poly(grid)

        maxdiff = 0
        for j in range(len(grid)):
            precise_val = mpmath.legendre(n, grid[j])
            diff = abs(polyvector[j] - precise_val)
            if diff > maxdiff:
                maxdiff = diff
        print("The largest error in applied ufunc was %e" % maxdiff)
        assert maxdiff < 1e-14

        plot1 = plt.pyplot.plot(grid, polyvector, hold=True)


    print("Here's a plot with values calculated by the wrapped binary functions")
    plt.pyplot.show()

if __name__ == '__main__':
    main()
