import matplotlib.pyplot as plt
import numpy as np

np.random.seed(19680801)

fig, ax = plt.subplots()

image = np.random.uniform(size=(10, 10))
ax.imshow(image, cmap=plt.cm.gray)
ax.set_title('dropped spines')

ax.spines[['left', 'bottom']].set_position(('outward', 10))
ax.spines[['top', 'right']].set_visible(False)

plt.show()
