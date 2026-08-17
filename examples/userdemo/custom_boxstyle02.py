from matplotlib.path import Path
from matplotlib.patches import BoxStyle
import matplotlib.pyplot as plt


class MyStyle(BoxStyle._Base):

    def __init__(self, pad=0.3):

        self.pad = pad
        super().__init__()

    def transmute(self, x0, y0, width, height, mutation_size):

        pad = mutation_size * self.pad

        width, height = width + 2.*pad, \
                        height + 2.*pad,

        x0, y0 = x0-pad, y0-pad,
        x1, y1 = x0+width, y0 + height

        cp = [(x0, y0),
              (x1, y0), (x1, y1), (x0, y1),
              (x0-pad, (y0+y1)/2.), (x0, y0),
              (x0, y0)]

        com = [Path.MOVETO,
               Path.LINETO, Path.LINETO, Path.LINETO,
               Path.LINETO, Path.LINETO,
               Path.CLOSEPOLY]

        path = Path(cp, com)

        return path


BoxStyle._style_list["angled"] = MyStyle

fig, ax = plt.subplots(figsize=(3, 3))
ax.text(0.5, 0.5, "Test", size=30, va="center", ha="center", rotation=30,
        bbox=dict(boxstyle="angled,pad=0.5", alpha=0.2))

del BoxStyle._style_list["angled"]

plt.show()
