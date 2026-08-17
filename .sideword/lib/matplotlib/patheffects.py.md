---
style: numpy
---

## <module> {doc}

Defines classes for path effects. The path effects are supported in `.Text`,
`.Line2D` and `.Patch`.

.. seealso::
   :doc:`/tutorials/advanced/patheffects_guide`


## AbstractPathEffect {doc}

    A base class for path effects.

    Subclasses should override the ``draw_path`` method to add effect
    functionality.
    

## AbstractPathEffect.__init__ {doc}

        Parameters
        ----------
        offset : (float, float), default: (0, 0)
            The (x, y) offset to apply to the path, measured in points.
        

## AbstractPathEffect._offset_transform {doc}
Apply the offset to the given transform.

## AbstractPathEffect._update_gc {doc}

        Update the given GraphicsContext with the given dict of properties.

        The keys in the dictionary are used to identify the appropriate
        ``set_`` method on the *gc*.
        

## AbstractPathEffect.draw_path {doc}

        Derived should override this method. The arguments are the same
        as :meth:`matplotlib.backend_bases.RendererBase.draw_path`
        except the first argument is a renderer.
        

## AbstractPathEffect.draw_path#if:isinstance(renderer, PathEffectRenderer) {lead}
Get the real renderer, not a PathEffectRenderer.

## PathEffectRenderer {doc}

    Implements a Renderer which contains another renderer.

    This proxy then intercepts draw calls, calling the appropriate
    :class:`AbstractPathEffect` draw method.

    .. note::
        Not all methods have been overridden on this RendererBase subclass.
        It may be necessary to add further methods to extend the PathEffects
        capabilities further.
    

## PathEffectRenderer.__init__ {doc}

        Parameters
        ----------
        path_effects : iterable of :class:`AbstractPathEffect`
            The path effects which this renderer represents.
        renderer : `matplotlib.backend_bases.RendererBase` subclass

        

## PathEffectRenderer.draw_markers#if:len(self._path_effects) == 1 {lead}
We do a little shimmy so that all markers are drawn for each path
effect in turn. Essentially, we induce recursion (depth 1) which is
terminated once we have just a single path effect to work with.

## PathEffectRenderer.draw_markers#if:len(self._path_effects) == 1/return {lead}
Call the base path effect function - this uses the unoptimised
approach of calling "draw_path" multiple times.

## PathEffectRenderer.draw_markers#for:path_effect in self._path_effects/call:renderer.draw_markers {lead}
Recursively call this method, only next time we will only have
one path effect.

## PathEffectRenderer.draw_path_collection#if:len(self._path_effects) == 1 {lead}
We do a little shimmy so that all paths are drawn for each path
effect in turn. Essentially, we induce recursion (depth 1) which is
terminated once we have just a single path effect to work with.

## PathEffectRenderer.draw_path_collection#if:len(self._path_effects) == 1/return {lead}
Call the base path effect function - this uses the unoptimised
approach of calling "draw_path" multiple times.

## PathEffectRenderer.draw_path_collection#for:path_effect in self._path_effects/call:renderer.draw_path_collection {lead}
Recursively call this method, only next time we will only have
one path effect.

## PathEffectRenderer._draw_text_as_path#assign:path, transform {lead}
Implements the naive text drawing as is found in RendererBase.

## Normal {doc}

    The "identity" PathEffect.

    The Normal PathEffect's sole purpose is to draw the original artist with
    no special path effect.
    

## _subclass_with_normal {doc}

    Create a PathEffect class combining *effect_class* and a normal draw.
    

## _subclass_with_normal#assign:withEffect.draw_path.__doc__ {lead}
Docstring inheritance doesn't work for locally-defined subclasses.

## Stroke {doc}
A line based PathEffect which re-draws a stroke.

## Stroke.__init__ {doc}

        The path will be stroked with its gc updated with the given
        keyword arguments, i.e., the keyword arguments should be valid
        gc parameter values.
        

## Stroke.draw_path {doc}
Draw the path with updated gc.

## Stroke.draw_path#assign:gc0~1 {trail}
Don't modify gc, but a copy!

## SimplePatchShadow {doc}
A simple shadow via a filled patch.

## SimplePatchShadow.__init__ {doc}

        Parameters
        ----------
        offset : (float, float), default: (2, -2)
            The (x, y) offset of the shadow in points.
        shadow_rgbFace : color
            The shadow color.
        alpha : float, default: 0.3
            The alpha transparency of the created shadow patch.
            http://matplotlib.1069221.n5.nabble.com/path-effects-question-td27630.html
        rho : float, default: 0.3
            A scale factor to apply to the rgbFace color if *shadow_rgbFace*
            is not specified.
        **kwargs
            Extra keywords are stored and passed through to
            :meth:`AbstractPathEffect._update_gc`.

        

## SimplePatchShadow._gc {lead}
: The dictionary of keywords to update the graphics collection with.

## SimplePatchShadow.draw_path {doc}

        Overrides the standard draw_path to add the shadow offset and
        necessary color changes for the shadow.
        

## SimplePatchShadow.draw_path#assign:gc0~1 {trail}
Don't modify gc, but a copy!

## SimplePatchShadow.draw_path#if:self._shadow_rgbFace is None/assign:shadow_rgbFace {lead}
Scale the colors by a factor to improve the shadow effect.

## SimpleLineShadow {doc}
A simple shadow via a line.

## SimpleLineShadow.__init__ {doc}

        Parameters
        ----------
        offset : (float, float), default: (2, -2)
            The (x, y) offset to apply to the path, in points.
        shadow_color : color, default: 'black'
            The shadow color.
            A value of ``None`` takes the original artist's color
            with a scale factor of *rho*.
        alpha : float, default: 0.3
            The alpha transparency of the created shadow patch.
        rho : float, default: 0.3
            A scale factor to apply to the rgbFace color if *shadow_color*
            is ``None``.
        **kwargs
            Extra keywords are stored and passed through to
            :meth:`AbstractPathEffect._update_gc`.
        

## SimpleLineShadow._gc {lead}
: The dictionary of keywords to update the graphics collection with.

## SimpleLineShadow.draw_path {doc}

        Overrides the standard draw_path to add the shadow offset and
        necessary color changes for the shadow.
        

## SimpleLineShadow.draw_path#assign:gc0~1 {trail}
Don't modify gc, but a copy!

## SimpleLineShadow.draw_path#if:self._shadow_color is None/assign:shadow_rgbFace {lead}
Scale the colors by a factor to improve the shadow effect.

## PathPatchEffect {doc}

    Draws a `.PathPatch` instance whose Path comes from the original
    PathEffect artist.
    

## PathPatchEffect.__init__ {doc}

        Parameters
        ----------
        offset : (float, float), default: (0, 0)
            The (x, y) offset to apply to the path, in points.
        **kwargs
            All keyword arguments are passed through to the
            :class:`~matplotlib.patches.PathPatch` constructor. The
            properties which cannot be overridden are "path", "clip_box"
            "transform" and "clip_path".
        

## TickedStroke {doc}

    A line-based PathEffect which draws a path with a ticked style.

    This line style is frequently used to represent constraints in
    optimization.  The ticks may be used to indicate that one side
    of the line is invalid or to represent a closed boundary of a
    domain (i.e. a wall or the edge of a pipe).

    The spacing, length, and angle of ticks can be controlled.

    This line style is sometimes referred to as a hatched line.

    See also the :doc:`contour demo example
    </gallery/lines_bars_and_markers/lines_with_ticks_demo>`.

    See also the :doc:`contours in optimization example
    </gallery/images_contours_and_fields/contours_in_optimization_demo>`.
    

## TickedStroke.__init__ {doc}

        Parameters
        ----------
        offset : (float, float), default: (0, 0)
            The (x, y) offset to apply to the path, in points.
        spacing : float, default: 10.0
            The spacing between ticks in points.
        angle : float, default: 45.0
            The angle between the path and the tick in degrees.  The angle
            is measured as if you were an ant walking along the curve, with
            zero degrees pointing directly ahead, 90 to your left, -90
            to your right, and 180 behind you.
        length : float, default: 1.414
            The length of the tick relative to spacing.
            Recommended length = 1.414 (sqrt(2)) when angle=45, length=1.0
            when angle=90 and length=2.0 when angle=60.
        **kwargs
            Extra keywords are stored and passed through to
            :meth:`AbstractPathEffect._update_gc`.

        Examples
        --------
        See :doc:`/gallery/misc/tickedstroke_demo`.
        

## TickedStroke.draw_path {doc}
Draw the path with updated gc.

## TickedStroke.draw_path#assign:gc0~1 {lead}
Do not modify the input! Use copy instead.

## TickedStroke.draw_path#assign:spacing_px {lead}
Convert spacing parameter to pixels.

## TickedStroke.draw_path#assign:transpath {lead}
Transform before evaluation because to_polygons works at resolution
of one -- assuming it is working in pixel space.

## TickedStroke.draw_path#assign:polys {lead}
Evaluate path to straight line segments that can be used to
construct line ticks.

## TickedStroke.draw_path#for:p in polys/if:x.size < 2 {lead}
Can not interpolate points or draw line if only one point in
polyline.

## TickedStroke.draw_path#for:p in polys/assign:ds {lead}
Find distance between points on the line

## TickedStroke.draw_path#for:p in polys/assign:s {lead}
Build parametric coordinate along curve

## TickedStroke.draw_path#for:p in polys/assign:s_tick {lead}
Pick parameter values for ticks.

## TickedStroke.draw_path#for:p in polys/assign:x_tick {lead}
Find points along the parameterized curve

## TickedStroke.draw_path#for:p in polys/assign:delta_s {lead}
Find unit vectors in local direction of curve

## TickedStroke.draw_path#for:p in polys/assign:n {lead}
Normalize slope into unit slope vector.

## TickedStroke.draw_path#for:p in polys/assign:dxy {lead}
Rotate and scale unit vector into tick vector

## TickedStroke.draw_path#for:p in polys/assign:x_end {lead}
Build tick endpoints

## TickedStroke.draw_path#for:p in polys/assign:xyt {lead}
Interleave ticks to form Path vertices

## TickedStroke.draw_path#for:p in polys/assign:codes {lead}
Build up vector of Path codes

## TickedStroke.draw_path#for:p in polys/assign:h {lead}
Construct and draw resulting path

## TickedStroke.draw_path#for:p in polys/call:renderer.draw_path {lead}
Transform back to data space during render
