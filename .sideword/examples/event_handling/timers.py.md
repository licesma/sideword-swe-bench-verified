---
style: plain
---

## <module> {doc}

======
Timers
======

Simple example of using general timer objects. This is used to update
the time placed in the title of the figure.


## timer {lead}
Create a new timer object. Set the interval to 100 milliseconds
(1000 is default) and tell the timer what function should be called.

## <module>#call:plt.show {lead}
Or could start the timer on first figure draw
def start_timer(evt):
   timer.start()
   fig.canvas.mpl_disconnect(drawid)
drawid = fig.canvas.mpl_connect('draw_event', start_timer)
