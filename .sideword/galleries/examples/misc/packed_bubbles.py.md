---
style: numpy
---

## <module> {doc}

===================
Packed-bubble chart
===================

Create a packed-bubble chart to represent scalar data.
The presented algorithm tries to move all bubbles as close to the center of
mass as possible while avoiding some collisions by moving around colliding
objects. In this example we plot the market share of different desktop
browsers.
(source: https://gs.statcounter.com/browser-market-share/desktop/worldwidev)


## BubbleChart.__init__ {doc}

        Setup for bubble collapse.

        Parameters
        ----------
        area : array-like
            Area of the bubbles.
        bubble_spacing : float, default: 0
            Minimal spacing between bubbles after collapsing.

        Notes
        -----
        If "area" is sorted, the results might look weird.
        

## BubbleChart.__init__#assign:length {lead}
calculate initial grid layout for bubbles

## BubbleChart.collapse {doc}

        Move bubbles to the center of mass.

        Parameters
        ----------
        n_iterations : int, default: 50
            Number of moves to perform.
        

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/assign:dir_vec~1 {lead}
try to move directly towards the center of mass
direction vector from bubble to the center of mass

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/assign:dir_vec~2 {lead}
shorten direction vector to have length of 1

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/assign:new_point {lead}
calculate new bubble position

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/if:not self.check_collisions(new_bubble, rest_bub) {lead}
check whether new bubble collides with other bubbles

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/if:not self.check_collisions(new_bubble, rest_bub)/else/for:colliding in self.collides_with(new_bubble, rest_bub) {lead}
try to move around a bubble that you collide with
find colliding bubble

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/if:not self.check_collisions(new_bubble, rest_bub)/else/for:colliding in self.collides_with(new_bubble, rest_bub)/assign:dir_vec~1 {lead}
calculate direction vector

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/if:not self.check_collisions(new_bubble, rest_bub)/else/for:colliding in self.collides_with(new_bubble, rest_bub)/assign:orth {lead}
calculate orthogonal vector

## BubbleChart.collapse#for:_i in range(n_iterations)/for:i in range(len(self.bubbles))/if:not self.check_collisions(new_bubble, rest_bub)/else/for:colliding in self.collides_with(new_bubble, rest_bub)/assign:new_point1 {lead}
test which direction to go

## BubbleChart.plot {doc}

        Draw the bubble plot.

        Parameters
        ----------
        ax : matplotlib.axes.Axes
        labels : list
            Labels of the bubbles.
        colors : list
            Colors of the bubbles.
        
