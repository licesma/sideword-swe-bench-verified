---
style: plain
---

## <module> {doc}

============
Tool Manager
============

This example demonstrates how to

* modify the Toolbar
* create tools
* add tools
* remove tools

using `matplotlib.backend_managers.ToolManager`.


## ListTools {doc}
List all the tools controlled by the `ToolManager`.

## ListTools.default_keymap {trail}
keyboard shortcut

## GroupHideTool {doc}
Show lines with a given gid.

## <module>#call:fig.canvas.manager.toolmanager.add_tool~1 {lead}
Add the custom tools that we created

## <module>#call:fig.canvas.manager.toolbar.add_tool~1 {lead}
Add an existing tool to new group `foo`.
It can be added as many times as we want

## <module>#call:fig.canvas.manager.toolmanager.remove_tool {lead}
Remove the forward button

## <module>#call:fig.canvas.manager.toolbar.add_tool~2 {lead}
To add a custom tool to the toolbar at specific location inside
the navigation group
