
import numpy as np
import matplotlib.pyplot as plt


class DataDisplayDownsampler(object):
    def __init__(self, xdata, ydata):
        self.origYData = ydata
        self.origXData = xdata
        self.max_points = 50
        self.delta = xdata[-1] - xdata[0]

    def downsample(self, xstart, xend):
        mask = (self.origXData > xstart) & (self.origXData < xend)
        mask = np.convolve([1, 1], mask, mode='same').astype(bool)
        ratio = max(np.sum(mask) // self.max_points, 1)

        xdata = self.origXData[mask]
        ydata = self.origYData[mask]

        xdata = xdata[::ratio]
        ydata = ydata[::ratio]

        print("using {} of {} visible points".format(
            len(ydata), np.sum(mask)))

        return xdata, ydata

    def update(self, ax):
        lims = ax.viewLim
        if np.abs(lims.width - self.delta) > 1e-8:
            self.delta = lims.width
            xstart, xend = lims.intervalx
            self.line.set_data(*self.downsample(xstart, xend))
            ax.figure.canvas.draw_idle()


xdata = np.linspace(16, 365, (365-16)*4)
ydata = np.sin(2*np.pi*xdata/153) + np.cos(2*np.pi*xdata/127)

d = DataDisplayDownsampler(xdata, ydata)

fig, ax = plt.subplots()

d.line, = ax.plot(xdata, ydata, 'o-')
ax.set_autoscale_on(False)

ax.callbacks.connect('xlim_changed', d.update)
ax.set_xlim(16, 365)
plt.show()
