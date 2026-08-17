
import matplotlib.pyplot as plt
import matplotlib.cbook as cbook

fname = cbook.get_sample_data('msft.csv', asfileobj=False)
fname2 = cbook.get_sample_data('data_x_x2_x3.csv', asfileobj=False)

plt.plotfile(fname, (0, 5, 6))

plt.plotfile(fname, ('date', 'volume', 'adj_close'))

plt.plotfile(fname, ('date', 'volume', 'adj_close'),
             plotfuncs={'volume': 'semilogy'})

plt.plotfile(fname, (0, 5, 6), plotfuncs={5: 'semilogy'})

plt.plotfile(fname, ('date', 'open', 'high', 'low', 'close'), subplots=False)

plt.plotfile(fname2, cols=(0, 1, 2), delimiter=' ',
             names=['$x$', '$f(x)=x^2$', '$f(x)=x^3$'])

plt.plotfile(fname2, cols=(0, 1), delimiter=' ')
plt.plotfile(fname2, cols=(0, 2), newfig=False,
             delimiter=' ')
plt.xlabel(r'$x$')
plt.ylabel(r'$f(x) = x^2, x^3$')

plt.plotfile(fname, (0, 5, 6), plotfuncs={5: 'bar'})

plt.show()
