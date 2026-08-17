
import numpy as np

from matplotlib.backends.backend_agg import FigureCanvasAgg
import matplotlib.pyplot as plt

plt.plot([1, 2, 3])

canvas = plt.get_current_fig_manager().canvas

agg = canvas.switch_backends(FigureCanvasAgg)
agg.draw()
s, (width, height) = agg.print_to_buffer()

X = np.frombuffer(s, np.uint8).reshape((height, width, 4))

from PIL import Image
im = Image.frombytes("RGBA", (width, height), s)

