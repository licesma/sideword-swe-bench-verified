---
style: plain
---

## <module> {doc}

==================
Animated line plot
==================



## init {trail}
only required for blitting to give a clean slate.

## animate#call:line.set_ydata/arg:np.sin(x + i / 100)/arg:x + i / 100 {trail}
update the data.

## <module>#call:plt.show {lead}
To save the animation, use e.g.

ani.save("movie.mp4")

or

from matplotlib.animation import FFMpegWriter
writer = FFMpegWriter(fps=15, metadata=dict(artist='Me'), bitrate=1800)
ani.save("movie.mp4", writer=writer)
