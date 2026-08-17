---
style: numpy
---

## ToolEvent {doc}
Event for tool manipulation (add/remove).

## ToolTriggerEvent {doc}
Event to inform that a tool has been triggered.

## ToolManagerMessageEvent {doc}

    Event carrying messages from toolmanager.

    Messages usually get displayed to the user by the toolbar.
    

## ToolManager {doc}

    Manager for actions triggered by user interactions (key press, toolbar
    clicks, ...) on a Figure.

    Attributes
    ----------
    figure : `.Figure`
    keypresslock : `~matplotlib.widgets.LockDraw`
        `.LockDraw` object to know if the `canvas` key_press_event is locked.
    messagelock : `~matplotlib.widgets.LockDraw`
        `.LockDraw` object to know if the message is available to write.
    

## ToolManager.keypresslock {lead}
to process keypress event

## ToolManager.canvas {doc}
Canvas managed by FigureManager.

## ToolManager.figure~1 {doc}
Figure that holds the canvas.

## ToolManager.set_figure {doc}

        Bind the given figure to the tools.

        Parameters
        ----------
        figure : `.Figure`
        update_tools : bool, default: True
            Force tools to update figure.
        

## ToolManager.toolmanager_connect {doc}

        Connect event with string *s* to *func*.

        Parameters
        ----------
        s : str
            The name of the event. The following events are recognized:

            - 'tool_message_event'
            - 'tool_removed_event'
            - 'tool_added_event'

            For every tool added a new event is created

            - 'tool_trigger_TOOLNAME', where TOOLNAME is the id of the tool.

        func : callable
            Callback function for the toolmanager event with signature::

                def func(event: ToolEvent) -> Any

        Returns
        -------
        cid
            The callback id for the connection. This can be used in
            `.toolmanager_disconnect`.
        

## ToolManager.toolmanager_disconnect {doc}

        Disconnect callback id *cid*.

        Example usage::

            cid = toolmanager.toolmanager_connect('tool_trigger_zoom', onpress)
            #...later
            toolmanager.toolmanager_disconnect(cid)
        

## ToolManager.message_event {doc}
Emit a `ToolManagerMessageEvent`.

## ToolManager.active_toggle {doc}
Currently toggled tools.

## ToolManager.get_tool_keymap {doc}

        Return the keymap associated with the specified tool.

        Parameters
        ----------
        name : str
            Name of the Tool.

        Returns
        -------
        list of str
            List of keys associated with the tool.
        

## ToolManager.update_keymap {doc}

        Set the keymap to associate with the specified tool.

        Parameters
        ----------
        name : str
            Name of the Tool.
        key : str or list of str
            Keys to associate with the tool.
        

## ToolManager.remove_tool {doc}

        Remove tool named *name*.

        Parameters
        ----------
        name : str
            Name of the tool.
        

## ToolManager.remove_tool#if:getattr(tool, 'toggled', False) {lead}
If it's a toggle tool and toggled, untoggle

## ToolManager.add_tool {doc}

        Add *tool* to `ToolManager`.

        If successful, adds a new event ``tool_trigger_{name}`` where
        ``{name}`` is the *name* of the tool; the event is fired every time the
        tool is triggered.

        Parameters
        ----------
        name : str
            Name of the tool, treated as the ID, has to be unique.
        tool : type
            Class of the tool to be added.  A subclass will be used
            instead if one was registered for the current canvas class.

        Notes
        -----
        args and kwargs get passed directly to the tools constructor.

        See Also
        --------
        matplotlib.backend_tools.ToolBase : The base class for tools.
        

## ToolManager.add_tool#if:isinstance(tool_obj, backend_tools.ToolToggleBase) {lead}
For toggle tools init the radio_group in self._toggled

## ToolManager.add_tool#if:isinstance(tool_obj, backend_tools.ToolToggleBase)/if:tool_obj.radio_group is None {lead}
None group is not mutually exclusive, a set is used to keep track
of all toggled tools in this group

## ToolManager.add_tool#if:isinstance(tool_obj, backend_tools.ToolToggleBase)/if:tool_obj.toggled {lead}
If initially toggled

## ToolManager._handle_toggle {doc}

        Toggle tools, need to untoggle prior to using other Toggle tool.
        Called from trigger_tool.

        Parameters
        ----------
        tool : `.ToolBase`
        sender : object
            Object that wishes to trigger the tool.
        canvasevent : Event
            Original Canvas event or None.
        data : object
            Extra data to pass to the tool when triggering.
        

## ToolManager._handle_toggle#if:radio_group is None {lead}
radio_group None is not mutually exclusive
just keep track of toggled tools in this group

## ToolManager._handle_toggle#if:self._toggled[radio_group] == tool.name {lead}
If the tool already has a toggled state, untoggle it

## ToolManager._handle_toggle#if:self._toggled[radio_group] == tool.name/elif:self._toggled[radio_group] is None {lead}
If no tool was toggled in the radio_group
toggle it

## ToolManager._handle_toggle#if:self._toggled[radio_group] == tool.name/else {lead}
Other tool in the radio_group is toggled

## ToolManager._handle_toggle#if:self._toggled[radio_group] == tool.name/else/call:self.trigger_tool {lead}
Untoggle previously toggled tool

## ToolManager._handle_toggle#assign:self._toggled[radio_group] {lead}
Keep track of the toggled tool in the radio_group

## ToolManager.trigger_tool {doc}

        Trigger a tool and emit the ``tool_trigger_{name}`` event.

        Parameters
        ----------
        name : str
            Name of the tool.
        sender : object
            Object that wishes to trigger the tool.
        canvasevent : Event
            Original Canvas event or None.
        data : object
            Extra data to pass to the tool when triggering.
        

## ToolManager.trigger_tool#call:tool.trigger/arg:sender {trail}
Actually trigger Tool.

## ToolManager.tools {doc}
A dict mapping tool name -> controlled tool.

## ToolManager.get_tool {doc}

        Return the tool object with the given name.

        For convenience, this passes tool objects through.

        Parameters
        ----------
        name : str or `.ToolBase`
            Name of the tool, or the tool itself.
        warn : bool, default: True
            Whether a warning should be emitted it no tool with the given name
            exists.

        Returns
        -------
        `.ToolBase` or None
            The tool or None if no tool with the given name exists.
        
