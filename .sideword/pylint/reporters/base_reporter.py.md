---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## BaseReporter {doc}
Base class for reporters.

    symbols: show short symbolic names for messages.
    

## BaseReporter.path_strip_prefix {lead}
Build the path prefix to strip to get relative paths

## BaseReporter.handle_message {doc}
Handle a new message triggered on the current file.

## BaseReporter.set_output {doc}
Set output stream.

## BaseReporter.set_output#call:warn {lead}
TODO: 3.0: Remove deprecated method

## BaseReporter.writeln {doc}
Write a line in the output buffer.

## BaseReporter.display_reports {doc}
Display results encapsulated in the layout tree.

## BaseReporter._display {doc}
Display the layout.

## BaseReporter.display_messages {doc}
Hook for displaying the messages of the reporter.

        This will be called whenever the underlying messages
        needs to be displayed. For some reporters, it probably
        doesn't make sense to display messages as soon as they
        are available, so some mechanism of storing them could be used.
        This method can be implemented to display them after they've
        been aggregated.
        

## BaseReporter.on_set_current_module {lead}
Event callbacks

## BaseReporter.on_set_current_module {doc}
Hook called when a module starts to be analysed.

## BaseReporter.on_close {doc}
Hook called when a module finished analyzing.
