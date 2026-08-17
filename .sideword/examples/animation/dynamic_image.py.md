---
style: plain
---

## <module> {doc}

=================================================
Animated image using a precomputed list of images
=================================================



## ims {lead}
ims is a list of lists, each row is a list of artists to draw in the
current frame; here we are just animating one artist, the image, in
each frame

## <module>#call:plt.show {lead}
To save the animation, use e.g.

ani.save("movie.mp4")

or

from matplotlib.animation import FFMpegWriter
writer = FFMpegWriter(fps=15, metadata=dict(artist='Me'), bitrate=1800)
ani.save("movie.mp4", writer=writer)
