
import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0.1, 4, 0.1)
y = np.exp(-x)

yerr = 0.1 + 0.1 * np.sqrt(x)


fig, axs = plt.subplots(nrows=1, ncols=2, sharex=True)
ax = axs[0]
ax.errorbar(x, y, yerr=yerr)
ax.set_title('all errorbars')

ax = axs[1]
ax.errorbar(x, y, yerr=yerr, errorevery=5)
ax.set_title('only every 5th errorbar')


fig.suptitle('Errorbar subsampling for better appearance')

plt.show()
