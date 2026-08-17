---
style: numpy
---

## <module> {doc}

The rcsetup module contains the default values and the validation code for
customization using matplotlib's rc settings.

Each rc setting is assigned a default value and a function used to validate
any attempted changes to that setting. The default values and validation
functions are defined in the rcsetup module, and are used to construct the
rcParams global object which stores the settings and is referenced throughout
matplotlib.

These default values should be consistent with the default matplotlibrc file
that actually reflects the values given here. Any additions or deletions to the
parameter set listed here should also be visited to the
:file:`matplotlibrc.template` in matplotlib's root source directory.


## <module>#import:cycler {lead}
Don't let the original cycler collide with our validating cycler

## interactive_bk {lead}
The capitalized forms are needed for ipython at present; this may
change for later versions.

## ValidateInStrings.__init__ {doc}
valid is a list of legal strings

## _listify_validator.f#if:isinstance(s, str)/try/except:Exception/if:allow_stringlist/return {lead}
Sometimes, a list of colors might be a single string
of single-letter colornames. So give that a shot.

## _listify_validator.f#if:isinstance(s, str)/elif:isinstance(s, Iterable) and not isinstance(s, Mapping) {lead}
We should allow any generic sequence type, including generators,
Numpy ndarrays, and pandas data structures.  However, unordered
sequences, such as sets, should be allowed but discouraged unless the
user desires pseudorandom behavior.

## _listify_validator.f#if:isinstance(s, str)/elif:isinstance(s, Iterable) and not isinstance(s, Mapping)/return {lead}
The condition on this list comprehension will preserve the
behavior of filtering out any empty strings (behavior was
from the original validate_stringlist()), while allowing
any non-string/text scalar values such as numbers and arrays.

## _listify_validator#try/except:AttributeError {trail}
class instance.

## validate_path_exists {doc}
If s is a path, return s, else False

## validate_bool {doc}
Convert b to a boolean or raise

## validate_bool_maybe_none {doc}
Convert b to a boolean or raise.

## validate_float {doc}
Convert s to float or raise.

## validate_float_or_None {doc}
Convert s to float, None or raise.

## validate_float_or_None#if:s is None or s == 'None' {lead}
values directly from the rc file can only be strings,
so we need to recognize the string "None" and convert
it into the object. We will be case-sensitive here to
avoid confusion between string values of 'none', which
can be a valid string value for some other parameters.

## validate_string_or_None {doc}
Convert s to string or raise.

## validate_dpi {doc}
Confirm s is string 'figure' or convert s to float or raise.

## validate_int {doc}
Convert s to int or raise.

## validate_int_or_None {doc}
Return None if s is None or return ``int(s)``, otherwise raise.

## validate_fonttype {doc}

    Confirm that this is a Postscript or PDF font type that we know how to
    convert to.
    

## validate_nseq_float.__call__ {doc}
Return a list of *n* floats or raise.

## validate_nseq_int.__call__ {doc}
Return a list of *n* ints or raise.

## validate_color_or_inherit {doc}
Return a valid color arg.

## validate_color_for_prop_cycle#if:isinstance(s, bytes) {lead}
Special-case the N-th color cycle syntax, this obviously can not
go in the color cycle.

## validate_color {doc}
Return a valid color arg.

## validate_color#assign:colorarg {lead}
If it is still valid, it must be a tuple.

## validate_color#if:s.find(',') >= 0/assign:stmp {lead}
get rid of grouping symbols

## validate_string#if:isinstance(s, str)/return {lead}
Always leave str as str and unicode as unicode

## update_savefig_format#assign:value {lead}
The old savefig.extension could also have a value of "auto", but
the new savefig.format does not.  We need to fix this here.

## validate_markevery {doc}

    Validate the markevery property of a Line2D object.

    Parameters
    ----------
    s : None, int, float, slice, length-2 tuple of ints,
        length-2 tuple of floats, list of ints

    Returns
    -------
    s : None, int, float, slice, length-2 tuple of ints,
        length-2 tuple of floats, list of ints

    

## validate_markevery#if:isinstance(s, slice) {lead}
Validate s against type slice

## validate_markevery#if:isinstance(s, tuple) {lead}
Validate s against type tuple

## validate_markevery#if:isinstance(s, tuple)/elif:isinstance(s, list) {lead}
Validate s against type list

## validate_markevery#if:isinstance(s, tuple)/elif:not isinstance(s, (float, int)) {lead}
Validate s against type float int and None

## validate_bbox#if:isinstance(s, str)/elif:s is not None/raise:ValueError {lead}
Backwards compatibility. None is equivalent to 'standard'.

## ValidateInterval {doc}

    Value must be in interval
    

## validate_hatch {doc}

    Validate a hatch pattern.
    A hatch pattern string can have any sequence of the following
    characters: ``\\ / | - + * . x o O``.

    

## cycler#for:prop, vals in pairs/call:validated.append {lead}
We will normalize the property names as well to reduce
the amount of alias handling code elsewhere.

## validate_cycler {doc}
Return a Cycler object from a string repr or the object itself.

## validate_cycler#if:isinstance(s, str)/try/if:'.__' in s.replace(' ', '') {lead}
TODO: We might want to rethink this...
While I think I have it quite locked down,
it is execution of arbitrary code without
sanitation.
Combine this with the possibility that rcparams
might come from the internet (future plans), this
could be downright dangerous.
I locked it down by only having the 'cycler()' function
available.
UPDATE: Partly plugging a security hole.
I really should have read this:
http://nedbatchelder.com/blog/201206/eval_really_is_dangerous.html
We should replace this eval with a combo of PyParsing and
ast.literal_eval()

## validate_cycler#if:isinstance(s, Cycler) {lead}
Should make sure what comes from the above eval()
is a Cycler object.

## validate_cycler#assign:checker {lead}
Not a full validation, but it'll at least normalize property names
A fuller validation would require v0.10 of cycler.

## validate_cycler#assert:len(checker) == len(cycler_inst.keys) {lead}
This is just an extra-careful check, just in case there is some
edge-case I haven't thought of.

## validate_cycler#for:prop in cycler_inst.keys~2 {lead}
Now, it should be safe to mutate this cycler

## validate_animation_writer_path#if:not isinstance(p, str) {lead}
Make sure it's a string and then figure out if the animations
are already loaded and reset the writers (which will validate
the path on next call)

## validate_animation_writer_path#if:"matplotlib.animation" in modules {lead}
set dirty, so that the next call to the registry will re-evaluate
the state.
only set dirty if already loaded. If not loaded, the load will
trigger the checks.

## _validate_named_linestyle {lead}
A validator dedicated to the named line styles, based on the items in
ls_mapper, and a list of possible strings read from Line2D.set_linestyle

## _validate_linestyle {doc}

    A validator for all possible line styles, the named ones *and*
    the on-off ink sequences.
    

## _validate_linestyle#if:isinstance(ls, (str, bytes, bytearray)) {lead}
Look first for a valid named line style, like '--' or 'solid' Also
includes bytes(-arrays) here (they all fail _validate_named_linestyle);
otherwise, if *ls* is of even-length, it will be passed to the instance
of validate_nseq_float, which will return an absurd on-off ink
sequence...

## _validate_linestyle#try {lead}
Look for an on-off ink sequence (in points) *of even length*.
Offset is set to None.

## _validate_linestyle#try/except:(ValueError, TypeError)/raise:ValueError {lead}
TypeError can be raised inside the instance of validate_nseq_float,
by wrong types passed to float(), like NoneType.

## defaultParams {lead}
a map from key -> value, converter

## defaultParams#key:datapath/item:None {trail}
handled by

## defaultParams#key:datapath/item:None {post}
_get_data_path_cached

## defaultParams#key:verbose.level {lead}
the verbosity setting

## defaultParams#key:lines.linewidth {lead}
line props

## defaultParams#key:lines.linewidth/item:1.5 {trail}
line width in points

## defaultParams#key:lines.linestyle/item:'-' {trail}
solid line

## defaultParams#key:lines.color/item:'C0' {trail}
first color in color cycle

## defaultParams#key:lines.marker/item:'None' {trail}
marker name

## defaultParams#key:lines.markerfacecolor/item:'auto' {trail}
default color

## defaultParams#key:lines.markeredgecolor/item:'auto' {trail}
default color

## defaultParams#key:lines.markersize/item:6 {trail}
markersize, in points

## defaultParams#key:lines.antialiased/item:True {trail}
antialiased (no jaggies)

## defaultParams#key:markers.fillstyle {lead}
marker props

## defaultParams#key:patch.linewidth {lead}
\# patch props

## defaultParams#key:patch.linewidth/item:1.0 {trail}
line width in points

## defaultParams#key:patch.facecolor/item:'C0' {trail}
first color in cycle

## defaultParams#key:patch.antialiased/item:True {trail}
antialiased (no jaggies)

## defaultParams#key:hatch.color {lead}
\# hatch props

## defaultParams#key:hist.bins {lead}
\# Histogram properties

## defaultParams#key:boxplot.notch {lead}
\# Boxplot properties

## defaultParams#key:font.family {lead}
\# font props

## defaultParams#key:font.family/item:['sans-serif']/item:'sans-serif' {trail}
used by text object

## defaultParams#key:font.size/item:10 {trail}
Base font size in points

## defaultParams#key:text.color {lead}
text props

## defaultParams#key:image.aspect/item:'equal' {trail}
equal, auto, a number

## defaultParams#key:image.cmap/item:'viridis' {trail}
gray, jet, etc.

## defaultParams#key:image.lut/item:256 {trail}
lookup table

## defaultParams#key:image.composite_image {lead}
Specify whether vector graphics backends will combine all images on a
set of axes into a single composite image

## defaultParams#key:contour.negative_linestyle {lead}
contour props

## defaultParams#key:errorbar.capsize {lead}
errorbar props

## defaultParams#key:axes.axisbelow {lead}
axes props

## defaultParams#key:axes.facecolor/item:'white' {trail}
background color

## defaultParams#key:axes.edgecolor/item:'black' {trail}
edge color

## defaultParams#key:axes.linewidth/item:0.8 {trail}
edge linewidth

## defaultParams#key:axes.spines.left/item:True {trail}
Set visibility of axes

## defaultParams#key:axes.spines.right/item:True {trail}
'spines', the lines

## defaultParams#key:axes.spines.bottom/item:True {trail}
around the chart

## defaultParams#key:axes.spines.top/item:True {trail}
denoting data boundary

## defaultParams#key:axes.titlesize/item:'large' {trail}
fontsize of the

## defaultParams#key:axes.titlesize/item:'large' {post}
axes title

## defaultParams#key:axes.titleweight/item:'normal' {trail}
font weight of axes title

## defaultParams#key:axes.titlepad/item:6.0 {trail}
pad from axes top to title in points

## defaultParams#key:axes.grid/item:False {trail}
display grid or not

## defaultParams#key:axes.grid.which/item:'major' {trail}
set whether the gid are by

## defaultParams#key:axes.grid.which/item:'major' {post}
default draw on 'major'
'minor' or 'both' kind of
axis locator

## defaultParams#key:axes.grid.axis/item:'both' {trail}
grid type:

## defaultParams#key:axes.grid.axis/item:'both' {post}
'x', 'y', or 'both'

## defaultParams#key:axes.labelsize/item:'medium' {trail}
fontsize of the

## defaultParams#key:axes.labelsize/item:'medium' {post}
x any y labels

## defaultParams#key:axes.labelpad/item:4.0 {trail}
space between label and axis

## defaultParams#key:axes.labelweight/item:'normal' {trail}
fontsize of the x any y labels

## defaultParams#key:axes.labelcolor/item:'black' {trail}
color of axis label

## defaultParams#key:axes.formatter.limits/item:[-7, 7]/item:-7 {post}
use scientific notation if log10
of the axis range is smaller than the
first or larger than the second

## defaultParams#key:axes.formatter.use_locale/item:False {post}
Use the current locale to format ticks

## defaultParams#key:axes.formatter.min_exponent/item:0 {trail}
minimum exponent to format in scientific notation

## defaultParams#key:axes.prop_cycle {lead}
This entry can be either a cycler object or a
string repr of a cycler-object, which gets eval()'ed
to create the object.

## defaultParams#key:axes.autolimit_mode {lead}
If 'data', axes limits are set close to the data.
If 'round_numbers' axes limits are set to the nearest round numbers.

## defaultParams#key:axes.xmargin/item:ValidateInterval(0, 1, closedmin=True, closedmax=True)/arg:closedmax {trail}
margin added to xaxis

## defaultParams#key:axes.ymargin/item:ValidateInterval(0, 1, closedmin=True, closedmax=True)/arg:closedmax {trail}
margin added to yaxis

## defaultParams#key:polaraxes.grid/item:True {trail}
display polar grid or

## defaultParams#key:polaraxes.grid/item:True {post}
not

## defaultParams#key:axes3d.grid/item:True {trail}
display 3d grid

## defaultParams#key:scatter.marker {lead}
scatter props

## defaultParams#key:date.autoformatter.year {lead}
TODO validate that these are valid datetime format strings

## defaultParams#key:legend.fancybox {lead}
legend properties

## defaultParams#key:legend.numpoints {lead}
the number of points in the legend line

## defaultParams#key:legend.scatterpoints {lead}
the number of points in the legend line for scatter

## defaultParams#key:legend.title_fontsize/item:None {post}
the relative size of legend markers vs. original

## defaultParams#key:legend.shadow/item:False {post}
whether or not to draw a frame around legend

## defaultParams#key:legend.frameon/item:True {post}
alpha value of the legend frame

## defaultParams#key:legend.borderpad {lead}
\# the following dimensions are in fraction of the font size

## defaultParams#key:legend.borderpad/item:0.4 {trail}
units are fontsize

## defaultParams#key:legend.labelspacing {lead}
the vertical space between the legend entries

## defaultParams#key:legend.handlelength {lead}
the length of the legend lines

## defaultParams#key:legend.handleheight {lead}
the length of the legend lines

## defaultParams#key:legend.handletextpad {lead}
the space between the legend line and legend text

## defaultParams#key:legend.borderaxespad {lead}
the border between the axes and legend edge

## defaultParams#key:legend.columnspacing {lead}
the border between the axes and legend edge

## defaultParams#key:xtick.top {lead}
tick properties

## defaultParams#key:xtick.top/item:False {trail}
draw ticks on the top side

## defaultParams#key:xtick.bottom/item:True {trail}
draw ticks on the bottom side

## defaultParams#key:xtick.labeltop/item:False {trail}
draw label on the top

## defaultParams#key:xtick.labelbottom/item:True {trail}
draw label on the bottom

## defaultParams#key:xtick.major.size/item:3.5 {trail}
major xtick size in points

## defaultParams#key:xtick.minor.size/item:2 {trail}
minor xtick size in points

## defaultParams#key:xtick.major.width/item:0.8 {trail}
major xtick width in points

## defaultParams#key:xtick.minor.width/item:0.6 {trail}
minor xtick width in points

## defaultParams#key:xtick.major.pad/item:3.5 {trail}
distance to label in points

## defaultParams#key:xtick.minor.pad/item:3.4 {trail}
distance to label in points

## defaultParams#key:xtick.color/item:'black' {trail}
color of the xtick labels

## defaultParams#key:xtick.minor.visible/item:False {trail}
visibility of the x axis minor ticks

## defaultParams#key:xtick.minor.top/item:True {trail}
draw x axis top minor ticks

## defaultParams#key:xtick.minor.bottom/item:True {trail}
draw x axis bottom minor ticks

## defaultParams#key:xtick.major.top/item:True {trail}
draw x axis top major ticks

## defaultParams#key:xtick.major.bottom/item:True {trail}
draw x axis bottom major ticks

## defaultParams#key:xtick.labelsize {lead}
fontsize of the xtick labels

## defaultParams#key:xtick.direction/item:'out' {trail}
direction of xticks

## defaultParams#key:ytick.left/item:True {trail}
draw ticks on the left side

## defaultParams#key:ytick.right/item:False {trail}
draw ticks on the right side

## defaultParams#key:ytick.labelleft/item:True {trail}
draw tick labels on the left side

## defaultParams#key:ytick.labelright/item:False {trail}
draw tick labels on the right side

## defaultParams#key:ytick.major.size/item:3.5 {trail}
major ytick size in points

## defaultParams#key:ytick.minor.size/item:2 {trail}
minor ytick size in points

## defaultParams#key:ytick.major.width/item:0.8 {trail}
major ytick width in points

## defaultParams#key:ytick.minor.width/item:0.6 {trail}
minor ytick width in points

## defaultParams#key:ytick.major.pad/item:3.5 {trail}
distance to label in points

## defaultParams#key:ytick.minor.pad/item:3.4 {trail}
distance to label in points

## defaultParams#key:ytick.color/item:'black' {trail}
color of the ytick labels

## defaultParams#key:ytick.minor.visible/item:False {trail}
visibility of the y axis minor ticks

## defaultParams#key:ytick.minor.left/item:True {trail}
draw y axis left minor ticks

## defaultParams#key:ytick.minor.right/item:True {trail}
draw y axis right minor ticks

## defaultParams#key:ytick.major.left/item:True {trail}
draw y axis left major ticks

## defaultParams#key:ytick.major.right/item:True {trail}
draw y axis right major ticks

## defaultParams#key:ytick.labelsize {lead}
fontsize of the ytick labels

## defaultParams#key:ytick.direction/item:'out' {trail}
direction of yticks

## defaultParams#key:grid.color/item:'#b0b0b0' {trail}
grid color

## defaultParams#key:grid.linestyle/item:'-' {trail}
solid

## defaultParams#key:grid.linewidth/item:0.8 {trail}
in points

## defaultParams#key:figure.titlesize {lead}
\# figure props
figure title

## defaultParams#key:figure.figsize {lead}
figure size in inches: width by height

## defaultParams#key:figure.dpi/item:100 {trail}
DPI

## defaultParams#key:figure.constrained_layout.use {lead}
do constrained_layout.

## defaultParams#key:figure.constrained_layout.hspace {lead}
wspace and hspace are fraction of adjacent subplots to use
for space.  Much smaller than above because we don't need
room for the text.

## defaultParams#key:figure.constrained_layout.h_pad {lead}
This is a buffer around the axes in inches.  This is 3pts.

## defaultParams#key:savefig.dpi {lead}
\# Saving figure's properties

## defaultParams#key:savefig.dpi/item:'figure' {trail}
DPI

## defaultParams#key:savefig.format {lead}
value checked by backend at runtime

## defaultParams#key:savefig.bbox {lead}
options are 'tight', or 'standard'. 'standard' validates to None.

## defaultParams#key:savefig.directory {lead}
default directory in savefig dialog box

## defaultParams#key:tk.window_focus {lead}
Maintain shell focus for TkAgg

## defaultParams#key:ps.papersize {lead}
Set the papersize/type

## defaultParams#key:ps.usedistiller {lead}
use ghostscript or xpdf to distill ps output

## defaultParams#key:ps.distiller.res/item:6000 {trail}
dpi

## defaultParams#key:ps.fonttype/item:3 {trail}
3 (Type3) or 42 (Truetype)

## defaultParams#key:pdf.compression {lead}
compression level from 0 to 9; 0 to disable

## defaultParams#key:pdf.inheritcolor {lead}
ignore any color-setting commands from the frontend

## defaultParams#key:pdf.use14corefonts {lead}
use only the 14 PDF core fonts embedded in every PDF viewing application

## defaultParams#key:pdf.fonttype/item:3 {trail}
3 (Type3) or 42 (Truetype)

## defaultParams#key:pgf.debug/item:False {trail}
output debug information

## defaultParams#key:pgf.texsystem {lead}
choose latex application for creating pdf files (xelatex/lualatex)

## defaultParams#key:pgf.rcfonts {lead}
use matplotlib rc settings for font configuration

## defaultParams#key:pgf.preamble {lead}
provide a custom preamble for the latex process

## defaultParams#key:svg.image_inline {lead}
write raster image data directly into the svg file

## defaultParams#key:svg.fonttype {lead}
True to save all characters as paths in the SVG

## defaultParams#key:docstring.hardcopy {lead}
set this when you want to generate hardcopy docstring

## defaultParams#key:agg.path.chunksize/item:0 {trail}
0 to disable chunking;

## defaultParams#key:keymap.fullscreen {lead}
key-mappings (multi-character mappings should be a list/tuple)

## defaultParams#key:examples.directory {lead}
sample data

## defaultParams#key:animation.html {lead}
Animation settings

## defaultParams#key:animation.embed_limit {lead}
Limit, in MB, of size of base64 encoded animation in HTML
(i.e. IPython notebook)

## defaultParams#key:animation.frame_format {lead}
Controls image format when frames are written to disk

## defaultParams#key:animation.html_args {lead}
Additional arguments for HTML writer

## defaultParams#key:animation.ffmpeg_path {lead}
Path to ffmpeg binary. If just binary name, subprocess uses $PATH.

## defaultParams#key:animation.ffmpeg_args {lead}
Additional arguments for ffmpeg movie writer (using pipes)

## defaultParams#key:animation.avconv_path {lead}
Path to AVConv binary. If just binary name, subprocess uses $PATH.

## defaultParams#key:animation.avconv_args {lead}
Additional arguments for avconv movie writer (using pipes)

## defaultParams#key:animation.avconv_args/item:[] {post}
Path to convert binary. If just binary name, subprocess uses $PATH.

## defaultParams#key:animation.convert_path/item:'convert' {post}
Additional arguments for convert movie writer (using pipes)

## defaultParams#key:_internal.classic_mode {lead}
Classic (pre 2.0) compatibility mode
This is used for things that are hard to make backward compatible
with a sane rcParam alone.  This does *not* turn on classic mode
altogether.  For that use `matplotlib.style.use('classic')`.
