---
style: plain
---

## <module> {doc}

A Cairo backend for Matplotlib
==============================
:Author: Steve Chaplin and others

This backend depends on cairocffi or pycairo.


## <module>#try/if:cairo.version_info < (1, 11, 0)/raise:ImportError {lead}
Introduced create_for_data for Py3.

## _to_context~1 {lead}
Convert a pycairo context to a cairocffi one.

## _to_context~2 {lead}
Pass-through a pycairo context.

## _cairo_font_args_from_font_prop {doc}

    Convert a `.FontProperties` or a `.FontEntry` to arguments that can be
    passed to `.Context.select_font_face`.
    

## _f_weights {lead}
Mappings used for deprecated properties in RendererCairo, see below.

## RendererCairo.set_context#if:hasattr(surface, "get_width") and hasattr(surface, "get_height")/elif:hasattr(surface, "get_extents") {trail}
GTK4 RecordingSurface.

## RendererCairo.set_context#if:hasattr(surface, "get_width") and hasattr(surface, "get_height")/else {trail}
vector surfaces.

## RendererCairo.draw_path#assign:ctx {lead}
docstring inherited

## RendererCairo.draw_path#assign:clip {lead}
Clip the path to the actual rendering extents if it isn't filled.

## RendererCairo.draw_markers#param:rgbFace {post}
docstring inherited

## RendererCairo.draw_markers#call:_append_path {lead}
Create the path for the marker; it needs to be flipped here already!

## RendererCairo.draw_markers#assign:x1, y1, x2, y2 {lead}
Figure out whether the path has a fill

## RendererCairo.draw_markers#if:x1 == 0 and y1 == 0 and x2 == 0 and y2 == 0/assign:rgbFace {lead}
No fill, just unset this (so we don't try to fill it later on)

## RendererCairo.draw_markers#for:i, (vertices, codes) in enumerate( path.iter_segments(transform, simplify=False))/if:len(vertices)/call:ctx.translate {lead}
Translate and apply path

## RendererCairo.draw_markers#for:i, (vertices, codes) in enumerate( path.iter_segments(transform, simplify=False))/if:len(vertices)/if:filled or i % 1000 == 0 {lead}
Slower code path if there is a fill; we need to draw
the fill and stroke for each marker at the same time.
Also flush out the drawing every once in a while to
prevent the paths from getting way too long.

## RendererCairo.draw_markers#if:not filled {lead}
Fast path, if there is no fill, draw everything in one step

## RendererCairo.draw_text#param:self {post}
docstring inherited

## RendererCairo.draw_text#if:ismath {lead}
Note: (x, y) are device/display coords, not user-coords, unlike other
draw_* methods

## RendererCairo.get_canvas_width_height#return {lead}
docstring inherited

## RendererCairo.get_text_width_height_descent#param:self {post}
docstring inherited

## RendererCairo.get_text_width_height_descent#call:ctx.save {lead}
problem - scale remembers last setting and font can become
enormous causing program to crash
save/restore prevents the problem

## RendererCairo.new_gc#call:self.gc.ctx.save {lead}
docstring inherited

## RendererCairo.new_gc#assign:self.gc._forced_alpha {trail}
if True, _alpha overrides A from RGBA

## RendererCairo.points_to_pixels#return {lead}
docstring inherited

## GraphicsContextCairo.set_dashes#if:dashes is None/call:self.ctx.set_dash/arg:[] {trail}
switch dashes off

## FigureCanvasCairo._renderer#if:not hasattr(self, "_cached_renderer") {lead}
In theory, _renderer should be set in __init__, but GUI canvas
subclasses (FigureCanvasFooCairo) don't always interact well with
multiple inheritance (FigureCanvasFoo inits but doesn't super-init
FigureCanvasCairo), so initialize it in the getter instead.

## FigureCanvasCairo._save#param:self {post}
save PDF/PS/SVG

## FigureCanvasCairo._save#if:orientation == 'landscape'~2/call:ctx.translate/arg:0 {post}
Perhaps add an '%%Orientation: Landscape' comment?
