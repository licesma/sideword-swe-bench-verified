
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
import numpy as np

fig = Figure(figsize=(5, 4), dpi=100)
canvas = FigureCanvasAgg(fig)

ax = fig.add_subplot(111)
ax.plot([1, 2, 3])

fig.savefig("test.png")

canvas.draw()
s, (width, height) = canvas.print_to_buffer()

X = np.frombuffer(s, np.uint8).reshape((height, width, 4))

from PIL import Image
im = Image.frombytes("RGBA", (width, height), s)



import matplotlib
matplotlib.backends.backend_agg.FigureCanvasAgg
matplotlib.figure.Figure
matplotlib.figure.Figure.add_subplot
matplotlib.figure.Figure.savefig
matplotlib.axes.Axes.plot
