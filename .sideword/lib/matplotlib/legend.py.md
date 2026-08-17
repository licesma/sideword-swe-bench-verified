---
style: numpy
---

## <module> {doc}

The legend module defines the Legend class, which is responsible for
drawing legends associated with axes and/or figures.

.. important::

    It is unlikely that you would ever create a Legend instance manually.
    Most users would normally create a legend via the `~.Axes.legend`
    function. For more details on legends there is also a :doc:`legend guide
    </tutorials/intermediate/legend_guide>`.

The `Legend` class is a container of legend handles and legend texts.

The legend handler map specifies how to create legend handles from artists
(lines, patches, etc.) in the axes or figures. Default legend handlers are
defined in the :mod:`~matplotlib.legend_handler` module. While not all artist
types are covered by the default legend handlers, custom legend handlers can be
defined to support arbitrary objects.

See the :doc:`legend guide </tutorials/intermediate/legend_guide>` for more
information.


## DraggableLegend.__init__ {doc}

        Wrapper around a `.Legend` to support mouse dragging.

        Parameters
        ----------
        legend : `.Legend`
            The `.Legend` instance to wrap.
        use_blit : bool, optional
            Use blitting for faster image composition. For details see
            :ref:`func-animation`.
        update : {'loc', 'bbox'}, optional
            If "loc", update the *loc* parameter of the legend upon finalizing.
            If "bbox", update the *bbox_to_anchor* parameter.
        

## DraggableLegend._update_loc#if:bbox.width == 0 or bbox.height == 0 {lead}
if bbox has zero width or height, the transformation is
ill-defined. Fall back to the default bbox_to_anchor.

## Legend {doc}

    Place a legend on the axes at location loc.
    

## Legend.codes {lead}
'best' is only implemented for axes legends

## Legend.__init__#param:numpoints {trail}
number of points in the legend line

## Legend.__init__#param:markerscale {trail}
relative size of legend markers vs. original

## Legend.__init__#param:markerfirst {trail}
left/right ordering of legend marker and label

## Legend.__init__#param:reverse {trail}
reverse ordering of legend marker and label

## Legend.__init__#param:scatterpoints {trail}
number of scatter points

## Legend.__init__#param:prop {trail}
properties for the legend texts

## Legend.__init__#param:fontsize {trail}
keyword to set font size directly

## Legend.__init__#param:labelcolor {trail}
keyword to set the text color

## Legend.__init__#param:borderpad {lead}
spacing & pad defined as a fraction of the font-size

## Legend.__init__#param:borderpad {trail}
whitespace inside the legend border

## Legend.__init__#param:labelspacing {trail}
vertical space between the legend entries

## Legend.__init__#param:handlelength {trail}
length of the legend handles

## Legend.__init__#param:handleheight {trail}
height of the legend handles

## Legend.__init__#param:handletextpad {trail}
pad between the legend handle and text

## Legend.__init__#param:borderaxespad {trail}
pad between the axes and legend border

## Legend.__init__#param:columnspacing {trail}
spacing between columns

## Legend.__init__#param:ncols {trail}
number of columns

## Legend.__init__#param:mode {trail}
horizontal distribution of columns: None or "expand"

## Legend.__init__#param:fancybox {trail}
True: fancy box, False: rounded box, None: rcParam

## Legend.__init__#param:title {trail}
legend title

## Legend.__init__#param:title_fontsize {trail}
legend title font size

## Legend.__init__#param:framealpha {trail}
set frame alpha

## Legend.__init__#param:edgecolor {trail}
frame patch edgecolor

## Legend.__init__#param:facecolor {trail}
frame patch facecolor

## Legend.__init__#param:bbox_to_anchor {trail}
bbox to which the legend will be anchored

## Legend.__init__#param:bbox_transform {trail}
transform for the bbox

## Legend.__init__#param:frameon {trail}
draw frame

## Legend.__init__#param:title_fontproperties {trail}
properties for the legend title

## Legend.__init__#param:alignment {trail}
control the alignment within the legend box

## Legend.__init__#param:ncol {trail}
synonym for ncols (backward compatibility)

## Legend.__init__#param:draggable {trail}
whether the legend can be dragged with the mouse

## Legend.__init__ {doc}

        Parameters
        ----------
        parent : `~matplotlib.axes.Axes` or `.Figure`
            The artist that contains the legend.

        handles : list of `.Artist`
            A list of Artists (lines, patches) to be added to the legend.

        labels : list of str
            A list of labels to show next to the artists. The length of handles
            and labels should be the same. If they are not, they are truncated
            to the length of the shorter list.

        Other Parameters
        ----------------
        %(_legend_kw_doc)s

        Attributes
        ----------
        legend_handles
            List of `.Artist` objects added as legend entries.

            .. versionadded:: 3.7

        Notes
        -----
        Users can specify any arbitrary location for the legend using the
        *bbox_to_anchor* keyword argument. *bbox_to_anchor* can be a
        `.BboxBase` (or derived there from) or a tuple of 2 or 4 floats.
        See `set_bbox_to_anchor` for more detail.

        The legend location can be specified by setting *loc* with a tuple of
        2 floats, which is interpreted as the lower-left corner of the legend
        in the normalized axes coordinate.
        

## Legend.__init__#import:matplotlib.axes {lead}
local import only to avoid circularity

## Legend._custom_handler_map {lead}
: A dictionary with the extra handler mappings for this Legend
: instance.

## Legend.__init__#assign:_lab, _hand {lead}
trim handles and labels if illegal label...

## Legend.__init__#if:scatteryoffsets is None {lead}
introduce y-offset for handles of the scatter plot

## Legend._legend_box {lead}
_legend_box is a VPacker instance that contains all
legend items and will be initialized from _init_legend_box()
method.

## Legend._outside_loc {lead}
handle outside legends:

## Legend.__init__#if:isinstance(loc, str)/if:loc.split()[0] == 'outside'/assign:loc {lead}
strip outside:

## Legend.__init__#if:isinstance(loc, str)/if:loc.split()[0] == 'outside'/assign:self._outside_loc~1 {lead}
strip "center" at the beginning

## Legend.__init__#if:isinstance(loc, str)/if:loc.split()[0] == 'outside'/assign:self._outside_loc~2 {lead}
strip first

## Legend.__init__#if:isinstance(loc, str)/if:loc.split()[0] == 'outside'/if:len(locs) > 1 and locs[0] in ('right', 'left')/if:locs[0] != 'center' {lead}
locs doesn't accept "left upper", etc, so swap

## Legend.__init__#if:isinstance(loc, str)/assign:loc {lead}
check that loc is in acceptable strings

## Legend.__init__#if:facecolor is None {lead}
We use FancyBboxPatch to draw a legend frame. The location
and size of the box will be updated during the drawing time.

## Legend.legendPatch#arg:alpha {lead}
If shadow is used, default to alpha=1 (#8943).

## Legend.legendPatch#arg:boxstyle {lead}
The width and height of the legendPatch will be set (in draw())
to the length that includes the padding. Thus we set pad=0 here.

## Legend.__init__#call:self._init_legend_box {lead}
init with null renderer

## Legend.__init__#assign:self._loc_used_default~2 {trail}
ignore changes done by _set_loc

## Legend.__init__#if:title_fontsize is not None and title_fontproperties is not None {lead}
figure out title font properties:

## Legend.__init__#assign:color_getters {lead~1}
set the text color

## Legend.__init__#assign:color_getters {lead~2}
getter function depends on line or patch

## Legend._set_artist_props {doc}

        Set the boilerplate props for artists added to axes.
        

## Legend._set_artist_props#if:self.isaxes/assign:a.axes {lead}
a.set_axes(self.axes)

## Legend._set_loc#assign:self._loc_used_default {lead}
find_offset function will be provided to _legend_box and
_legend_box will draw itself at the location of the return
value of the find_offset.

## Legend.set_ncols {doc}
Set the number of columns.

## Legend._findoffset {doc}
Helper function to locate the legend.

## Legend._findoffset#if:self._loc == 0 {trail}
"best".

## Legend._findoffset#if:self._loc == 0/elif:self._loc in Legend.codes.values() {trail}
Fixed location.

## Legend._findoffset#if:self._loc == 0/else {trail}
Axes or figure coordinates.

## Legend.draw#if:not self.get_visible() {lead}
docstring inherited

## Legend.draw#if:self._mode in ["expand"] {lead}
if mode == fill, set the width of the legend_box to the
width of the parent (minus pads)

## Legend.draw#assign:bbox {lead}
update the location and size of the legend. This needs to
be done in any case to clip the figure right.

## Legend._default_handler_map {lead}
_default_handler_map defines the default mapping between plot
elements and the legend handlers.

## Legend.get_default_handler_map#decorator:classmethod {lead}
(get|set|update)_default_handler_maps are public interfaces to
modify the default handler map.

## Legend.get_default_handler_map {doc}
Return the global default handler map, shared by all legends.

## Legend.set_default_handler_map {doc}
Set the global default handler map, shared by all legends.

## Legend.update_default_handler_map {doc}
Update the global default handler map, shared by all legends.

## Legend.get_legend_handler_map {doc}
Return this legend instance's handler map.

## Legend.get_legend_handler {doc}

        Return a legend handler from *legend_handler_map* that
        corresponds to *orig_handler*.

        *legend_handler_map* should be a dictionary object (that is
        returned by the get_legend_handler_map method).

        It first checks if the *orig_handle* itself is a key in the
        *legend_handler_map* and return the associated value.
        Otherwise, it checks for each of the classes in its
        method-resolution-order. If no matching key is found, it
        returns ``None``.
        

## Legend.get_legend_handler#try/except:(TypeError, KeyError) {trail}
TypeError if unhashable.

## Legend._init_legend_box {doc}

        Initialize the legend_box. The legend_box is an instance of
        the OffsetBox, which is packed with legend handles and
        texts. Once packed, their location is calculated during the
        drawing time.
        

## Legend._init_legend_box#assign:text_list {lead}
legend_box is a HPacker, horizontally packed with columns.
Each column is a VPacker, vertically packed with legend items.
Each legend item is a HPacker packed with:
- handlebox: a DrawingArea which contains the legend handle.
- labelbox: a TextArea which contains the legend text.

## Legend._init_legend_box#assign:text_list {trail}
the list of text instances

## Legend._init_legend_box#assign:handle_list {trail}
the list of handle instances

## Legend._init_legend_box#assign:descent {lead}
The approximate height and descent of text. These values are
only used for plotting the legend handle.

## Legend._init_legend_box#assign:descent {trail}
heuristic.

## Legend._init_legend_box#assign:height {post}
each handle needs to be drawn inside a box of (x, y, w, h) =
(0, -descent, width, height).  And their coordinates should
be given in the display coordinates.

## Legend._init_legend_box#assign:legend_handler_map {lead}
The transformation of each handle will be automatically set
to self.get_transform(). If the artist does not use its
default transform (e.g., Collections), you need to
manually set their transform to the self.get_transform().

## Legend._init_legend_box#for:orig_handle, label in zip(handles, labels)/if:handler is None/call:handle_list.append {lead}
No handle for this artist, so we just defer to None.

## Legend._init_legend_box#for:orig_handle, label in zip(handles, labels)/if:handler is None/else/call:handle_list.append {lead}
Create the artist for the legend which represents the
original artist/handle.

## Legend._init_legend_box#for:handles_and_labels_column in filter( len, np.array_split(handles_and_labels, self._ncols)) {lead}
array_split splits n handles_and_labels into ncols columns, with the
first n%ncols columns having an extra entry.  filter(len, ...)
handles the case where n < ncols: the last ncols-n columns are empty
and get filtered out.

## Legend._init_legend_box#for:handles_and_labels_column in filter( len, np.array_split(handles_and_labels, self._ncols))/assign:itemboxes {lead}
pack handlebox and labelbox into itembox

## Legend._init_legend_box#for:handles_and_labels_column in filter( len, np.array_split(handles_and_labels, self._ncols))/assign:alignment {lead}
pack columnbox

## Legend._auto_legend_data {doc}

        Return display coordinates for hit testing for "best" positioning.

        Returns
        -------
        bboxes
            List of bounding boxes of all patches.
        lines
            List of `.Path` corresponding to each line.
        offsets
            List of (x, y) offsets of all collection.
        

## Legend._auto_legend_data#assert:self.isaxes {trail}
always holds, as this is only called internally

## Legend.get_children#return {lead}
docstring inherited

## Legend.get_frame {doc}
Return the `~.patches.Rectangle` used to frame the legend.

## Legend.get_lines {doc}
Return the list of `~.lines.Line2D`\s in the legend.

## Legend.get_patches {doc}
Return the list of `~.patches.Patch`\s in the legend.

## Legend.get_texts {doc}
Return the list of `~.text.Text`\s in the legend.

## Legend.set_alignment {doc}

        Set the alignment of the legend title and the box of entries.

        The entries are aligned as a single block, so that markers always
        lined up.

        Parameters
        ----------
        alignment : {'center', 'left', 'right'}.

        

## Legend.get_alignment {doc}
Get the alignment value of the legend box

## Legend.set_title {doc}

        Set legend title and title style.

        Parameters
        ----------
        title : str
            The legend title.

        prop : `.font_manager.FontProperties` or `str` or `pathlib.Path`
            The font properties of the legend title.
            If a `str`, it is interpreted as a fontconfig pattern parsed by
            `.FontProperties`.  If a `pathlib.Path`, it is interpreted as the
            absolute path to a font file.

        

## Legend.get_title {doc}
Return the `.Text` instance for the legend title.

## Legend.get_window_extent#if:renderer is None {lead}
docstring inherited

## Legend.get_tightbbox#return {lead}
docstring inherited

## Legend.get_frame_on {doc}
Get whether the legend box patch is drawn.

## Legend.set_frame_on {doc}

        Set whether the legend box patch is drawn.

        Parameters
        ----------
        b : bool
        

## Legend.draw_frame {trail}
Backcompat alias.

## Legend.get_bbox_to_anchor {doc}
Return the bbox that the legend will be anchored to.

## Legend.set_bbox_to_anchor {doc}

        Set the bbox that the legend will be anchored to.

        Parameters
        ----------
        bbox : `~matplotlib.transforms.BboxBase` or tuple
            The bounding box can be specified in the following ways:

            - A `.BboxBase` instance
            - A tuple of ``(left, bottom, width, height)`` in the given
              transform (normalized axes coordinate if None)
            - A tuple of ``(left, bottom)`` where the width and height will be
              assumed to be zero.
            - *None*, to remove the bbox anchoring, and use the parent bbox.

        transform : `~matplotlib.transforms.Transform`, optional
            A transform to apply to the bounding box. If not specified, this
            will use a transform to the bounding box of the parent.
        

## Legend._get_anchored_bbox {doc}

        Place the *bbox* inside the *parentbbox* according to a given
        location code. Return the (x, y) coordinate of the bbox.

        Parameters
        ----------
        loc : int
            A location code in range(1, 11). This corresponds to the possible
            values for ``self._loc``, excluding "best".
        bbox : `~matplotlib.transforms.Bbox`
            bbox to be placed, in display coordinates.
        parentbbox : `~matplotlib.transforms.Bbox`
            A parent box which will contain the bbox, in display coordinates.
        

## Legend._find_best_position {doc}

        Determine the best location to place the legend.

        *consider* is a list of ``(x, y)`` pairs to consider as a potential
        lower-left corner of the legend. All are display coords.
        

## Legend._find_best_position#assert:self.isaxes {trail}
always holds, as this is only called internally

## Legend._find_best_position#for:idx, (l, b) in enumerate(consider)/assign:badness~2 {lead}
XXX TODO: If markers are present, it would be good to take them
into account when checking vertex overlaps in the next line.

## Legend._find_best_position#for:idx, (l, b) in enumerate(consider)/call:candidates.append {lead}
Include the index to favor lower codes in case of a tie.

## Legend.set_draggable {doc}

        Enable or disable mouse dragging support of the legend.

        Parameters
        ----------
        state : bool
            Whether mouse dragging is enabled.
        use_blit : bool, optional
            Use blitting for faster image composition. For details see
            :ref:`func-animation`.
        update : {'loc', 'bbox'}, optional
            The legend parameter to be changed when dragged:

            - 'loc': update the *loc* parameter of the legend
            - 'bbox': update the *bbox_to_anchor* parameter of the legend

        Returns
        -------
        `.DraggableLegend` or *None*
            If *state* is ``True`` this returns the `.DraggableLegend` helper
            instance. Otherwise this returns *None*.
        

## Legend.get_draggable {doc}
Return ``True`` if the legend is draggable, ``False`` otherwise.

## _get_legend_handles {lead}
Helper functions to parse legend arguments for both `figure.legend` and
`axes.legend`:

## _get_legend_handles {doc}
Yield artists that can be used as handles in a legend.

## _get_legend_handles#for:ax in axs/if:hasattr(ax, 'parasites') {lead}
support parasite axes:

## _get_legend_handles_labels {doc}
Return handles and labels for legend.

## _parse_legend_args {doc}

    Get the handles and labels from the calls to either ``figure.legend``
    or ``axes.legend``.

    The parser is a bit involved because we support::

        legend()
        legend(labels)
        legend(handles, labels)
        legend(labels=labels)
        legend(handles=handles)
        legend(handles=handles, labels=labels)

    The behavior for a mixture of positional and keyword handles and labels
    is undefined and issues a warning.

    Parameters
    ----------
    axs : list of `.Axes`
        If handles are not given explicitly, the artists in these Axes are
        used as handles.
    *args : tuple
        Positional parameters passed to ``legend()``.
    handles
        The value of the keyword argument ``legend(handles=...)``, or *None*
        if that keyword argument was not used.
    labels
        The value of the keyword argument ``legend(labels=...)``, or *None*
        if that keyword argument was not used.
    **kwargs
        All other keyword arguments passed to ``legend()``.

    Returns
    -------
    handles : list of `.Artist`
        The legend handles.
    labels : list of str
        The legend labels.
    extra_args : tuple
        *args* with positional handles and labels removed.
    kwargs : dict
        *kwargs* with keywords handles and labels removed.

    

## _parse_legend_args#if:handles and labels {lead}
if got both handles and labels as kwargs, make same length

## _parse_legend_args#if:handles and labels/elif:labels is not None and handles is None/assign:handles {lead}
Get as many handles as there are labels.

## _parse_legend_args#if:handles and labels/elif:len(args) == 0 {lead}
No arguments - automatically detect labels and handles.

## _parse_legend_args#if:handles and labels/elif:len(args) == 1 {lead}
One argument. User defined labels - automatic handle detection.

## _parse_legend_args#if:handles and labels/elif:len(args) == 1/assign:handles {lead}
Get as many handles as there are labels.

## _parse_legend_args#if:handles and labels/elif:len(args) >= 2 {lead}
Two arguments:
  * user defined handles and labels
