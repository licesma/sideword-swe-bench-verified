---
style: numpy
---

## MixedModeRenderer {doc}

    A helper class to implement a renderer that switches between
    vector and raster drawing.  An example may be a PDF writer, where
    most things are drawn with PDF vector commands, but some very
    complex objects, such as quad meshes, are rasterised and then
    output as images.
    

## MixedModeRenderer.__init__ {doc}

        Parameters
        ----------
        figure : `matplotlib.figure.Figure`
            The figure instance.

        width : scalar
            The width of the canvas in logical units

        height : scalar
            The height of the canvas in logical units

        dpi : scalar
            The dpi of the canvas

        vector_renderer : `matplotlib.backend_bases.RendererBase`
            An instance of a subclass of
            `~matplotlib.backend_bases.RendererBase` that will be used for the
            vector drawing.

        raster_renderer_class : `matplotlib.backend_bases.RendererBase`
            The renderer class to use for the raster drawing.  If not provided,
            this will use the Agg backend (which is currently the only viable
            option anyway.)

        

## MixedModeRenderer.figure {lead}
A reference to the figure is needed as we need to change
the figure dpi before and after the rasterization. Although
this looks ugly, I couldn't find a better solution. -JJL

## MixedModeRenderer.__getattr__#return {lead}
Proxy everything that hasn't been overridden to the base
renderer. Things that *are* overridden can call methods
on self._renderer directly, but must not cache/store
methods (because things like RendererAgg change their
methods on the fly in order to optimise proxying down
to the underlying C implementation).

## MixedModeRenderer.start_rasterizing {doc}

        Enter "raster" mode.  All subsequent drawing commands (until
        stop_rasterizing is called) will be drawn with the raster
        backend.

        If start_rasterizing is called multiple times before
        stop_rasterizing is called, this method has no effect.
        

## MixedModeRenderer.start_rasterizing#call:self.figure.set_dpi {lead}
change the dpi of the figure temporarily.

## MixedModeRenderer.start_rasterizing#if:self._bbox_inches_restore {trail}
when tight bbox is used

## MixedModeRenderer.stop_rasterizing {doc}

        Exit "raster" mode.  All of the drawing that was done since
        the last start_rasterizing command will be copied to the
        vector backend by calling draw_image.

        If stop_rasterizing is called multiple times before
        start_rasterizing is called, this method has no effect.
        

## MixedModeRenderer.stop_rasterizing#if:self._rasterizing == 0/if:w > 0 and h > 0/call:self._renderer.draw_image {lead}
TODO: If the mixedmode resolution differs from the figure's
      dpi, the image must be scaled (dpi->_figdpi). Not all
      backends support this.

## MixedModeRenderer.stop_rasterizing#if:self._rasterizing == 0/call:self.figure.set_dpi {lead}
restore the figure dpi.

## MixedModeRenderer.stop_rasterizing#if:self._bbox_inches_restore {trail}
when tight bbox is used
