class PlotObject:
    visible = True

    def _draw(self):
        if self.visible:
            self.draw()

    def draw(self):
        pass
