---
style: numpy
---

## <module> {doc}

Abstract base classes define the primitives for Tools.
These tools are used by `matplotlib.backend_managers.ToolManager`

:class:`ToolBase`
    Simple stateless tool

:class:`ToolToggleBase`
    Tool that has two states, only one Toggle tool can be
    active at any given time for the same
    `matplotlib.backend_managers.ToolManager`


## Cursors {trail}
Must subclass int for the macOS backend.

## Cursors {doc}
Backend-independent cursor types.

## cursors {trail}
Backcompat.

## _tool_registry {lead}
_tool_registry, _register_tool_class, and _find_tool_class implement a
mechanism through which ToolManager.add_tool can determine whether a subclass
of the requested tool class has been registered (either for the current
canvas class or for a parent class), in which case that tool subclass will be
instantiated instead.  This is the mechanism used e.g. to allow different
GUI backends to implement different specializations for ConfigureSubplots.

## _register_tool_class {doc}
Decorator registering *tool_cls* as a tool class for *canvas_cls*.

## _find_tool_class {doc}
Find a subclass of *tool_cls* registered for *canvas_cls*.

## _views_positions {lead}
Views positions tool

## ToolBase {doc}

    Base tool class.

    A base tool, only implements `trigger` method or no method at all.
    The tool is instantiated by `matplotlib.backend_managers.ToolManager`.
    

## ToolBase.figure~1 {doc}
The Figure affected by this tool, or None.

## ToolBase._make_classic_style_pseudo_toolbar {doc}

        Return a placeholder object with a single `canvas` attribute.

        This is useful to reuse the implementations of tools already provided
        by the classic Toolbars.
        

## ToolBase.trigger {doc}

        Called when this tool gets used.

        This method is called by `.ToolManager.trigger_tool`.

        Parameters
        ----------
        event : `.Event`
            The canvas event that caused this tool to be called.
        sender : object
            Object that requested the tool to be triggered.
        data : object
            Extra data.
        

## ToolBase.destroy {doc}

        Destroy the tool.

        This method is called by `.ToolManager.remove_tool`.
        

## ToolToggleBase {doc}

    Toggleable tool.

    Every time it is triggered, it switches between enable and disable.

    Parameters
    ----------
    ``*args``
        Variable length argument to be used by the Tool.
    ``**kwargs``
        `toggled` if present and True, sets the initial state of the Tool
        Arbitrary keyword arguments to be consumed by the Tool
    

## ToolToggleBase.trigger {doc}
Calls `enable` or `disable` based on `toggled` value.

## ToolToggleBase.enable {doc}

        Enable the toggle tool.

        `trigger` calls this method when `toggled` is False.
        

## ToolToggleBase.disable {doc}

        Disable the toggle tool.

        `trigger` call this method when `toggled` is True.

        This can happen in different circumstances.

        * Click on the toolbar tool button.
        * Call to `matplotlib.backend_managers.ToolManager.trigger_tool`.
        * Another `ToolToggleBase` derived tool is triggered
          (from the same `.ToolManager`).
        

## ToolToggleBase.toggled {doc}
State of the toggled tool.

## ToolToggleBase.set_figure#if:toggled~1/if:self.figure/else/assign:self._toggled {lead}
if no figure the internal state is not changed
we change it here so next call to trigger will change it back

## ToolToggleBase.set_figure#if:toggled~2/if:figure/else/assign:self._toggled {lead}
if there is no figure, trigger won't change the internal
state we change it back

## SetCursorBase {doc}

    Change to the current cursor while inaxes.

    This tool, keeps track of all `ToolToggleBase` derived tools, and calls
    `set_cursor` when a tool gets triggered.
    

## SetCursorBase.__init__#for:tool in self.toolmanager.tools.values() {lead}
process current tools

## SetCursorBase._add_tool {doc}
Set the cursor when the tool is triggered.

## SetCursorBase._add_tool_cbk {doc}
Process every newly added tool.

## SetCursorBase.set_cursor {doc}

        Set the cursor.
        

## ToolSetCursor {lead}
This exists solely for deprecation warnings; remove with
SetCursorBase.set_cursor.

## ToolCursorPosition {doc}

    Send message with the current pointer position.

    This tool runs in the background reporting the position of the cursor.
    

## ToolCursorPosition.send_message {doc}
Call `matplotlib.backend_managers.ToolManager.message_event`.

## RubberbandBase {doc}
Draw and remove a rubberband.

## RubberbandBase.trigger {doc}
Call `draw_rubberband` or `remove_rubberband` based on data.

## RubberbandBase.draw_rubberband {doc}

        Draw rubberband.

        This method must get implemented per backend.
        

## RubberbandBase.remove_rubberband {doc}

        Remove rubberband.

        This method should get implemented per backend.
        

## ToolQuit {doc}
Tool to call the figure manager destroy method.

## ToolQuitAll {doc}
Tool to call the figure manager destroy method.

## ToolGrid {doc}
Tool to toggle the major grids of the figure.

## ToolGrid.trigger#with:cbook._setattr_cm(event, key=sentinel), mpl.rc_context({'keymap.grid': sentinel}) {lead}
Trigger grid switching by temporarily setting :rc:`keymap.grid`
to a unique key and sending an appropriate event.

## ToolMinorGrid {doc}
Tool to toggle the major and minor grids of the figure.

## ToolMinorGrid.trigger#with:cbook._setattr_cm(event, key=sentinel), mpl.rc_context({'keymap.grid_minor': sentinel}) {lead}
Trigger grid switching by temporarily setting :rc:`keymap.grid_minor`
to a unique key and sending an appropriate event.

## ToolFullScreen {doc}
Tool to toggle full screen.

## AxisScaleBase {doc}
Base Tool to toggle between linear and logarithmic.

## ToolYScale {doc}
Tool to toggle between linear and logarithmic scales on the Y axis.

## ToolXScale {doc}
Tool to toggle between linear and logarithmic scales on the X axis.

## ToolViewsPositions {doc}

    Auxiliary Tool to handle changes in views and positions.

    Runs in the background and should get used by all the tools that
    need to access the figure's history of views and positions, e.g.

    * `ToolZoom`
    * `ToolPan`
    * `ToolHome`
    * `ToolBack`
    * `ToolForward`
    

## ToolViewsPositions.add_figure {doc}
Add the current figure to the stack of views and positions.

## ToolViewsPositions.add_figure#if:figure not in self.views/call:self.push_current {lead}
Define Home

## ToolViewsPositions.add_figure#if:figure not in self.views/call:figure.add_axobserver {lead}
Make sure we add a home view for new axes as they're added

## ToolViewsPositions.clear {doc}
Reset the axes stack.

## ToolViewsPositions.update_view {doc}

        Update the view limits and position for each axes from the current
        stack position. If any axes are present in the figure that aren't in
        the current stack position, use the home view limits for those axes and
        don't update *any* positions.
        

## ToolViewsPositions.update_view#if:set(all_axes).issubset(pos)/for:a in all_axes/call:a._set_position~1 {lead}
Restore both the original and modified positions

## ToolViewsPositions.push_current {doc}

        Push the current view limits and position onto their respective stacks.
        

## ToolViewsPositions._axes_pos {doc}

        Return the original and modified positions for the specified axes.

        Parameters
        ----------
        ax : matplotlib.axes.Axes
            The `.Axes` to get the positions for.

        Returns
        -------
        original_position, modified_position
            A tuple of the original and modified positions.
        

## ToolViewsPositions.update_home_views {doc}

        Make sure that ``self.home_views`` has an entry for all axes present
        in the figure.
        

## ToolViewsPositions.home {doc}
Recall the first view and position from the stack.

## ToolViewsPositions.back {doc}
Back one step in the stack of views and positions.

## ToolViewsPositions.forward {doc}
Forward one step in the stack of views and positions.

## ViewsPositionsBase {doc}
Base class for `ToolHome`, `ToolBack` and `ToolForward`.

## ToolHome {doc}
Restore the original view limits.

## ToolBack {doc}
Move back up the view limits stack.

## ToolForward {doc}
Move forward in the view lim stack.

## ConfigureSubplotsBase {doc}
Base tool for the configuration of subplots.

## SaveFigureBase {doc}
Base tool for figure saving.

## ZoomPanBase {doc}
Base class for `ToolZoom` and `ToolPan`.

## ZoomPanBase.scrollthresh {trail}
.5 second scroll threshold

## ZoomPanBase.enable {doc}
Connect press/release events and lock the canvas.

## ZoomPanBase.disable {doc}
Release the canvas and disconnect press/release events.

## ZoomPanBase.scroll_zoom#if:event.inaxes is None {lead}
https://gist.github.com/tacaswell/3144287

## ZoomPanBase.scroll_zoom#if:event.button == 'up'/assign:scl {lead}
deal with zoom in

## ZoomPanBase.scroll_zoom#if:event.button == 'up'/elif:event.button == 'down'/assign:scl {lead}
deal with zoom out

## ZoomPanBase.scroll_zoom#if:event.button == 'up'/else/assign:scl {lead}
deal with something that should never happen

## ZoomPanBase.scroll_zoom#if:(time.time()-self.lastscroll) < self.scrollthresh {lead}
If last scroll was done within the timing threshold, delete the
previous view

## ZoomPanBase.scroll_zoom#call:self.figure.canvas.draw_idle {trail}
force re-draw

## ToolZoom {doc}
A Tool for zooming using a rectangle selector.

## ToolZoom._press {doc}
Callback for mouse button presses in zoom-to-rectangle mode.

## ToolZoom._press#if:self._ids_zoom {lead}
If we're already in the middle of a zoom, pressing another
button works to "cancel"

## ToolZoom._mouse_move {doc}
Callback for mouse moves in zoom-to-rectangle mode.

## ToolZoom._release {doc}
Callback for mouse button releases in zoom-to-rectangle mode.

## ToolZoom._release#for:cur_xypress in self._xypress/if:abs(x - lastx) < 5 or abs(y - lasty) < 5 {lead}
ignore singular clicks - 5 pixels is a threshold

## ToolZoom._release#for:cur_xypress in self._xypress/assign:twinx {lead}
detect twinx, twiny axes and avoid double zooming

## ToolPan {doc}
Pan axes with left mouse, zoom with right.

## ToolPan._mouse_move#for:a, _ind in self._xypress/call:a.drag_pan {lead}
safer to use the recorded button at the _press than current
button: # multiple button can get pressed during motion...

## ToolHelpBase.format_shortcut {doc}

        Convert a shortcut string from the notation used in rc config to the
        standard notation for displaying shortcuts, e.g. 'ctrl+a' -> 'Ctrl+A'.
        

## ToolCopyToClipboardBase {doc}
Tool to copy the figure to the clipboard.

## add_tools_to_manager {doc}

    Add multiple tools to a `.ToolManager`.

    Parameters
    ----------
    toolmanager : `.backend_managers.ToolManager`
        Manager to which the tools are added.
    tools : {str: class_like}, optional
        The tools to add in a {name: tool} dict, see
        `.backend_managers.ToolManager.add_tool` for more info.
    

## add_tools_to_container {doc}

    Add multiple tools to the container.

    Parameters
    ----------
    container : Container
        `.backend_bases.ToolContainerBase` object that will get the tools
        added.
    tools : list, optional
        List in the form ``[[group1, [tool1, tool2 ...]], [group2, [...]]]``
        where the tools ``[tool1, tool2, ...]`` will display in group1.
        See `.backend_bases.ToolContainerBase.add_tool` for details.
    
