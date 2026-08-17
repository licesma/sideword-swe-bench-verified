
import numpy as np
import matplotlib.pyplot as plt

t = np.arange(-1, 2, .01)
s = np.sin(2 * np.pi * t)

fig, ax = plt.subplots()

ax.plot(t, s)
ax.axhline(linewidth=8, color='#d62728')
ax.axhline(y=1)
ax.axvline(x=1)
ax.axvline(x=0, ymin=0.75, linewidth=8, color='#1f77b4')
ax.axhline(y=.5, xmin=0.25, xmax=0.75)
ax.axline((0, 0), (1, 1), color='k')
ax.axhspan(0.25, 0.75, facecolor='0.5')
ax.axvspan(1.25, 1.55, facecolor='#2ca02c')

plt.show()
