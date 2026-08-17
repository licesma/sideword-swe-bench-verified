---
style: plain
---

## <module> {doc}

The rcsetup module contains the validation code for customization using
Matplotlib's rc settings.

Each rc setting is assigned a function used to validate any attempted changes
to that setting.  The validation functions are defined in the rcsetup module,
and are used to construct the rcParams global object which stores the settings
and is referenced throughout Matplotlib.

The default values of the rc settings are set in the default matplotlibrc file.
Any additions or deletions to the parameter set listed here should also be
propagated to the :file:`matplotlibrc.template` in Matplotlib's root source
directory.


## <module>#import:cycler {lead}
Don't let the original cycler collide with our validating cycler

## interactive_bk {lead}
The capitalized forms are needed for ipython at present; this may
change for later versions.

## ValidateInStrings.__init__ {doc}
*valid* is a list of legal strings.

## _listify_validator.f#if:isinstance(s, str)/try/except:Exception/if:allow_stringlist/assign:val {lead}
Sometimes, a list of colors might be a single string
of single-letter colornames. So give that a shot.

## _listify_validator.f#if:isinstance(s, str)/elif:np.iterable(s) and not isinstance(s, (set, frozenset)) {lead}
Allow any ordered sequence type -- generators, np.ndarray, pd.Series
-- but not sets, whose iteration order is non-deterministic.

## _listify_validator.f#if:isinstance(s, str)/elif:np.iterable(s) and not isinstance(s, (set, frozenset))/assign:val {lead}
The condition on this list comprehension will preserve the
behavior of filtering out any empty strings (behavior was
from the original validate_stringlist()), while allowing
any non-string/text scalar values such as numbers and arrays.

## _listify_validator#try/except:AttributeError {trail}
class instance.

## validate_bool {doc}
Convert b to ``bool`` or raise.

## validate_dpi {doc}
Confirm s is string 'figure' or convert s to float or raise.

## _make_type_validator {doc}

    Return a validator that converts inputs to *cls* or raises (and possibly
    allows ``None`` as well).
    

## _validate_pathlike#if:isinstance(s, (str, os.PathLike))/return {lead}
Store value as str because savefig.directory needs to distinguish
between "" (cwd) and "." (cwd, but gets updated by user selections).

## validate_fonttype {doc}

    Confirm that this is a Postscript or PDF font type that we know how to
    convert to.
    

## validate_color_or_inherit {doc}
Return a valid color arg.

## validate_color_for_prop_cycle#if:isinstance(s, str) and re.match("^C[0-9]$", s) {lead}
N-th color cycle syntax can't go into the color cycle.

## validate_color#try {lead}
If it is still valid, it must be a tuple (as a string from matplotlibrc).

## validate_fontweight#if:s in weights {lead}
Note: Historically, weights have been case-sensitive in Matplotlib

## validate_fontstretch#if:s in stretchvalues {lead}
Note: Historically, stretchvalues have been case-sensitive in Matplotlib

## _validate_named_linestyle {lead}
A validator dedicated to the named line styles, based on the items in
ls_mapper, and a list of possible strings read from Line2D.set_linestyle

## _validate_linestyle#if:isinstance(ls, str)/try~1 {trail}
Look first for a valid named line style, like '--' or 'solid'.

## _validate_linestyle#if:isinstance(ls, str)/try~2/assign:ls/arg:ls {trail}
Parsing matplotlibrc.

## _validate_linestyle#if:isinstance(ls, str)/try~2/except:(SyntaxError, ValueError)/pass {trail}
Will error with the ValueError at the end.

## _validate_linestyle._is_iterable_not_string_like#return {lead}
Explicitly exclude bytes/bytearrays so that they are not
nonsensically interpreted as sequences of numbers (codepoints).

## _validate_linestyle#if:_is_iterable_not_string_like(ls)/if:len(ls) == 2 and _is_iterable_not_string_like(ls[1])/assign:offset, onoff {lead}
(offset, (on, off, on, off, ...))

## _validate_linestyle#if:_is_iterable_not_string_like(ls)/if:len(ls) == 2 and _is_iterable_not_string_like(ls[1])/else/assign:offset {lead}
For backcompat: (on, off, on, off, ...); the offset is implicit.

## validate_markevery#if:isinstance(s, (slice, float, int, type(None))) {lead}
Validate s against type slice float int and None

## validate_markevery#if:isinstance(s, tuple) {lead}
Validate s against type tuple

## validate_markevery#if:isinstance(s, list) {lead}
Validate s against type list

## validate_bbox#if:isinstance(s, str)/elif:s is not None/raise:ValueError {lead}
Backwards compatibility. None is equivalent to 'standard'.

## _range_validators {lead}
Slightly nicer (internal) API.

## cycler#for:prop, vals in pairs/call:validated.append {lead}
We will normalize the property names as well to reduce
the amount of alias handling code elsewhere.

## validate_cycler {doc}
Return a Cycler object from a string repr or the object itself.

## validate_cycler#if:isinstance(s, str)/try {lead}
TODO: We might want to rethink this...
While I think I have it quite locked down, it is execution of
arbitrary code without sanitation.
Combine this with the possibility that rcparams might come from the
internet (future plans), this could be downright dangerous.
I locked it down by only having the 'cycler()' function available.
UPDATE: Partly plugging a security hole.
I really should have read this:
https://nedbatchelder.com/blog/201206/eval_really_is_dangerous.html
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

## _ignorecase {doc}
A marker class indicating that a list-of-str is case-insensitive.

## _validators {lead}
Mapping of rcParams to validators.
Converters given as lists or _ignorecase are converted to ValidateInStrings
immediately below.
The rcParams defaults are defined in matplotlibrc.template, which gets copied
to matplotlib/mpl-data/matplotlibrc by the setup script.

## _validators#key:lines.linewidth {lead}
line props

## _validators#key:lines.linewidth {trail}
line width in points

## _validators#key:lines.linestyle {trail}
solid line

## _validators#key:lines.color {trail}
first color in color cycle

## _validators#key:lines.marker {trail}
marker name

## _validators#key:lines.markerfacecolor {trail}
default color

## _validators#key:lines.markeredgecolor {trail}
default color

## _validators#key:lines.markersize {trail}
markersize, in points

## _validators#key:lines.antialiased {trail}
antialiased (no jaggies)

## _validators#key:markers.fillstyle {lead}
marker props

## _validators#key:pcolor.shading {lead}
\# pcolor(mesh) props:

## _validators#key:patch.linewidth {lead}
\# patch props

## _validators#key:patch.linewidth {trail}
line width in points

## _validators#key:patch.facecolor {trail}
first color in cycle

## _validators#key:patch.antialiased {trail}
antialiased (no jaggies)

## _validators#key:hatch.color {lead}
\# hatch props

## _validators#key:hist.bins {lead}
\# Histogram properties

## _validators#key:boxplot.notch {lead}
\# Boxplot properties

## _validators#key:font.family {lead}
\# font props

## _validators#key:font.family {trail}
used by text object

## _validators#key:font.size {trail}
Base font size in points

## _validators#key:text.color {lead}
text props

## _validators#key:image.aspect {trail}
equal, auto, a number

## _validators#key:image.cmap {trail}
gray, jet, etc.

## _validators#key:image.lut {trail}
lookup table

## _validators#key:image.composite_image {lead}
Specify whether vector graphics backends will combine all images on a
set of axes into a single composite image

## _validators#key:contour.negative_linestyle {lead}
contour props

## _validators#key:errorbar.capsize {lead}
errorbar props

## _validators#key:xaxis.labellocation {lead}
axis props
alignment of x/y axis title

## _validators#key:axes.axisbelow {lead}
axes props

## _validators#key:axes.facecolor {trail}
background color

## _validators#key:axes.edgecolor {trail}
edge color

## _validators#key:axes.linewidth {trail}
edge linewidth

## _validators#key:axes.spines.left {trail}
Set visibility of axes spines,

## _validators#key:axes.spines.right {trail}
i.e., the lines around the chart

## _validators#key:axes.spines.bottom {trail}
denoting data boundary.

## _validators#key:axes.titlesize {trail}
axes title fontsize

## _validators#key:axes.titlelocation/item:"left" {trail}
axes title alignment

## _validators#key:axes.titleweight {trail}
axes title font weight

## _validators#key:axes.titlecolor {trail}
axes title font color

## _validators#key:axes.titley {lead}
title location, axes units, None means auto

## _validators#key:axes.titlepad {lead}
pad from axes top decoration to title in points

## _validators#key:axes.grid {trail}
display grid or not

## _validators#key:axes.grid.which/item:"minor" {trail}
which grids are drawn

## _validators#key:axes.grid.axis/item:"x" {trail}
grid type

## _validators#key:axes.labelsize {trail}
fontsize of x & y labels

## _validators#key:axes.labelpad {trail}
space between label and axis

## _validators#key:axes.labelweight {trail}
fontsize of x & y labels

## _validators#key:axes.labelcolor {trail}
color of axis label

## _validators#key:axes.formatter.limits {lead}
use scientific notation if log10 of the axis range is smaller than the
first or larger than the second

## _validators#key:axes.formatter.use_locale {lead}
use current locale to format ticks

## _validators#key:axes.formatter.min_exponent {lead}
minimum exponent to format in scientific notation

## _validators#key:axes.prop_cycle {lead}
This entry can be either a cycler object or a string repr of a
cycler-object, which gets eval()'ed to create the object.

## _validators#key:axes.autolimit_mode {lead}
If "data", axes limits are set close to the data.
If "round_numbers" axes limits are set to the nearest round numbers.

## _validators#key:axes.xmargin {trail}
margin added to xaxis

## _validators#key:axes.ymargin {trail}
margin added to yaxis

## _validators#key:axes.zmargin {trail}
margin added to zaxis

## _validators#key:polaraxes.grid {trail}
display polar grid or not

## _validators#key:axes3d.grid {trail}
display 3d grid

## _validators#key:axes3d.xaxis.panecolor {trail}
3d background pane

## _validators#key:axes3d.yaxis.panecolor {trail}
3d background pane

## _validators#key:axes3d.zaxis.panecolor {trail}
3d background pane

## _validators#key:scatter.marker {lead}
scatter props

## _validators#key:date.interval_multiples {lead}
for auto date locator, choose interval_multiples

## _validators#key:legend.fancybox {lead}
legend properties

## _validators#key:legend.numpoints {lead}
the number of points in the legend line

## _validators#key:legend.scatterpoints {lead}
the number of points in the legend line for scatter

## _validators#key:legend.labelcolor {lead}
color of the legend

## _validators#key:legend.markerscale {lead}
the relative size of legend markers vs. original

## _validators#key:legend.frameon {lead}
whether or not to draw a frame around legend

## _validators#key:legend.framealpha {lead}
alpha value of the legend frame

## _validators#key:legend.borderpad {lead}
\# the following dimensions are in fraction of the font size

## _validators#key:legend.borderpad {trail}
units are fontsize

## _validators#key:legend.labelspacing {lead}
the vertical space between the legend entries

## _validators#key:legend.handlelength {lead}
the length of the legend lines

## _validators#key:legend.handleheight {lead}
the length of the legend lines

## _validators#key:legend.handletextpad {lead}
the space between the legend line and legend text

## _validators#key:legend.borderaxespad {lead}
the border between the axes and legend edge

## _validators#key:legend.columnspacing {lead}
the border between the axes and legend edge

## _validators#key:xtick.top {lead}
tick properties

## _validators#key:xtick.top {trail}
draw ticks on top side

## _validators#key:xtick.bottom {trail}
draw ticks on bottom side

## _validators#key:xtick.labeltop {trail}
draw label on top

## _validators#key:xtick.labelbottom {trail}
draw label on bottom

## _validators#key:xtick.major.size {trail}
major xtick size in points

## _validators#key:xtick.minor.size {trail}
minor xtick size in points

## _validators#key:xtick.major.width {trail}
major xtick width in points

## _validators#key:xtick.minor.width {trail}
minor xtick width in points

## _validators#key:xtick.major.pad {trail}
distance to label in points

## _validators#key:xtick.minor.pad {trail}
distance to label in points

## _validators#key:xtick.color {trail}
color of xticks

## _validators#key:xtick.labelcolor {trail}
color of xtick labels

## _validators#key:xtick.minor.visible {trail}
visibility of minor xticks

## _validators#key:xtick.minor.top {trail}
draw top minor xticks

## _validators#key:xtick.minor.bottom {trail}
draw bottom minor xticks

## _validators#key:xtick.major.top {trail}
draw top major xticks

## _validators#key:xtick.major.bottom {trail}
draw bottom major xticks

## _validators#key:xtick.labelsize {trail}
fontsize of xtick labels

## _validators#key:xtick.direction/item:"out" {trail}
direction of xticks

## _validators#key:ytick.left {trail}
draw ticks on left side

## _validators#key:ytick.right {trail}
draw ticks on right side

## _validators#key:ytick.labelleft {trail}
draw tick labels on left side

## _validators#key:ytick.labelright {trail}
draw tick labels on right side

## _validators#key:ytick.major.size {trail}
major ytick size in points

## _validators#key:ytick.minor.size {trail}
minor ytick size in points

## _validators#key:ytick.major.width {trail}
major ytick width in points

## _validators#key:ytick.minor.width {trail}
minor ytick width in points

## _validators#key:ytick.major.pad {trail}
distance to label in points

## _validators#key:ytick.minor.pad {trail}
distance to label in points

## _validators#key:ytick.color {trail}
color of yticks

## _validators#key:ytick.labelcolor {trail}
color of ytick labels

## _validators#key:ytick.minor.visible {trail}
visibility of minor yticks

## _validators#key:ytick.minor.left {trail}
draw left minor yticks

## _validators#key:ytick.minor.right {trail}
draw right minor yticks

## _validators#key:ytick.major.left {trail}
draw left major yticks

## _validators#key:ytick.major.right {trail}
draw right major yticks

## _validators#key:ytick.labelsize {trail}
fontsize of ytick labels

## _validators#key:ytick.direction/item:"out" {trail}
direction of yticks

## _validators#key:grid.color {trail}
grid color

## _validators#key:grid.linestyle {trail}
solid

## _validators#key:grid.linewidth {trail}
in points

## _validators#key:figure.titlesize {lead}
\# figure props
figure title

## _validators#key:figure.labelsize {lead}
figure labels

## _validators#key:figure.figsize {lead}
figure size in inches: width by height

## _validators#key:figure.constrained_layout.use {trail}
run constrained_layout?

## _validators#key:figure.constrained_layout.hspace {lead}
wspace and hspace are fraction of adjacent subplots to use for space.
Much smaller than above because we don't need room for the text.

## _validators#key:figure.constrained_layout.h_pad {lead}
buffer around the axes, in inches.

## _validators#key:savefig.dpi {lead}
\# Saving figure's properties

## _validators#key:savefig.bbox {trail}
"tight", or "standard" (= None)

## _validators#key:savefig.directory {lead}
default directory in savefig dialog box

## _validators#key:tk.window_focus {trail}
Maintain shell focus for TkAgg

## _validators#key:ps.papersize {lead}
Set the papersize/type

## _validators#key:ps.usedistiller {lead}
use ghostscript or xpdf to distill ps output

## _validators#key:ps.distiller.res {trail}
dpi

## _validators#key:ps.fonttype {trail}
3 (Type3) or 42 (Truetype)

## _validators#key:pdf.compression {trail}
0-9 compression level; 0 to disable

## _validators#key:pdf.inheritcolor {trail}
skip color setting commands

## _validators#key:pdf.use14corefonts {lead}
use only the 14 PDF core fonts embedded in every PDF viewing application

## _validators#key:pdf.fonttype {trail}
3 (Type3) or 42 (Truetype)

## _validators#key:pgf.texsystem/item:"xelatex" {trail}
latex variant used

## _validators#key:pgf.rcfonts {trail}
use mpl's rc settings for font config

## _validators#key:pgf.preamble {trail}
custom LaTeX preamble

## _validators#key:svg.image_inline {lead}
write raster image data into the svg file

## _validators#key:svg.fonttype/item:"none" {trail}
save text as text ("none") or "paths"

## _validators#key:docstring.hardcopy {lead}
set this when you want to generate hardcopy docstring

## _validators#key:agg.path.chunksize {trail}
0 to disable chunking

## _validators#key:keymap.fullscreen {lead}
key-mappings (multi-character mappings should be a list/tuple)

## _validators#key:keymap.quit_all {trail}
e.g.: "W", "cmd+W", "Q"

## _validators#key:animation.html {lead}
Animation settings

## _validators#key:animation.embed_limit {lead}
Limit, in MB, of size of base64 encoded animation in HTML
(i.e. IPython notebook)

## _validators#key:animation.frame_format {lead}
Controls image format when frames are written to disk

## _validators#key:animation.ffmpeg_path {lead}
Path to ffmpeg binary. If just binary name, subprocess uses $PATH.

## _validators#key:animation.ffmpeg_args {lead}
Additional arguments for ffmpeg movie writer (using pipes)

## _validators#key:animation.ffmpeg_args {post}
Path to convert binary. If just binary name, subprocess uses $PATH.

## _validators#key:animation.convert_path {post}
Additional arguments for convert movie writer (using pipes)

## _validators#key:_internal.classic_mode {lead}
Classic (pre 2.0) compatibility mode
This is used for things that are hard to make backward compatible
with a sane rcParam alone.  This does *not* turn on classic mode
altogether.  For that use `matplotlib.style.use("classic")`.

## _hardcoded_defaults {lead~1}
Defaults not inferred from matplotlibrc.template...

## _hardcoded_defaults#key:_internal.classic_mode {lead}
... because they are private:

## _hardcoded_defaults {lead~2}
... because they are deprecated:
No current deprecations.
backend is handled separately when constructing rcParamsDefault.
