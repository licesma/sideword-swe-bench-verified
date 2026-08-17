import matplotlib.pyplot as plt
import numpy as np


def samplemat(dims):
    aa = np.zeros(dims)
    for i in range(min(dims)):
        aa[i, i] = i
    return aa


plt.matshow(samplemat((15, 15)))

plt.show()


import matplotlib
matplotlib.axes.Axes.matshow
matplotlib.pyplot.matshow
