---
style: plain
---

## <module> {doc}

==================
Path effects guide
==================

Defining paths that objects follow on a canvas.

.. py:module:: matplotlib.patheffects


Matplotlib's :mod:`~matplotlib.patheffects` module provides functionality to
apply a multiple draw stage to any Artist which can be rendered via a
:class:`~matplotlib.path.Path`.

Artists which can have a path effect applied to them include :class:`~matplotlib.patches.Patch`,
:class:`~matplotlib.lines.Line2D`, :class:`~matplotlib.collections.Collection` and even
:class:`~matplotlib.text.Text`. Each artist's path effects can be controlled via the
``set_path_effects`` method (:class:`~matplotlib.artist.Artist.set_path_effects`), which takes
an iterable of :class:`AbstractPathEffect` instances.

The simplest path effect is the :class:`Normal` effect, which simply
draws the artist without any effect:


## <module>#import:matplotlib.patheffects~2 {lead}
\##############################################################################
Whilst the plot doesn't look any different to what you would expect without any path
effects, the drawing of the text now been changed to use the path effects
framework, opening up the possibilities for more interesting examples.

Adding a shadow
---------------

A far more interesting path effect than :class:`Normal` is the
drop-shadow, which we can apply to any of our path based artists. The classes
:class:`SimplePatchShadow` and
:class:`SimpleLineShadow` do precisely this by drawing either a filled
patch or a line patch below the original artist:

## <module>#assign:fig~2 {lead}
\##############################################################################
Notice the two approaches to setting the path effects in this example. The
first uses the ``with*`` classes to include the desired functionality automatically
followed with the "normal" effect, whereas the latter explicitly defines the two path
effects to draw.

Making an artist stand out
--------------------------

One nice way of making artists visually stand out is to draw an outline in a bold
color below the actual artist. The :class:`Stroke` path effect
makes this a relatively simple task:

## <module>#assign:fig~3 {lead}
\##############################################################################
It is important to note that this effect only works because we have drawn the text
path twice; once with a thick black line, and then once with the original text
path on top.

You may have noticed that the keywords to :class:`Stroke` and
:class:`SimplePatchShadow` and :class:`SimpleLineShadow` are not the usual Artist
keywords (such as ``facecolor`` and ``edgecolor`` etc.). This is because with these
path effects we are operating at lower level of matplotlib. In fact, the keywords
which are accepted are those for a :class:`matplotlib.backend_bases.GraphicsContextBase`
instance, which have been designed for making it easy to create new backends - and not
for its user interface.


Greater control of the path effect artist
-----------------------------------------

As already mentioned, some of the path effects operate at a lower level than most users
will be used to, meaning that setting keywords such as ``facecolor`` and ``edgecolor``
raise an AttributeError. Luckily there is a generic :class:`PathPatchEffect` path effect
which creates a :class:`~matplotlib.patches.PathPatch` class with the original path.
The keywords to this effect are identical to those of :class:`~matplotlib.patches.PathPatch`:

## <module> {post}
\##############################################################################
..
    Headings for future consideration:

    Implementing a custom path effect
    ---------------------------------

    What is going on under the hood
    --------------------------------
