---
style: numpy
---

## <module> {lead}
TODO:
* Documentation -- this will need a new section of the User's Guide.
     Both for Animations and just timers.
  - Also need to update http://www.scipy.org/Cookbook/Matplotlib/Animations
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

## <module>#if:platform.system() == 'Windows' {lead}
Process creation flag for subprocess to prevent it raising a terminal
window. See for example:
https://stackoverflow.com/questions/24130623/using-python-subprocess-popen-cant-prevent-exe-stopped-working-prompt

## subprocess_creation_flags {lead}
Apparently None won't work here

## adjusted_figsize {lead~1}
Other potential writing methods:
* http://pymedia.org/
* libming (produces swf) python wrappers: https://github.com/libming/libming
* Wrap x264 API:

## adjusted_figsize {lead~2}
(http://stackoverflow.com/questions/2940671/
how-to-encode-series-of-images-into-h264-using-x264-api-c-c )

## adjusted_figsize {doc}
Compute figure size so that pixels are a multiple of n

    Parameters
    ----------
    w, h : float
        Size in inches

    dpi : float
        The dpi

    n : int
        The target multiple

    Returns
    -------
    wnew, hnew : float
        The new figure size in inches.
    

## adjusted_figsize.correct_roundoff {lead}
this maybe simplified if / when we adopt consistent rounding for
pixel size across the whole library

## MovieWriterRegistry {lead}
A registry for available MovieWriter classes

## MovieWriterRegistry {doc}
Registry of available writer classes by human readable name.

## MovieWriterRegistry.set_dirty {doc}
Sets a flag to re-setup the writers.

## MovieWriterRegistry.register {doc}
Decorator for registering a class under a name.

        Example use::

            @registry.register(name)
            class Foo:
                pass
        

## MovieWriterRegistry.ensure_not_dirty {doc}
If dirty, reasks the writers if they are available

## MovieWriterRegistry.reset_available_writers {doc}
Reset the available state of all registered writers

## MovieWriterRegistry.list {doc}
Get a list of available MovieWriters.

## MovieWriterRegistry.is_available {doc}
Check if given writer is available by name.

        Parameters
        ----------
        name : str

        Returns
        -------
        available : bool
        

## AbstractMovieWriter {doc}

    Abstract base class for writing movies. Fundamentally, what a MovieWriter
    does is provide is a way to grab frames by calling grab_frame().

    setup() is called to start the process and finish() is called afterwards.

    This class is set up to provide for writing movie frame data to a pipe.
    saving() is provided as a context manager to facilitate this process as::

        with moviewriter.saving(fig, outfile='myfile.mp4', dpi=100):
            # Iterate over frames
            moviewriter.grab_frame(**savefig_kwargs)

    The use of the context manager ensures that setup() and finish() are
    performed as necessary.

    An instance of a concrete subclass of this class can be given as the
    ``writer`` argument of `Animation.save()`.
    

## AbstractMovieWriter.setup {doc}

        Perform setup for writing the movie file.

        Parameters
        ----------
        fig : `matplotlib.figure.Figure` instance
            The figure object that contains the information for frames
        outfile : string
            The filename of the resulting movie file
        dpi : int, optional
            The DPI (or resolution) for the file.  This controls the size
            in pixels of the resulting movie file. Default is ``fig.dpi``.
        

## AbstractMovieWriter.grab_frame {doc}

        Grab the image information from the figure and save as a movie frame.

        All keyword arguments in savefig_kwargs are passed on to the `savefig`
        command that saves the figure.
        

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
        The format used in writing frame data, defaults to 'rgba'
    fig : `~matplotlib.figure.Figure`
        The figure to capture data from.
        This must be provided by the sub-classes.

    

## MovieWriter.__init__ {doc}
MovieWriter

        Parameters
        ----------
        fps : int
            Framerate for movie.
        codec : string or None, optional
            The codec to use. If ``None`` (the default) the ``animation.codec``
            rcParam is used.
        bitrate : int or None, optional
            The bitrate for the saved movie file, which is one way to control
            the output file size and quality. The default value is ``None``,
            which uses the ``animation.bitrate`` rcParam.  A value of -1
            implies that the bitrate should be determined automatically by the
            underlying utility.
        extra_args : list of strings or None, optional
            A list of extra string arguments to be passed to the underlying
            movie utility. The default is ``None``, which passes the additional
            arguments in the ``animation.extra_args`` rcParam.
        metadata : Dict[str, str] or None
            A dictionary of keys and values for metadata to include in the
            output file. Some keys that may be of use include:
            title, artist, genre, subject, copyright, srcform, comment.
        

## MovieWriter.__init__#if:self.__class__ is MovieWriter/raise:TypeError {lead}
TODO MovieWriter is still an abstract class and needs to be
     extended with a mixin. This should be clearer in naming
     and description. For now, just give a reasonable error
     message to users.

## MovieWriter.frame_size {doc}
A tuple ``(width, height)`` in pixels of a movie frame.

## MovieWriter.setup {doc}

        Perform setup for writing the movie file.

        Parameters
        ----------
        fig : matplotlib.figure.Figure
            The figure object that contains the information for frames
        outfile : string
            The filename of the resulting movie file
        dpi : int, optional
            The DPI (or resolution) for the file.  This controls the size
            in pixels of the resulting movie file. Default is fig.dpi.
        

## MovieWriter.setup#call:self._run {lead}
Run here so that grab_frame() can write the data to a pipe. This
eliminates the need for temp files.

## MovieWriter._run#assign:command {lead}
Uses subprocess to call the program for assembling frames into a
movie file.  *args* returns the sequence of command line arguments
from a few configuration options.

## MovieWriter.finish {doc}
Finish any processing for writing the movie.

## MovieWriter.grab_frame {doc}

        Grab the image information from the figure and save as a movie frame.

        All keyword arguments in savefig_kwargs are passed on to the `savefig`
        command that saves the figure.
        

## MovieWriter.grab_frame#call:self.fig.set_size_inches {lead}
re-adjust the figure size in case it has been changed by the
user.  We must ensure that every frame is the same size or
the movie will not save correctly.

## MovieWriter.grab_frame#call:self.fig.savefig {lead}
Tell the figure to save its data to the sink, using the
frame format and dpi.

## MovieWriter._frame_sink {doc}
Return the place to which frames should be written.

## MovieWriter._args {doc}
Assemble list of utility-specific command-line arguments.

## MovieWriter.cleanup {doc}
Clean-up and collect the process used to write the movie file.

## MovieWriter.cleanup#assign:out {lead}
Use the encoding/errors that universal_newlines would use.

## MovieWriter.bin_path {doc}

        Return the binary path to the commandline tool used by a specific
        subclass. This is a class method so that the tool can be looked for
        before making a particular MovieWriter subclass available.
        

## MovieWriter.isAvailable {doc}

        Check to see if a MovieWriter subclass is actually available.
        

## FileMovieWriter {doc}
`MovieWriter` for writing to individual files and stitching at the end.

    This must be sub-classed to be useful.
    

## FileMovieWriter.setup {doc}
Perform setup for writing the movie file.

        Parameters
        ----------
        fig : matplotlib.figure.Figure
            The figure to grab the rendered frames from.
        outfile : str
            The filename of the resulting movie file.
        dpi : number, optional
            The dpi of the output file. This, with the figure size,
            controls the size in pixels of the resulting movie file.
            Default is fig.dpi.
        frame_prefix : str, optional
            The filename prefix to use for temporary files.  Defaults to
            ``'_tmp'``.
        clear_temp : bool, optional
            If the temporary files should be deleted after stitching
            the final result.  Setting this to ``False`` can be useful for
            debugging.  Defaults to ``True``.

        

## FileMovieWriter._frame_counter {trail}
used for generating sequential file names

## FileMovieWriter.frame_format~1 {doc}

        Format (png, jpeg, etc.) to use for saving the frames, which can be
        decided by the individual subclasses.
        

## FileMovieWriter._base_temp_name#return {lead}
Generates a template name (without number) given the frame format
for extension and the prefix.

## FileMovieWriter._frame_sink#assign:fname {lead}
Creates a filename for saving using the basename and the current
counter.

## FileMovieWriter._frame_sink#call:self._temp_names.append {lead}
Save the filename so we can delete it later if necessary

## FileMovieWriter._frame_sink#assign:self._frame_counter {trail}
Ensures each created name is 'unique'

## FileMovieWriter._frame_sink#return {lead}
This file returned here will be closed once it's used by savefig()
because it will no longer be referenced and will be gc-ed.

## FileMovieWriter.grab_frame {doc}

        Grab the image information from the figure and save as a movie frame.
        All keyword arguments in savefig_kwargs are passed on to the `savefig`
        command that saves the figure.
        

## FileMovieWriter.grab_frame#call:_log.debug {lead}
Overloaded to explicitly close temp file.

## FileMovieWriter.grab_frame#with:self._frame_sink() {lead}
Tell the figure to save its data to the sink, using the
frame format and dpi.

## FileMovieWriter.finish#call:self._run {lead}
Call run here now that all frame grabbing is done. All temp files
are available to be assembled.

## FileMovieWriter.finish#call:MovieWriter.finish/arg:self {trail}
Will call clean-up

## FileMovieWriter.cleanup#if:self.clear_temp {lead}
Delete temporary files

## PillowWriter.grab_frame#call:self._frames.append {lead}
Using frombuffer / getbuffer may be slightly more efficient, but
Py3-only.

## FFMpegBase {lead}
Base class of ffmpeg information. Has the config keys and the common set
of arguments that controls the *output* side of things.

## FFMpegBase {doc}
Mixin class for FFMpeg output.

    To be useful this must be multiply-inherited from with a
    `MovieWriterBase` sub-class.
    

## FFMpegBase.output_args#if:self.codec == 'h264' and '-pix_fmt' not in self.extra_args {lead}
For h264, the default format is yuv444p, which is not compatible
with quicktime (and others). Specifying yuv420p fixes playback on
iOS,as well as HTML5 video in firefox and safari (on both Win and
OSX). Also fixes internet explorer. This is as of 2015/10/29.

## FFMpegBase.output_args#if:self.bitrate > 0 {lead}
The %dk adds 'k' as a suffix so that ffmpeg treats our bitrate as in
kbps

## FFMpegBase.isAvailable#return {lead}
Ubuntu 12.04 ships a broken ffmpeg binary which we shouldn't use.
NOTE: when removed, remove the same method in AVConvBase.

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

    

## FFMpegFileWriter._args#return {lead}
Returns the command line parameters for subprocess to use
ffmpeg to create a movie using a collection of temp images

## AVConvBase {lead}
Base class of avconv information.  AVConv has identical arguments to FFMpeg.

## AVConvBase {doc}
Mixin class for avconv output.

    To be useful this must be multiply-inherited from with a
    `MovieWriterBase` sub-class.
    

## AVConvBase.isAvailable {lead}
NOTE : should be removed when the same method is removed in FFMpegBase.

## AVConvWriter#decorator:writers.register {lead}
Combine AVConv options with pipe-based writing

## AVConvWriter {doc}
Pipe-based avconv writer.

    Frames are streamed directly to avconv via a pipe and written in a single
    pass.
    

## AVConvFileWriter#decorator:writers.register {lead}
Combine AVConv options with file-based writing

## AVConvFileWriter {doc}
File-based avconv writer.

    Frames are written to temporary files on disk and then stitched
    together at the end.
    

## ImageMagickBase {lead}
Base class for animated GIFs with ImageMagick

## ImageMagickBase {doc}
Mixin class for ImageMagick output.

    To be useful this must be multiply-inherited from with a
    `MovieWriterBase` sub-class.
    

## ImageMagickBase.isAvailable#try/except:FileNotFoundError {trail}
May be raised by get_executable_info.

## ImageMagickWriter#decorator:writers.register {lead}
Combine ImageMagick options with pipe-based writing

## ImageMagickWriter {doc}
Pipe-based animated gif.

    Frames are streamed directly to ImageMagick via a pipe and written
    in a single pass.

    

## ImageMagickFileWriter#decorator:writers.register {lead}
Combine ImageMagick options with temp file-based writing

## ImageMagickFileWriter {doc}
File-based animated gif writer.

    Frames are written to temporary files on disk and then stitched
    together at the end.

    

## _included_frames {lead}
Taken directly from jakevdp's JSAnimation package at
http://github.com/jakevdp/JSAnimation

## _included_frames {doc}
frame_list should be a list of filenames

## _embedded_frames {doc}
frame_list should be a list of base64-encoded png files

## HTMLWriter.__init__#if:embed_limit is None {lead}
Save embed limit, which is given in MB

## HTMLWriter.__init__#assign:self._bytes_limit {lead}
Convert from MB to bytes

## HTMLWriter.grab_frame#if:self.embed_frames/if:self._hit_limit {lead}
Just stop processing if we hit the limit

## HTMLWriter.finish#if:self.embed_frames {lead}
save the frames to an html file

## HTMLWriter.finish#if:self.embed_frames/else/assign:fill_frames {lead}
temp names is filled by FileMovieWriter

## Animation {doc}
This class wraps the creation of an animation using matplotlib.

    It is only a base class which should be subclassed to provide
    needed behavior.

    This class is not typically used directly.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
       The figure object that is used to get draw, resize, and any
       other needed events.

    event_source : object, optional
       A class that can run a callback when desired events
       are generated, as well as be stopped and started.

       Examples include timers (see :class:`TimedAnimation`) and file
       system notifications.

    blit : bool, optional
       controls whether blitting is used to optimize drawing.  Defaults
       to ``False``.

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
        

## Animation._start#call:self._fig.canvas.mpl_disconnect {lead}
First disconnect our draw event handler

## Animation._start#assign:self._first_draw_id {trail}
So we can check on save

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

        writer : :class:`MovieWriter` or str, optional
            A `MovieWriter` instance to use or a key that identifies a
            class to use, such as 'ffmpeg'. If ``None``, defaults to
            :rc:`animation.writer` = 'ffmpeg'.

        fps : number, optional
           Frames per second in the movie. Defaults to ``None``, which will use
           the animation's specified interval to set the frames per second.

        dpi : number, optional
           Controls the dots per inch for the movie frames.  This combined with
           the figure's size in inches controls the size of the movie.  If
           ``None``, defaults to :rc:`savefig.dpi`.

        codec : str, optional
           The video codec to be used. Not all codecs are supported
           by a given :class:`MovieWriter`. If ``None``, default to
           :rc:`animation.codec` = 'h264'.

        bitrate : number, optional
           Specifies the number of bits used per second in the compressed
           movie, in kilobits per second. A higher number means a higher
           quality movie, but at the cost of increased file size. If ``None``,
           defaults to :rc:`animation.bitrate` = -1.

        extra_args : list, optional
           List of extra string arguments to be passed to the underlying movie
           utility. If ``None``, defaults to :rc:`animation.extra_args`.

        metadata : Dict[str, str], optional
           Dictionary of keys and values for metadata to include in
           the output file. Some keys that may be of use include:
           title, artist, genre, subject, copyright, srcform, comment.

        extra_anim : list, optional
           Additional `Animation` objects that should be included
           in the saved movie file. These need to be from the same
           `matplotlib.figure.Figure` instance. Also, animation frames will
           just be simply combined, so there should be a 1:1 correspondence
           between the frames from the different animations.

        savefig_kwargs : dict, optional
           Is a dictionary containing keyword arguments to be passed
           on to the `savefig` command which is called repeatedly to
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

                progress_callback =\
                    lambda i, n: print(f'Saving frame {i} of {n}')

        Notes
        -----
        *fps*, *codec*, *bitrate*, *extra_args* and *metadata* are used to
        construct a `.MovieWriter` instance and can only be passed if
        *writer* is a string.  If they are passed as non-*None* and *writer*
        is a `.MovieWriter`, a `RuntimeError` will be raised.

        

## Animation.save#if:writer is None {lead}
If the writer is None, use the rc param to find the name of the one
to use

## Animation.save#if:self._first_draw_id is not None {lead}
Need to disconnect the first draw callback, since we'll be doing
draws. Otherwise, we'll end up starting the animation.

## Animation.save#if:fps is None and hasattr(self, '_interval')/assign:fps {lead}
Convert interval in ms to frames per second

## Animation.save#if:dpi is None {lead}
Re-use the savefig DPI for ours if none is given

## Animation.save#if:isinstance(writer, str) {lead}
If we have the name of a writer, instantiate an instance of the
registered class.

## Animation.save#with:rc_context() {lead}
Create a new sequence of frames for saved data. This is different
from new_frame_seq() to give the ability to save 'live' generated
frame information to be saved later.
TODO: Right now, after closing the figure, saving a movie won't work
since GUI widgets are gone. Either need to remove extra code to
allow for this non-existent use case or find a way to make it work.

## Animation.save#with:rc_context()/with:writer.saving(self._fig, filename, dpi)/for:anim in all_anim/call:anim._init_draw {lead}
Clear the initial frame

## Animation.save#with:rc_context()/with:writer.saving(self._fig, filename, dpi)/assign:save_count_list {lead}
TODO: Currently only FuncAnimation has a save_count
      attribute. Can we generalize this to all Animations?

## Animation.save#with:rc_context()/with:writer.saving(self._fig, filename, dpi)/for:data in zip(*[a.new_saved_frame_seq() for a in all_anim])/for:anim, d in zip(all_anim, data)/call:anim._draw_next_frame {lead}
TODO: See if turning off blit is really necessary

## Animation.save#if:reconnect_first_draw {lead}
Reconnect signal for first draw if necessary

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

## Animation._init_draw#pass {lead}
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

## Animation._blit_draw#for:a in artists/if:a.axes not in bg_cache {lead}
If we haven't cached the background for this axes object, do
so now. This might not always be reliable, but it's an attempt
to automate the process.

## Animation._blit_draw#for:ax in set(updated_ax) {lead}
After rendering all the needed artists, blit each axes individually.

## Animation._blit_clear#assign:axes {lead}
Get a list of the axes that need clearing from the artists that
have been drawn. Grab the appropriate saved background from the
cache and restore.

## Animation._blit_cache {lead}
Setting up the blit requires: a cache of the background for the
axes

## Animation._handle_resize#call:self._fig.canvas.mpl_disconnect {lead}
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
        directly into the HTML5 video tag. This respects the rc parameters
        for the writer as well as the bitrate. This also makes use of the
        ``interval`` to control the speed, and uses the ``repeat``
        parameter to decide whether to loop.

        Parameters
        ----------
        embed_limit : float, optional
            Limit, in MB, of the returned animation. No animation is created
            if the limit is exceeded.
            Defaults to :rc:`animation.embed_limit` = 20.0.

        Returns
        -------
        video_tag : str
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

## Animation.to_html5_video#if:hasattr(self, '_base64_video')/if:hasattr(self, 'repeat') and self.repeat {lead}
If we're set to repeat, make it loop

## Animation.to_jshtml {doc}
Generate HTML representation of the animation

## Animation.to_jshtml#if:fps is None and hasattr(self, '_interval')/assign:fps {lead}
Convert interval in ms to frames per second

## Animation.to_jshtml#if:default_mode is None {lead}
If we're not given a default mode, choose one base on the value of
the repeat attribute

## Animation.to_jshtml#if:not hasattr(self, "_html_representation")/with:TemporaryDirectory() {lead}
Can't open a NamedTemporaryFile twice on Windows, so use a
TemporaryDirectory instead.

## Animation._repr_html_ {doc}
IPython display hook for rendering.

## TimedAnimation {doc}
:class:`Animation` subclass for time-based animation.

    A new frame is drawn every *interval* milliseconds.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
       The figure object that is used to get draw, resize, and any
       other needed events.

    interval : number, optional
       Delay between frames in milliseconds.  Defaults to 200.

    repeat_delay : number, optional
        If the animation in repeated, adds a delay in milliseconds
        before repeating the animation.  Defaults to ``None``.

    repeat : bool, optional
        Controls whether the animation should repeat when the sequence
        of frames is completed.  Defaults to ``True``.

    blit : bool, optional
        Controls whether blitting is used to optimize drawing.  Defaults
        to ``False``.

    

## TimedAnimation._interval {lead}
Store the timing information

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

## TimedAnimation._stop#call:self.event_source.remove_callback {lead}
If we stop in the middle of a loop delay (which is relatively likely
given the potential pause here, remove the loop_delay callback as
well.

## TimedAnimation._loop_delay#call:self.event_source.remove_callback {lead}
Reset the interval and change callbacks after the delay.

## ArtistAnimation {doc}
Animation using a fixed set of `Artist` objects.

    Before creating an instance, all plotting should have taken place
    and the relevant artists saved.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
       The figure object that is used to get draw, resize, and any
       other needed events.

    artists : list
        Each list entry a collection of artists that represent what
        needs to be enabled on each frame. These will be disabled for
        other frames.

    interval : number, optional
       Delay between frames in milliseconds.  Defaults to 200.

    repeat_delay : number, optional
        If the animation in repeated, adds a delay in milliseconds
        before repeating the animation.  Defaults to ``None``.

    repeat : bool, optional
        Controls whether the animation should repeat when the sequence
        of frames is completed. Defaults to ``True``.

    blit : bool, optional
        Controls whether blitting is used to optimize drawing.  Defaults
        to ``False``.

    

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

    Makes an animation by repeatedly calling a function *func*.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
       The figure object that is used to get draw, resize, and any
       other needed events.

    func : callable
       The function to call at each frame.  The first argument will
       be the next value in *frames*.   Any additional positional
       arguments can be supplied via the *fargs* parameter.

       The required signature is::

          def func(frame, *fargs) -> iterable_of_artists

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
       A function used to draw a clear frame. If not given, the
       results of drawing from the first item in the frames sequence
       will be used. This function will be called once before the
       first frame.

       The required signature is::

          def init_func() -> iterable_of_artists

       If ``blit == True``, *init_func* must return an iterable of artists
       to be re-drawn. This information is used by the blitting
       algorithm to determine which parts of the figure have to be updated.
       The return value is unused if ``blit == False`` and may be omitted in
       that case.

    fargs : tuple or None, optional
       Additional arguments to pass to each call to *func*.

    save_count : int, optional
       The number of values from *frames* to cache.

    interval : number, optional
       Delay between frames in milliseconds.  Defaults to 200.

    repeat_delay : number, optional
       If the animation in repeated, adds a delay in milliseconds
       before repeating the animation.  Defaults to *None*.

    repeat : bool, optional
       Controls whether the animation should repeat when the sequence
       of frames is completed.  Defaults to *True*.

    blit : bool, optional
       Controls whether blitting is used to optimize drawing. Note: when using
       blitting any animated artists will be drawn according to their zorder.
       However, they will be drawn on top of any previous artists, regardless
       of their zorder.  Defaults to *False*.

    cache_frame_data : bool, optional
       Controls whether frame data is cached. Defaults to *True*.
       Disabling cache might be helpful when frames contain large objects.
    

## FuncAnimation.save_count {lead}
Amount of framedata to keep around for saving movies. This is only
used if we don't know how many frames there will be: in the case
of no generator or in the case of a callable.

## FuncAnimation.__init__#if:frames is None {lead}
Set up a function that creates a new iterable when needed. If nothing
is passed in for frames, just use itertools.count, which will just
keep counting from 0. A callable passed in for frames is assumed to
be a generator. An iterable will be used as is, and anything else
will be treated as a number of frames.

## FuncAnimation.__init__#if:self.save_count is None/assign:self.save_count {lead}
If we're passed in and using the default, set save_count to 100.

## FuncAnimation.__init__#if:self.save_count is None/else/assign:self.save_count {lead}
itertools.islice returns an error when passed a numpy int instead
of a native python int (http://bugs.python.org/issue30537).
As a workaround, convert save_count to a native python int.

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

## FuncAnimation._draw_frame#if:self._cache_frame_data/call:self._save_seq.append {lead}
Save the data for potential saving of movies.

## FuncAnimation._draw_frame#assign:self._save_seq {lead}
Make sure to respect save_count (keep only the last save_count
around)

## FuncAnimation._draw_frame#assign:self._drawn_artists {lead}
Call the func with framedata and args. If blitting is desired,
func needs to return a sequence of any artists that were modified.
