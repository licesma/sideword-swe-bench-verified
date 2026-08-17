---
style: numpy
---

## <module> {doc}

An `Anti-Grain Geometry`_ (AGG) backend.

Features that are implemented:

* capstyles and join styles
* dashes
* linewidth
* lines, rectangles, ellipses
* clipping to a rectangle
* output to RGBA and Pillow-supported image formats
* alpha blending
* DPI scaling properly - everything scales properly (dashes, linewidths, etc)
* draw polygon
* freetype2 w/ ft2font

Still TODO:

* integrate screen dpi w/ ppi and text

.. _Anti-Grain Geometry: http://agg.sourceforge.net/antigrain.com


## RendererAgg {doc}

    The renderer handles all the drawing primitives using a graphics
    context instance that controls the colors/styles
    

## RendererAgg.lock {lead}
we want to cache the fonts at the class level so that when
multiple figures are created we can reuse them.  This helps with
a bug on windows where the creation of too many figures leads to
too many open file handles.  However, storing them at the class
level is not thread safe.  The solution here is to let the
FigureCanvas acquire a lock on the fontd at the start of the
draw, and release it when it is done.  This allows multiple
renderers to share the cached fonts, but only one figure can
draw at time and so the font cache is used by only one
renderer at a time.

## RendererAgg.__getstate__#return {lead}
We only want to preserve the init keywords of the Renderer.
Anything else can be re-created.

## RendererAgg.draw_path#assign:nmax {lead}
docstring inherited

## RendererAgg.draw_path#assign:nmax {trail}
here at least for testing

## RendererAgg.draw_path#if:npts > nmax > 100 and path.should_simplify and rgbFace is None and gc.get_hatch() is None/for:ii0, ii1 in zip(i0, i1)/if:c is not None/assign:c[0] {trail}
move to end of last chunk

## RendererAgg.draw_mathtext {doc}
Draw mathtext using :mod:`matplotlib.mathtext`.

## RendererAgg.draw_text#if:ismath {lead}
docstring inherited

## RendererAgg.draw_text#call:font.set_text {lead}
We pass '0' for angle here, since it will be rotated (in raster
space) in the following call to draw_text_image).

## RendererAgg.draw_text#assign:xo, yo {lead}
The descent needs to be adjusted for the angle.

## RendererAgg.get_text_width_height_descent#param:self {post}
docstring inherited

## RendererAgg.get_text_width_height_descent#if:ismath == "TeX"/assign:texmanager {lead}
todo: handle props

## RendererAgg.get_text_width_height_descent#assign:w, h {trail}
width and height of unrotated string

## RendererAgg.get_text_width_height_descent#assign:w {trail}
convert from subpixels

## RendererAgg.draw_tex#assign:size {lead}
docstring inherited
todo, handle props, angle, origins

## RendererAgg.get_canvas_width_height#return {lead}
docstring inherited

## RendererAgg._prepare_font {doc}

        Get the `.FT2Font` for *font_prop*, clear its buffer, and set its size.
        

## RendererAgg.points_to_pixels#return {lead}
docstring inherited

## RendererAgg.option_image_nocomposite#param:self {post}
docstring inherited

## RendererAgg.option_image_nocomposite#return {lead}
It is generally faster to composite each image directly to
the Figure, and there's no file size benefit to compositing
with the Agg backend

## RendererAgg.option_scale_image#return {lead}
docstring inherited

## RendererAgg.restore_region#if:bbox is not None or xy is not None/call:self._renderer.restore_region {lead}
The incoming data is float, but the _renderer type-checking wants
to see integers.

## RendererAgg.start_filter {doc}

        Start filtering. It simply create a new canvas (the old one is saved).
        

## RendererAgg.stop_filter {doc}

        Save the plot in the current canvas as a image and apply
        the *post_processing* function.

           def post_processing(image, dpi):
             # ny, nx, depth = image.shape
             # image (numpy array) has RGBA channels and has a depth of 4.
             ...
             # create a new_image (numpy array of 4 channels, size can be
             # different). The resulting image may have offsets from
             # lower-left corner of the original image
             return new_image, offset_x, offset_y

        The saved renderer is restored and the returned image from
        post_processing is plotted (using draw_image) on it.
        

## FigureCanvasAgg._lastKey {lead}
docstring inherited

## FigureCanvasAgg._lastKey {trail}
Overwritten per-instance on the first draw.

## FigureCanvasAgg.renderer {lead}
docstring inherited

## FigureCanvasAgg.draw#with:RendererAgg.lock, (self.toolbar._wait_cursor_for_draw_cm() if self.toolbar else nullcontext() {lead}
Acquire a lock on the shared font cache.

## FigureCanvasAgg.draw#with:RendererAgg.lock, (self.toolbar._wait_cursor_for_draw_cm() if self.toolbar else nullcontext()/call:super().draw {lead}
A GUI class may be need to update a window using this draw, so
don't forget to call the superclass.

## FigureCanvasAgg.tostring_rgb {doc}

        Get the image as RGB `bytes`.

        `draw` must be called at least once before this function will work and
        to update the renderer for any subsequent changes to the Figure.
        

## FigureCanvasAgg.tostring_argb {doc}

        Get the image as ARGB `bytes`.

        `draw` must be called at least once before this function will work and
        to update the renderer for any subsequent changes to the Figure.
        

## FigureCanvasAgg.buffer_rgba {doc}

        Get the image as a `memoryview` to the renderer's buffer.

        `draw` must be called at least once before this function will work and
        to update the renderer for any subsequent changes to the Figure.
        

## FigureCanvasAgg._print_pil {doc}

        Draw the canvas, then save it using `.image.imsave` (to which
        *pil_kwargs* and *metadata* are forwarded).
        

## FigureCanvasAgg.print_png {doc}

        Write the figure to a PNG file.

        Parameters
        ----------
        filename_or_obj : str or path-like or file-like
            The file to write to.

        metadata : dict, optional
            Metadata in the PNG file as key-value pairs of bytes or latin-1
            encodable strings.
            According to the PNG specification, keys must be shorter than 79
            chars.

            The `PNG specification`_ defines some common keywords that may be
            used as appropriate:

            - Title: Short (one line) title or caption for image.
            - Author: Name of image's creator.
            - Description: Description of image (possibly long).
            - Copyright: Copyright notice.
            - Creation Time: Time of original image creation
              (usually RFC 1123 format).
            - Software: Software used to create the image.
            - Disclaimer: Legal disclaimer.
            - Warning: Warning of nature of content.
            - Source: Device used to create the image.
            - Comment: Miscellaneous comment;
              conversion from other image format.

            Other keywords may be invented for other purposes.

            If 'Software' is not given, an autogenerated value for Matplotlib
            will be used.  This can be removed by setting it to *None*.

            For more details see the `PNG specification`_.

            .. _PNG specification: \
                https://www.w3.org/TR/2003/REC-PNG-20031110/#11keywords

        pil_kwargs : dict, optional
            Keyword arguments passed to `PIL.Image.Image.save`.

            If the 'pnginfo' key is present, it completely overrides
            *metadata*, including the default 'Software' key.
        

## FigureCanvasAgg.print_jpg#decorator:_api.delete_parameter {lead}
Note that these methods should typically be called via savefig() and
print_figure(), and the latter ensures that `self.figure.dpi` already
matches the dpi kwarg (if any).

## FigureCanvasAgg.print_jpg#with:mpl.rc_context({"savefig.facecolor": "white"}) {lead}
savefig() has already applied savefig.facecolor; we now set it to
white to make imsave() blend semi-transparent figures against an
assumed white background.
