---
style: numpy
---

## <module> {doc}

Defines classes for path effects. The path effects are supported in
:class:`~matplotlib.text.Text`, :class:`~matplotlib.lines.Line2D`
and :class:`~matplotlib.patches.Patch`.


## AbstractPathEffect {doc}

    A base class for path effects.

    Subclasses should override the ``draw_path`` method to add effect
    functionality.

    

## AbstractPathEffect.__init__ {doc}

        Parameters
        ----------
        offset : pair of floats
            The offset to apply to the path, measured in points.
        

## AbstractPathEffect._offset_transform {doc}
Apply the offset to the given transform.

## AbstractPathEffect._update_gc {doc}

        Update the given GraphicsCollection with the given
        dictionary of properties. The keys in the dictionary are used to
        identify the appropriate set_ method on the gc.

        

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
        renderer : :class:`matplotlib.backend_bases.RendererBase` instance

        

## PathEffectRenderer.new_gc#return {lead}
docstring inherited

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

## PathEffectRenderer.points_to_pixels#return {lead}
docstring inherited

## PathEffectRenderer._draw_text_as_path#assign:path, transform {lead}
Implements the naive text drawing as is found in RendererBase.

## Normal {doc}

    The "identity" PathEffect.

    The Normal PathEffect's sole purpose is to draw the original artist with
    no special path effect.
    

## Stroke {doc}
A line based PathEffect which re-draws a stroke.

## Stroke.__init__ {doc}

        The path will be stroked with its gc updated with the given
        keyword arguments, i.e., the keyword arguments should be valid
        gc parameter values.
        

## Stroke.draw_path {doc}

        draw the path with updated gc.
        

## Stroke.draw_path#param:self {post}
Do not modify the input! Use copy instead.

## withStroke {doc}

    Adds a simple :class:`Stroke` and then draws the
    original Artist to avoid needing to call :class:`Normal`.

    

## SimplePatchShadow {doc}
A simple shadow via a filled patch.

## SimplePatchShadow.__init__ {doc}

        Parameters
        ----------
        offset : pair of floats
            The offset of the shadow in points.
        shadow_rgbFace : color
            The shadow color.
        alpha : float
            The alpha transparency of the created shadow patch.
            Default is 0.3.
            http://matplotlib.1069221.n5.nabble.com/path-effects-question-td27630.html
        rho : float
            A scale factor to apply to the rgbFace color if `shadow_rgbFace`
            is not specified. Default is 0.3.
        **kwargs
            Extra keywords are stored and passed through to
            :meth:`AbstractPathEffect._update_gc`.

        

## SimplePatchShadow._gc {lead}
: The dictionary of keywords to update the graphics collection with.

## SimplePatchShadow.draw_path {doc}

        Overrides the standard draw_path to add the shadow offset and
        necessary color changes for the shadow.

        

## SimplePatchShadow.draw_path#assign:affine0 {lead}
IMPORTANT: Do not modify the input - we copy everything instead.

## SimplePatchShadow.draw_path#if:self._shadow_rgbFace is None/assign:shadow_rgbFace {lead}
Scale the colors by a factor to improve the shadow effect.

## withSimplePatchShadow {doc}

    Adds a simple :class:`SimplePatchShadow` and then draws the
    original Artist to avoid needing to call :class:`Normal`.

    

## SimpleLineShadow {doc}
A simple shadow via a line.

## SimpleLineShadow.__init__ {doc}

        Parameters
        ----------
        offset : pair of floats
            The offset to apply to the path, in points.
        shadow_color : color
            The shadow color. Default is black.
            A value of ``None`` takes the original artist's color
            with a scale factor of `rho`.
        alpha : float
            The alpha transparency of the created shadow patch.
            Default is 0.3.
        rho : float
            A scale factor to apply to the rgbFace color if `shadow_rgbFace`
            is ``None``. Default is 0.3.
        **kwargs
            Extra keywords are stored and passed through to
            :meth:`AbstractPathEffect._update_gc`.
        

## SimpleLineShadow._gc {lead}
: The dictionary of keywords to update the graphics collection with.

## SimpleLineShadow.draw_path {doc}

        Overrides the standard draw_path to add the shadow offset and
        necessary color changes for the shadow.

        

## SimpleLineShadow.draw_path#assign:affine0 {lead}
IMPORTANT: Do not modify the input - we copy everything instead.

## SimpleLineShadow.draw_path#if:self._shadow_color is None/assign:shadow_rgbFace {lead}
Scale the colors by a factor to improve the shadow effect.

## PathPatchEffect {doc}

    Draws a :class:`~matplotlib.patches.PathPatch` instance whose Path
    comes from the original PathEffect artist.

    

## PathPatchEffect.__init__ {doc}

        Parameters
        ----------
        offset : pair of floats
            The offset to apply to the path, in points.
        **kwargs
            All keyword arguments are passed through to the
            :class:`~matplotlib.patches.PathPatch` constructor. The
            properties which cannot be overridden are "path", "clip_box"
            "transform" and "clip_path".
        
