---
style: plain
---

## <module> {doc}

==================
Animated line plot
==================



## animate#call:line.set_ydata/arg:np.sin(x + i / 50)/arg:x + i / 50 {trail}
update the data.

## <module>#call:plt.show {lead}
To save the animation, use e.g.

ani.save("movie.mp4")

or

writer = animation.FFMpegWriter(
    fps=15, metadata=dict(artist='Me'), bitrate=1800)
ani.save("movie.mp4", writer=writer)
