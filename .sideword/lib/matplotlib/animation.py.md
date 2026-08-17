---
style: numpy
---

## <module> {lead}
TODO:
* Documentation -- this will need a new section of the User's Guide.
     Both for Animations and just timers.
  - Also need to update
    https://scipy-cookbook.readthedocs.io/items/Matplotlib_Animations.html
* Blit
  * Currently broken with Qt4 for widgets that don't start on screen
  * Still a few edge cases that aren't working correctly
  * Can this integrate better with existing matplotlib animation artist flag?
    - If animated removes from default draw(), perhaps we could use this to
      simplify initial draw.
* Example
  * Frameless animation - pure procedural with no loop
  * Need example that uses something like inotify or subprocess
  * Complex syncing examples
* Movies
  * Can blit be enabled for movies?
* Need to consider event sources to allow clicking through multiple figures

## subprocess_creation_flags {lead}
Process creation flag for subprocess to prevent it raising a terminal
window. See for example https://stackoverflow.com/q/24130623/

## adjusted_figsize {lead~1}
Other potential writing methods:
* http://pymedia.org/
* libming (produces swf) python wrappers: https://github.com/libming/libming
* Wrap x264 API:

## adjusted_figsize {lead~2}
(https://stackoverflow.com/q/2940671/)

## adjusted_figsize {doc}

    Compute figure size so that pixels are a multiple of n.

    Parameters
    ----------
    w, h : float
        Size in inches.

    dpi : float
        The dpi.

    n : int
        The target multiple.

    Returns
    -------
    wnew, hnew : float
        The new figure size in inches.
    

## adjusted_figsize.correct_roundoff {lead}
this maybe simplified if / when we adopt consistent rounding for
pixel size across the whole library

## MovieWriterRegistry {doc}
Registry of available writer classes by human readable name.

## MovieWriterRegistry.register {doc}

        Decorator for registering a class under a name.

        Example use::

            @registry.register(name)
            class Foo:
                pass
        

## MovieWriterRegistry.is_available {doc}

        Check if given writer is available by name.

        Parameters
        ----------
        name : str

        Returns
        -------
        bool
        

## MovieWriterRegistry.__iter__ {doc}
Iterate over names of available writer class.

## MovieWriterRegistry.list {doc}
Get a list of available MovieWriters.

## MovieWriterRegistry.__getitem__ {doc}
Get an available writer class from its name.

## AbstractMovieWriter {doc}

    Abstract base class for writing movies, providing a way to grab frames by
    calling `~AbstractMovieWriter.grab_frame`.

    `setup` is called to start the process and `finish` is called afterwards.
    `saving` is provided as a context manager to facilitate this process as ::

        with moviewriter.saving(fig, outfile='myfile.mp4', dpi=100):
            # Iterate over frames
            moviewriter.grab_frame(**savefig_kwargs)

    The use of the context manager ensures that `setup` and `finish` are
    performed as necessary.

    An instance of a concrete subclass of this class can be given as the
    ``writer`` argument of `Animation.save()`.
    

## AbstractMovieWriter.setup {doc}

        Setup for writing the movie file.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
            The figure object that contains the information for frames.
        outfile : str
            The filename of the resulting movie file.
        dpi : float, default: ``fig.dpi``
            The DPI (or resolution) for the file.  This controls the size
            in pixels of the resulting movie file.
        

## AbstractMovieWriter.setup#call:Path(outfile).parent.resolve {lead}
Check that path is valid

## AbstractMovieWriter.frame_size {doc}
A tuple ``(width, height)`` in pixels of a movie frame.

## AbstractMovieWriter.grab_frame {doc}

        Grab the image information from the figure and save as a movie frame.

        All keyword arguments in *savefig_kwargs* are passed on to the
        `~.Figure.savefig` call that saves the figure.
        

## AbstractMovieWriter.finish {doc}
Finish any processing for writing the movie.

## AbstractMovieWriter.saving {doc}

        Context manager to facilitate writing the movie file.

        ``*args, **kw`` are any parameters that should be passed to `setup`.
        

## AbstractMovieWriter.saving#call:self.setup {lead}
This particular sequence is what contextlib.contextmanager wants

## MovieWriter {doc}

    Base class for writing movies.

    This is a base class for MovieWriter subclasses that write a movie frame
    data to a pipe. You cannot instantiate this class directly.
    See examples for how to use its subclasses.

    Attributes
    ----------
    frame_format : str
        The format used in writing frame data, defaults to 'rgba'.
    fig : `~matplotlib.figure.Figure`
        The figure to capture data from.
        This must be provided by the subclasses.
    

## MovieWriter.supported_formats {lead~1}
Builtin writer subclasses additionally define the _exec_key and _args_key
attributes, which indicate the rcParams entries where the path to the
executable and additional command-line arguments to the executable are
stored.  Third-party writers cannot meaningfully set these as they cannot
extend rcParams with new keys.

## MovieWriter.supported_formats {lead~2}
Pipe-based writers only support RGBA, but file-based ones support more
formats.

## MovieWriter.__init__ {doc}

        Parameters
        ----------
        fps : int, default: 5
            Movie frame rate (per second).
        codec : str or None, default: :rc:`animation.codec`
            The codec to use.
        bitrate : int, default: :rc:`animation.bitrate`
            The bitrate of the movie, in kilobits per second.  Higher values
            means higher quality movies, but increase the file size.  A value
            of -1 lets the underlying movie encoder select the bitrate.
        extra_args : list of str or None, optional
            Extra command-line arguments passed to the underlying movie
            encoder.  The default, None, means to use
            :rc:`animation.[name-of-encoder]_args` for the builtin writers.
        metadata : dict[str, str], default: {}
            A dictionary of keys and values for metadata to include in the
            output file. Some keys that may be of use include:
            title, artist, genre, subject, copyright, srcform, comment.
        

## MovieWriter.__init__#if:type(self) is MovieWriter/raise:TypeError {lead}
TODO MovieWriter is still an abstract class and needs to be
     extended with a mixin. This should be clearer in naming
     and description. For now, just give a reasonable error
     message to users.

## MovieWriter.setup#call:super().setup {lead}
docstring inherited

## MovieWriter.setup#call:self._run {lead}
Run here so that grab_frame() can write the data to a pipe. This
eliminates the need for temp files.

## MovieWriter._run#assign:command {lead}
Uses subprocess to call the program for assembling frames into a
movie file.  *args* returns the sequence of command line arguments
from a few configuration options.

## MovieWriter.finish {doc}
Finish any processing for writing the movie.

## MovieWriter.finish#assign:out {lead}
Use the encoding/errors that universal_newlines would use.

## MovieWriter.grab_frame#call:_log.debug {lead}
docstring inherited

## MovieWriter.grab_frame#call:self.fig.set_size_inches {lead}
Readjust the figure size in case it has been changed by the user.
All frames must have the same size to save the movie correctly.

## MovieWriter.grab_frame#call:self.fig.savefig {lead}
Save the figure data to the sink, using the frame format and dpi.

## MovieWriter._args {doc}
Assemble list of encoder-specific command-line arguments.

## MovieWriter.bin_path {doc}

        Return the binary path to the commandline tool used by a specific
        subclass. This is a class method so that the tool can be looked for
        before making a particular MovieWriter subclass available.
        

## MovieWriter.isAvailable {doc}
Return whether a MovieWriter subclass is actually available.

## FileMovieWriter {doc}

    `MovieWriter` for writing to individual files and stitching at the end.

    This must be sub-classed to be useful.
    

## FileMovieWriter.setup {doc}

        Setup for writing the movie file.

        Parameters
        ----------
        fig : `~matplotlib.figure.Figure`
            The figure to grab the rendered frames from.
        outfile : str
            The filename of the resulting movie file.
        dpi : float, default: ``fig.dpi``
            The dpi of the output file. This, with the figure size,
            controls the size in pixels of the resulting movie file.
        frame_prefix : str, optional
            The filename prefix to use for temporary files.  If *None* (the
            default), files are written to a temporary directory which is
            deleted by `finish`; if not *None*, no temporary files are
            deleted.
        

## FileMovieWriter.setup#call:Path(outfile).parent.resolve {lead}
Check that path is valid

## FileMovieWriter._frame_counter {trail}
used for generating sequential file names

## FileMovieWriter.frame_format~1 {doc}

        Format (png, jpeg, etc.) to use for saving the frames, which can be
        decided by the individual subclasses.
        

## FileMovieWriter._base_temp_name#return {lead}
Generates a template name (without number) given the frame format
for extension and the prefix.

## FileMovieWriter.grab_frame#assign:path {lead}
docstring inherited
Creates a filename for saving using basename and counter.

## FileMovieWriter.grab_frame#call:self._temp_paths.append/arg:path {trail}
Record the filename for later use.

## FileMovieWriter.grab_frame#assign:self._frame_counter {trail}
Ensures each created name is unique.

## FileMovieWriter.grab_frame#with:open(path, 'wb') {trail}
Save figure to the sink.

## FileMovieWriter.finish#try {lead}
Call run here now that all frame grabbing is done. All temp files
are available to be assembled.

## FFMpegBase {lead}
Base class of ffmpeg information. Has the config keys and the common set
of arguments that controls the *output* side of things.

## FFMpegBase {doc}

    Mixin class for FFMpeg output.

    This is a base class for the concrete `FFMpegWriter` and `FFMpegFileWriter`
    classes.
    

## FFMpegBase.output_args#if:self.codec == 'h264' and '-pix_fmt' not in extra_args {lead}
For h264, the default format is yuv444p, which is not compatible
with quicktime (and others). Specifying yuv420p fixes playback on
iOS, as well as HTML5 video in firefox and safari (on both Win and
OSX). Also fixes internet explorer. This is as of 2015/10/29.

## FFMpegBase.output_args#if:self.codec == 'h264' and '-pix_fmt' not in extra_args/elif:self.codec == 'gif' and '-filter_complex' not in extra_args {lead}
For GIF, we're telling FFMPEG to split the video stream, to generate
a palette, and then use it for encoding.

## FFMpegBase.output_args#if:self.bitrate > 0/call:args.extend/arg:['-b', '%dk' % self.bitrate]/item:'-b' {trail}
%dk: bitrate in kbps.

## FFMpegWriter#decorator:writers.register {lead}
Combine FFMpeg options with pipe-based writing

## FFMpegWriter {doc}

    Pipe-based ffmpeg writer.

    Frames are streamed directly to ffmpeg via a pipe and written in a single
    pass.
    

## FFMpegWriter._args#assign:args~1 {lead}
Returns the command line parameters for subprocess to use
ffmpeg to create a movie using a pipe.

## FFMpegWriter._args#if:_log.getEffectiveLevel() > logging.DEBUG {lead}
Logging is quieted because subprocess.PIPE has limited buffer size.
If you have a lot of frames in your animation and set logging to
DEBUG, you will have a buffer overrun.

## FFMpegFileWriter#decorator:writers.register {lead}
Combine FFMpeg options with temp file-based writing

## FFMpegFileWriter {doc}

    File-based ffmpeg writer.

    Frames are written to temporary files on disk and then stitched
    together at the end.
    

## FFMpegFileWriter._args#assign:args~1 {lead}
Returns the command line parameters for subprocess to use
ffmpeg to create a movie using a collection of temp images

## FFMpegFileWriter._args#if:self.frame_format in {'raw', 'rgba'} {lead}
For raw frames, we need to explicitly tell ffmpeg the metadata.

## FFMpegFileWriter._args#if:_log.getEffectiveLevel() > logging.DEBUG {lead}
Logging is quieted because subprocess.PIPE has limited buffer size.
If you have a lot of frames in your animation and set logging to
DEBUG, you will have a buffer overrun.

## ImageMagickBase {lead}
Base class for animated GIFs with ImageMagick

## ImageMagickBase {doc}

    Mixin class for ImageMagick output.

    This is a base class for the concrete `ImageMagickWriter` and
    `ImageMagickFileWriter` classes, which define an ``input_names`` attribute
    (or property) specifying the input names passed to ImageMagick.
    

## ImageMagickBase._args#assign:fmt {lead}
ImageMagick does not recognize "raw".

## ImageMagickBase.isAvailable#try/except:mpl.ExecutableNotFoundError/call:_log.debug {lead}
May be raised by get_executable_info.

## ImageMagickWriter#decorator:writers.register {lead}
Combine ImageMagick options with pipe-based writing

## ImageMagickWriter {doc}

    Pipe-based animated gif writer.

    Frames are streamed directly to ImageMagick via a pipe and written
    in a single pass.
    

## ImageMagickWriter.input_names {trail}
stdin

## ImageMagickFileWriter#decorator:writers.register {lead}
Combine ImageMagick options with temp file-based writing

## ImageMagickFileWriter {doc}

    File-based animated gif writer.

    Frames are written to temporary files on disk and then stitched
    together at the end.
    

## _included_frames {lead}
Taken directly from jakevdp's JSAnimation package at
http://github.com/jakevdp/JSAnimation

## _embedded_frames {doc}
frame_list should be a list of base64-encoded png files

## _embedded_frames#if:frame_format == 'svg'/assign:frame_format {lead}
Fix MIME type for svg

## HTMLWriter {doc}
Writer for JavaScript-based HTML movies.

## HTMLWriter.__init__#assign:extra_args {trail}
Don't lookup nonexistent rcParam[args_key].

## HTMLWriter.__init__#if:embed_limit is None {lead}
Save embed limit, which is given in MB

## HTMLWriter.__init__#assign:self._bytes_limit {lead}
Convert from MB to bytes

## HTMLWriter.grab_frame#if:self.embed_frames/if:self._hit_limit {lead}
Just stop processing if we hit the limit

## HTMLWriter.finish#if:self.embed_frames {lead}
save the frames to an html file

## HTMLWriter.finish#if:self.embed_frames/else/assign:frame_count {lead}
temp names is filled by FileMovieWriter

## HTMLWriter.finish#if:self._tmpdir {lead}
Duplicate the temporary file clean up logic from
FileMovieWriter.finish.  We can not call the inherited version of
finish because it assumes that there is a subprocess that we either
need to call to merge many frames together or that there is a
subprocess call that we need to clean up.

## Animation {doc}

    A base class for Animations.

    This class is not usable as is, and should be subclassed to provide needed
    behavior.

    .. note::

        You must store the created Animation in a variable that lives as long
        as the animation should run. Otherwise, the Animation object will be
        garbage-collected and the animation stops.

    Parameters
    ----------
    fig : `~matplotlib.figure.Figure`
        The figure object used to get needed events, such as draw or resize.

    event_source : object, optional
        A class that can run a callback when desired events
        are generated, as well as be stopped and started.

        Examples include timers (see `TimedAnimation`) and file
        system notifications.

    blit : bool, default: False
        Whether blitting is used to optimize drawing.  If the backend does not
        support blitting, then this parameter has no effect.

    See Also
    --------
    FuncAnimation,  ArtistAnimation
    

## Animation._blit {lead}
Disables blitting for backends that don't support it.  This
allows users to request it if available, but still have a
fallback that works if it is not.

## Animation.frame_seq {lead}
These are the basics of the animation.  The frame sequence represents
information for each frame of the animation and depends on how the
drawing is handled by the subclasses. The event source fires events
that cause the frame sequence to be iterated.

## Animation._first_draw_id {lead}
Instead of starting the event source now, we connect to the figure's
draw_event, so that we only start once the figure has been drawn.

## Animation._close_id {lead}
Connect to the figure's close_event so that we don't continue to
fire events and try to draw to a deleted figure.

## Animation._start {doc}

        Starts interactive animation. Adds the draw frame command to the GUI
        handler, calls show to start the event loop.
        

## Animation._start#if:self._fig.canvas.is_saving() {lead}
Do not start the event source if saving() it.

## Animation._start#call:self._fig.canvas.mpl_disconnect {lead}
First disconnect our draw event handler

## Animation._start#call:self._init_draw {lead}
Now do any initial draw

## Animation._start#call:self.event_source.add_callback {lead}
Add our callback for stepping the animation and
actually start the event_source.

## Animation._stop#if:self._blit {lead}
On stop we disconnect all of our events.

## Animation.save {doc}

        Save the animation as a movie file by drawing every frame.

        Parameters
        ----------
        filename : str
            The output filename, e.g., :file:`mymovie.mp4`.

        writer : `MovieWriter` or str, default: :rc:`animation.writer`
            A `MovieWriter` instance to use or a key that identifies a
            class to use, such as 'ffmpeg'.

        fps : int, optional
            Movie frame rate (per second).  If not set, the frame rate from the
            animation's frame interval.

        dpi : float, default: :rc:`savefig.dpi`
            Controls the dots per inch for the movie frames.  Together with
            the figure's size in inches, this controls the size of the movie.

        codec : str, default: :rc:`animation.codec`.
            The video codec to use.  Not all codecs are supported by a given
            `MovieWriter`.

        bitrate : int, default: :rc:`animation.bitrate`
            The bitrate of the movie, in kilobits per second.  Higher values
            means higher quality movies, but increase the file size.  A value
            of -1 lets the underlying movie encoder select the bitrate.

        extra_args : list of str or None, optional
            Extra command-line arguments passed to the underlying movie
            encoder.  The default, None, means to use
            :rc:`animation.[name-of-encoder]_args` for the builtin writers.

        metadata : dict[str, str], default: {}
            Dictionary of keys and values for metadata to include in
            the output file. Some keys that may be of use include:
            title, artist, genre, subject, copyright, srcform, comment.

        extra_anim : list, default: []
            Additional `Animation` objects that should be included
            in the saved movie file. These need to be from the same
            `.Figure` instance. Also, animation frames will
            just be simply combined, so there should be a 1:1 correspondence
            between the frames from the different animations.

        savefig_kwargs : dict, default: {}
            Keyword arguments passed to each `~.Figure.savefig` call used to
            save the individual frames.

        progress_callback : function, optional
            A callback function that will be called for every frame to notify
            the saving progress. It must have the signature ::

                def func(current_frame: int, total_frames: int) -> Any

            where *current_frame* is the current frame number and
            *total_frames* is the total number of frames to be saved.
            *total_frames* is set to None, if the total number of frames can
            not be determined. Return values may exist but are ignored.

            Example code to write the progress to stdout::

                progress_callback = lambda i, n: print(f'Saving frame {i}/{n}')

        Notes
        -----
        *fps*, *codec*, *bitrate*, *extra_args* and *metadata* are used to
        construct a `.MovieWriter` instance and can only be passed if
        *writer* is a string.  If they are passed as non-*None* and *writer*
        is a `.MovieWriter`, a `RuntimeError` will be raised.
        

## Animation.save#if:savefig_kwargs is None/else/assign:savefig_kwargs {lead}
we are going to mutate this below

## Animation.save#if:fps is None and hasattr(self, '_interval')/assign:fps {lead}
Convert interval in ms to frames per second

## Animation.save#if:dpi is None {lead}
Re-use the savefig DPI for ours if none is given

## Animation.save#if:isinstance(writer, str) {lead}
If we have the name of a writer, instantiate an instance of the
registered class.

## Animation.save#if:isinstance(writer, str)/try/except:RuntimeError {trail}
Raised if not available.

## Animation.save#if:isinstance(writer, str)/try/except:RuntimeError/assign:writer_cls {trail}
Always available.

## Animation.save#if:mpl.rcParams['savefig.bbox'] == 'tight' {lead}
Create a new sequence of frames for saved data. This is different
from new_frame_seq() to give the ability to save 'live' generated
frame information to be saved later.
TODO: Right now, after closing the figure, saving a movie won't work
since GUI widgets are gone. Either need to remove extra code to
allow for this non-existent use case or find a way to make it work.

## Animation.save#assign:savefig_kwargs['transparent'] {trail}
just to be safe!

## Animation.save#with:mpl.rc_context({'savefig.bbox': None}), writer.saving(self._fig, filename, dpi), cbook._setattr_cm(self._fig.canvas, _is_saving=True, manager=None) {lead}
canvas._is_saving = True makes the draw_event animation-starting
callback a no-op; canvas.manager = None prevents resizing the GUI
widget (both are likewise done in savefig()).

## Animation.save#with:mpl.rc_context({'savefig.bbox': None}), writer.saving(self._fig, filename, dpi), cbook._setattr_cm(self._fig.canvas, _is_saving=True, manager=None)/for:anim in all_anim/call:anim._init_draw {trail}
Clear the initial frame

## Animation.save#with:mpl.rc_context({'savefig.bbox': None}), writer.saving(self._fig, filename, dpi), cbook._setattr_cm(self._fig.canvas, _is_saving=True, manager=None)/assign:save_count_list {lead}
TODO: Currently only FuncAnimation has a save_count
      attribute. Can we generalize this to all Animations?

## Animation.save#with:mpl.rc_context({'savefig.bbox': None}), writer.saving(self._fig, filename, dpi), cbook._setattr_cm(self._fig.canvas, _is_saving=True, manager=None)/for:data in zip(*[a.new_saved_frame_seq() for a in all_anim])/for:anim, d in zip(all_anim, data)/call:anim._draw_next_frame {lead}
TODO: See if turning off blit is really necessary

## Animation._step {doc}

        Handler for getting events. By default, gets the next frame in the
        sequence and hands the data off to be drawn.
        

## Animation._step#try {lead}
Returns True to indicate that the event source should continue to
call _step, until the frame sequence reaches the end of iteration,
at which point False will be returned.

## Animation.new_frame_seq {doc}
Return a new sequence of frame information.

## Animation.new_frame_seq#return {lead}
Default implementation is just an iterator over self._framedata

## Animation.new_saved_frame_seq {doc}
Return a new sequence of saved/cached frame information.

## Animation.new_saved_frame_seq#return {lead}
Default is the same as the regular frame sequence

## Animation._draw_next_frame#call:self._pre_draw {lead}
Breaks down the drawing of the next frame into steps of pre- and
post- draw, as well as the drawing of the frame itself.

## Animation._init_draw#assign:self._draw_was_started {lead}
Initial draw to clear the frame. Also used by the blitting code
when a clean base is required.

## Animation._pre_draw#if:blit {lead}
Perform any cleaning or whatnot before the drawing of the frame.
This default implementation allows blit to clear the frame.

## Animation._draw_frame#raise:NotImplementedError {lead}
Performs actual drawing of the frame.

## Animation._post_draw#if:blit and self._drawn_artists {lead}
After the frame is rendered, this handles the actual flushing of
the draw, which can be a direct draw_idle() or make use of the
blitting.

## Animation._blit_draw {lead}
The rest of the code in this class is to facilitate easy blitting

## Animation._blit_draw#assign:updated_ax {lead}
Handles blitted drawing, which renders only the artists given instead
of the entire figure.

## Animation._blit_draw#for:ax in updated_ax~1 {lead}
Enumerate artists to cache Axes backgrounds. We do not draw
artists yet to not cache foreground from plots with shared axes

## Animation._blit_draw#for:ax in updated_ax~1/assign:cur_view {lead}
If we haven't cached the background for the current view of this
Axes object, do so now. This might not always be reliable, but
it's an attempt to automate the process.

## Animation._blit_draw#for:a in artists {lead}
Make a separate pass to draw foreground.

## Animation._blit_draw#for:ax in updated_ax~2 {lead}
After rendering all the needed artists, blit each Axes individually.

## Animation._blit_clear#assign:axes {lead}
Get a list of the Axes that need clearing from the artists that
have been drawn. Grab the appropriate saved background from the
cache and restore.

## Animation._blit_cache {lead}
Setting up the blit requires: a cache of the background for the Axes

## Animation._setup_blit#call:self._post_draw {lead}
_post_draw needs to be called first to initialize the renderer

## Animation._setup_blit#call:self._init_draw {lead}
Then we need to clear the Frame for the initial draw
This is typically handled in _on_resize because QT and Tk
emit a resize event on launch, but the macosx backend does not,
thus we force it here for everyone for consistency

## Animation._resize_id {lead}
Connect to future resize events

## Animation._on_resize#call:self._fig.canvas.mpl_disconnect {lead}
On resize, we need to disable the resize event handling so we don't
get too many events. Also stop the animation events, so that
we're paused. Reset the cache and re-init. Set up an event handler
to catch once the draw has actually taken place.

## Animation._end_redraw#call:self._post_draw {lead}
Now that the redraw has happened, do the post draw flushing and
blit handling. Then re-enable all of the original events.

## Animation.to_html5_video {doc}

        Convert the animation to an HTML5 ``<video>`` tag.

        This saves the animation as an h264 video, encoded in base64
        directly into the HTML5 video tag. This respects :rc:`animation.writer`
        and :rc:`animation.bitrate`. This also makes use of the
        *interval* to control the speed, and uses the *repeat*
        parameter to decide whether to loop.

        Parameters
        ----------
        embed_limit : float, optional
            Limit, in MB, of the returned animation. No animation is created
            if the limit is exceeded.
            Defaults to :rc:`animation.embed_limit` = 20.0.

        Returns
        -------
        str
            An HTML5 video tag with the animation embedded as base64 encoded
            h264 video.
            If the *embed_limit* is exceeded, this returns the string
            "Video too large to embed."
        

## Animation.to_html5_video#if:not hasattr(self, '_base64_video') {lead}
Cache the rendering of the video as HTML

## Animation.to_html5_video#if:not hasattr(self, '_base64_video')/if:embed_limit is None {lead}
Save embed limit, which is given in MB

## Animation.to_html5_video#if:not hasattr(self, '_base64_video')/assign:embed_limit {lead}
Convert from MB to bytes

## Animation.to_html5_video#if:not hasattr(self, '_base64_video')/with:TemporaryDirectory() {lead}
Can't open a NamedTemporaryFile twice on Windows, so use a
TemporaryDirectory instead.

## Animation.to_html5_video#if:not hasattr(self, '_base64_video')/with:TemporaryDirectory()/assign:Writer {lead}
We create a writer manually so that we can get the
appropriate size for the tag

## Animation.to_html5_video#if:not hasattr(self, '_base64_video')/with:TemporaryDirectory()/assign:vid64 {lead}
Now open and base64 encode.

## Animation.to_html5_video#if:hasattr(self, '_base64_video') {lead}
If we exceeded the size, this attribute won't exist

## Animation.to_html5_video#if:hasattr(self, '_base64_video')/assign:options {lead}
Default HTML5 options are to autoplay and display video controls

## Animation.to_html5_video#if:hasattr(self, '_base64_video')/if:getattr(self, '_repeat', False) {lead}
If we're set to repeat, make it loop

## Animation.to_jshtml {doc}

        Generate HTML representation of the animation.

        Parameters
        ----------
        fps : int, optional
            Movie frame rate (per second). If not set, the frame rate from
            the animation's frame interval.
        embed_frames : bool, optional
        default_mode : str, optional
            What to do when the animation ends. Must be one of ``{'loop',
            'once', 'reflect'}``. Defaults to ``'loop'`` if the *repeat*
            parameter is True, otherwise ``'once'``.
        

## Animation.to_jshtml#if:fps is None and hasattr(self, '_interval')/assign:fps {lead}
Convert interval in ms to frames per second

## Animation.to_jshtml#if:default_mode is None {lead}
If we're not given a default mode, choose one base on the value of
the _repeat attribute

## Animation.to_jshtml#if:not hasattr(self, "_html_representation")/with:TemporaryDirectory() {lead}
Can't open a NamedTemporaryFile twice on Windows, so use a
TemporaryDirectory instead.

## Animation._repr_html_ {doc}
IPython display hook for rendering.

## Animation.pause {doc}
Pause the animation.

## Animation.resume {doc}
Resume the animation.

## TimedAnimation {doc}

    `Animation` subclass for time-based animation.

    A new frame is drawn every *interval* milliseconds.

    .. note::

        You must store the created Animation in a variable that lives as long
        as the animation should run. Otherwise, the Animation object will be
        garbage-collected and the animation stops.

    Parameters
    ----------
    fig : `~matplotlib.figure.Figure`
        The figure object used to get needed events, such as draw or resize.
    interval : int, default: 200
        Delay between frames in milliseconds.
    repeat_delay : int, default: 0
        The delay in milliseconds between consecutive animation runs, if
        *repeat* is True.
    repeat : bool, default: True
        Whether the animation repeats when the sequence of frames is completed.
    blit : bool, default: False
        Whether blitting is used to optimize drawing.
    

## TimedAnimation._repeat_delay {lead}
Undocumented support for repeat_delay = None as backcompat.

## TimedAnimation.__init__#if:event_source is None {lead}
If we're not given an event source, create a new timer. This permits
sharing timers between animation objects for syncing animations.

## TimedAnimation._step {doc}
Handler for getting events.

## TimedAnimation._step#assign:still_going {lead}
Extends the _step() method for the Animation class.  If
Animation._step signals that it reached the end and we want to
repeat, we refresh the frame sequence and return True. If
_repeat_delay is set, change the event_source's interval to our loop
delay and set the callback to one which will then set the interval
back.

## TimedAnimation._step#if:not still_going/if:self._repeat/call:self._init_draw {lead}
Restart the draw loop

## TimedAnimation._step#if:not still_going/if:self._repeat/else/call:self.pause {lead}
We are done with the animation. Call pause to remove
animated flags from artists that were using blitting

## TimedAnimation._step#if:not still_going/if:self._repeat/else/if:self._blit/call:self._fig.canvas.mpl_disconnect {lead}
Remove the resize callback if we were blitting

## ArtistAnimation {doc}

    `TimedAnimation` subclass that creates an animation by using a fixed
    set of `.Artist` objects.

    Before creating an instance, all plotting should have taken place
    and the relevant artists saved.

    .. note::

        You must store the created Animation in a variable that lives as long
        as the animation should run. Otherwise, the Animation object will be
        garbage-collected and the animation stops.

    Parameters
    ----------
    fig : `~matplotlib.figure.Figure`
        The figure object used to get needed events, such as draw or resize.
    artists : list
        Each list entry is a collection of `.Artist` objects that are made
        visible on the corresponding frame.  Other artists are made invisible.
    interval : int, default: 200
        Delay between frames in milliseconds.
    repeat_delay : int, default: 0
        The delay in milliseconds between consecutive animation runs, if
        *repeat* is True.
    repeat : bool, default: True
        Whether the animation repeats when the sequence of frames is completed.
    blit : bool, default: False
        Whether blitting is used to optimize drawing.
    

## ArtistAnimation._drawn_artists {lead}
Internal list of artists drawn in the most recent frame.

## ArtistAnimation._framedata {lead}
Use the list of artists as the framedata, which will be iterated
over by the machinery.

## ArtistAnimation._init_draw#assign:figs {lead}
Make all the artists involved in *any* frame invisible

## ArtistAnimation._init_draw#for:f in self.new_frame_seq()/for:artist in f/if:artist.get_figure() not in figs {lead}
Assemble a list of unique figures that need flushing

## ArtistAnimation._init_draw#for:fig in figs {lead}
Flush the needed figures

## ArtistAnimation._pre_draw {doc}
Clears artists from the last frame.

## ArtistAnimation._pre_draw#if:blit/call:self._blit_clear {lead}
Let blit handle clearing

## ArtistAnimation._pre_draw#if:blit/else/for:artist in self._drawn_artists {lead}
Otherwise, make all the artists from the previous frame invisible

## ArtistAnimation._draw_frame#assign:self._drawn_artists {lead}
Save the artists that were passed in as framedata for the other
steps (esp. blitting) to use.

## ArtistAnimation._draw_frame#for:artist in artists {lead}
Make all the artists from the current frame visible

## FuncAnimation {doc}

    `TimedAnimation` subclass that makes an animation by repeatedly calling
    a function *func*.

    .. note::

        You must store the created Animation in a variable that lives as long
        as the animation should run. Otherwise, the Animation object will be
        garbage-collected and the animation stops.

    Parameters
    ----------
    fig : `~matplotlib.figure.Figure`
        The figure object used to get needed events, such as draw or resize.

    func : callable
        The function to call at each frame.  The first argument will
        be the next value in *frames*.   Any additional positional
        arguments can be supplied using `functools.partial` or via the *fargs*
        parameter.

        The required signature is::

            def func(frame, *fargs) -> iterable_of_artists

        It is often more convenient to provide the arguments using
        `functools.partial`. In this way it is also possible to pass keyword
        arguments. To pass a function with both positional and keyword
        arguments, set all arguments as keyword arguments, just leaving the
        *frame* argument unset::

            def func(frame, art, *, y=None):
                ...

            ani = FuncAnimation(fig, partial(func, art=ln, y='foo'))

        If ``blit == True``, *func* must return an iterable of all artists
        that were modified or created. This information is used by the blitting
        algorithm to determine which parts of the figure have to be updated.
        The return value is unused if ``blit == False`` and may be omitted in
        that case.

    frames : iterable, int, generator function, or None, optional
        Source of data to pass *func* and each frame of the animation

        - If an iterable, then simply use the values provided.  If the
          iterable has a length, it will override the *save_count* kwarg.

        - If an integer, then equivalent to passing ``range(frames)``

        - If a generator function, then must have the signature::

             def gen_function() -> obj

        - If *None*, then equivalent to passing ``itertools.count``.

        In all of these cases, the values in *frames* is simply passed through
        to the user-supplied *func* and thus can be of any type.

    init_func : callable, optional
        A function used to draw a clear frame. If not given, the results of
        drawing from the first item in the frames sequence will be used. This
        function will be called once before the first frame.

        The required signature is::

            def init_func() -> iterable_of_artists

        If ``blit == True``, *init_func* must return an iterable of artists
        to be re-drawn. This information is used by the blitting algorithm to
        determine which parts of the figure have to be updated.  The return
        value is unused if ``blit == False`` and may be omitted in that case.

    fargs : tuple or None, optional
        Additional arguments to pass to each call to *func*. Note: the use of
        `functools.partial` is preferred over *fargs*. See *func* for details.

    save_count : int, optional
        Fallback for the number of values from *frames* to cache. This is
        only used if the number of frames cannot be inferred from *frames*,
        i.e. when it's an iterator without length or a generator.

    interval : int, default: 200
        Delay between frames in milliseconds.

    repeat_delay : int, default: 0
        The delay in milliseconds between consecutive animation runs, if
        *repeat* is True.

    repeat : bool, default: True
        Whether the animation repeats when the sequence of frames is completed.

    blit : bool, default: False
        Whether blitting is used to optimize drawing.  Note: when using
        blitting, any animated artists will be drawn according to their zorder;
        however, they will be drawn on top of any previous artists, regardless
        of their zorder.

    cache_frame_data : bool, default: True
        Whether frame data is cached.  Disabling cache might be helpful when
        frames contain large objects.
    

## FuncAnimation._save_count {lead}
Amount of framedata to keep around for saving movies. This is only
used if we don't know how many frames there will be: in the case
of no generator or in the case of a callable.

## FuncAnimation.__init__#if:frames is None {lead}
Set up a function that creates a new iterable when needed. If nothing
is passed in for frames, just use itertools.count, which will just
keep counting from 0. A callable passed in for frames is assumed to
be a generator. An iterable will be used as is, and anything else
will be treated as a number of frames.

## FuncAnimation._save_seq {lead}
Needs to be initialized so the draw functions work without checking

## FuncAnimation.__init__#assign:self._save_seq~2 {lead}
Need to reset the saved seq, since right now it will contain data
for a single frame from init, which is not what we want.

## FuncAnimation.new_frame_seq#return {lead}
Use the generating function to generate a new frame sequence

## FuncAnimation.new_saved_frame_seq#if:self._save_seq {lead}
Generate an iterator for the sequence of saved data. If there are
no saved frames, generate a new frame sequence and take the first
save_count entries in it.

## FuncAnimation._old_saved_seq {lead}
While iterating we are going to update _save_seq
so make a copy to safely iterate over

## FuncAnimation._init_draw#if:self._init_func is None {lead}
Initialize the drawing either using the given init_func or by
calling the draw function with the first item of the frame sequence.
For blitting, the init_func should return a sequence of modified
artists.

## FuncAnimation._init_draw#if:self._init_func is None/try/except:StopIteration/call:warnings.warn {lead}
we can't start the iteration, it may have already been
exhausted by a previous save or just be 0 length.
warn and bail.

## FuncAnimation._draw_frame#if:self._cache_frame_data/call:self._save_seq.append {lead}
Save the data for potential saving of movies.

## FuncAnimation._draw_frame#assign:self._drawn_artists {lead}
Call the func with framedata and args. If blitting is desired,
func needs to return a sequence of any artists that were modified.

## FuncAnimation._draw_frame#if:self._blit/try/call:iter {lead}
check if a sequence

## FuncAnimation._draw_frame#if:self._blit/for:i in self._drawn_artists {lead}
check each item if it's artist
