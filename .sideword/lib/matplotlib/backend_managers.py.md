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
    figure : `Figure`
    keypresslock : `widgets.LockDraw`
        `LockDraw` object to know if the `canvas` key_press_event is locked
    messagelock : `widgets.LockDraw`
        `LockDraw` object to know if the message is available to write
    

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
        update_tools : bool
            Force tools to update figure
        

## ToolManager.toolmanager_connect {doc}

        Connect event with string *s* to *func*.

        Parameters
        ----------
        s : String
            Name of the event

            The following events are recognized

            - 'tool_message_event'
            - 'tool_removed_event'
            - 'tool_added_event'

            For every tool added a new event is created

            - 'tool_trigger_TOOLNAME`
              Where TOOLNAME is the id of the tool.

        func : function
            Function to be called with signature
            def func(event)
        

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

        Get the keymap associated with the specified tool.

        Parameters
        ----------
        name : string
            Name of the Tool

        Returns
        -------
        list : list of keys associated with the Tool
        

## ToolManager.update_keymap {doc}

        Set the keymap to associate with the specified tool.

        Parameters
        ----------
        name : string
            Name of the Tool
        keys : keys to associate with the Tool
        

## ToolManager.remove_tool {doc}

        Remove tool named *name*.

        Parameters
        ----------
        name : string
            Name of the Tool
        

## ToolManager.remove_tool#if:getattr(tool, 'toggled', False) {lead}
If is a toggle tool and toggled, untoggle

## ToolManager.add_tool {doc}

        Add *tool* to `ToolManager`.

        If successful, adds a new event ``tool_trigger_{name}`` where
        ``{name}`` is the *name* of the tool; the event is fired everytime the
        tool is triggered.

        Parameters
        ----------
        name : str
            Name of the tool, treated as the ID, has to be unique.
        tool : class_like, i.e. str or type
            Reference to find the class of the Tool to added.

        Notes
        -----
        args and kwargs get passed directly to the tools constructor.

        See Also
        --------
        matplotlib.backend_tools.ToolBase : The base class for tools.
        

## ToolManager.add_tool#if:isinstance(tool_obj, tools.ToolToggleBase) {lead}
For toggle tools init the radio_group in self._toggled

## ToolManager.add_tool#if:isinstance(tool_obj, tools.ToolToggleBase)/if:tool_obj.radio_group is None {lead}
None group is not mutually exclusive, a set is used to keep track
of all toggled tools in this group

## ToolManager.add_tool#if:isinstance(tool_obj, tools.ToolToggleBase)/if:tool_obj.toggled {lead}
If initially toggled

## ToolManager._handle_toggle {doc}

        Toggle tools, need to untoggle prior to using other Toggle tool.
        Called from trigger_tool.

        Parameters
        ----------
        tool : Tool object
        sender : object
            Object that wishes to trigger the tool
        canvasevent : Event
            Original Canvas event or None
        data : Object
            Extra data to pass to the tool when triggering
        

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

## ToolManager._get_cls_to_instantiate#if:isinstance(callback_class, str) {lead}
Find the class that corresponds to the tool

## ToolManager._get_cls_to_instantiate#if:isinstance(callback_class, str)/if:callback_class in globals() {lead}
FIXME: make more complete searching structure

## ToolManager.trigger_tool {doc}

        Trigger a tool and emit the ``tool_trigger_{name}`` event.

        Parameters
        ----------
        name : string
            Name of the tool
        sender : object
            Object that wishes to trigger the tool
        canvasevent : Event
            Original Canvas event or None
        data : Object
            Extra data to pass to the tool when triggering
        

## ToolManager._trigger_tool {doc}
Actually trigger a tool.

## ToolManager._trigger_tool#call:tool.trigger {lead}
Important!!!
This is where the Tool object gets triggered

## ToolManager.tools {doc}
A dict mapping tool name -> controlled tool.

## ToolManager.get_tool {doc}

        Return the tool object, also accepts the actual tool for convenience.

        Parameters
        ----------
        name : str, ToolBase
            Name of the tool, or the tool itself
        warn : bool, optional
            If this method should give warnings.
        
