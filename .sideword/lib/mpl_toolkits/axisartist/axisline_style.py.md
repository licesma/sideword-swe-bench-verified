---
style: numpy
---

## <module> {doc}

Provides classes to style the axis lines.


## _FancyAxislineStyle.SimpleArrow {doc}
The artist class that will be returned for SimpleArrow style.

## _FancyAxislineStyle.SimpleArrow._extend_path {doc}

            Extend the path to make a room for drawing arrow.
            

## _FancyAxislineStyle.SimpleArrow.draw {doc}

            Draw the axis line.
             1) Transform the path to the display coordinate.
             2) Extend the path to make a room for arrow.
             3) Update the path of the FancyArrowPatch.
             4) Draw.
            

## _FancyAxislineStyle.SimpleArrow.draw#assign:mutation_size {trail}
line_mutation_scale()

## _FancyAxislineStyle.SimpleArrow.get_window_extent#assign:mutation_size {trail}
line_mutation_scale()

## _FancyAxislineStyle.FilledArrow {doc}
The artist class that will be returned for FilledArrow style.

## AxislineStyle {doc}

    A container class which defines style classes for AxisArtists.

    An instance of any axisline style class is a callable object,
    whose call signature is ::

       __call__(self, axis_artist, path, transform)

    When called, this should return an `.Artist` with the following methods::

      def set_path(self, path):
          # set the path for axisline.

      def set_line_mutation_scale(self, scale):
          # set the scale

      def draw(self, renderer):
          # draw
    

## AxislineStyle._Base.__init__ {lead}
The derived classes are required to be able to be initialized
w/o arguments, i.e., all its argument (except self) must have
the default values.

## AxislineStyle._Base.__init__ {doc}

            initialization.
            

## AxislineStyle._Base.__call__ {doc}

            Given the AxisArtist instance, and transform for the path (set_path
            method), return the Matplotlib artist for drawing the axis line.
            

## AxislineStyle.SimpleArrow {doc}

        A simple arrow.
        

## AxislineStyle.SimpleArrow.__init__ {doc}

            Parameters
            ----------
            size : float
                Size of the arrow as a fraction of the ticklabel size.
            

## AxislineStyle.FilledArrow {doc}

        An arrow with a filled head.
        

## AxislineStyle.FilledArrow.__init__ {doc}

            Parameters
            ----------
            size : float
                Size of the arrow as a fraction of the ticklabel size.
            facecolor : color, default: :rc:`axes.edgecolor`
                Fill color.

                .. versionadded:: 3.7
            
