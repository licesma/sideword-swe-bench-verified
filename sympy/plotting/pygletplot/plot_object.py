from __future__ import print_function, division

class PlotObject(object):
    visible = True

    def _draw(self):
        if self.visible:
            self.draw()

    def draw(self):
        pass
