---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## MultiReporter {doc}
Reports messages and layouts in plain text.

## MultiReporter.name {post}
Note: do not register this reporter with linter.register_reporter as it is
      not intended to be used directly like a regular reporter, but is
      instead used to implement the
      `--output-format=json:somefile.json,colorized`
      multiple output formats feature

## MultiReporter.out~2 {doc}
MultiReporter doesn't have its own output.

        This method is only provided for API parity with BaseReporter
        and should not be called with non-None values for 'output'.
        

## MultiReporter.handle_message {doc}
Handle a new message triggered on the current file.

## MultiReporter.writeln {doc}
Write a line in the output buffer.

## MultiReporter.display_reports {doc}
Display results encapsulated in the layout tree.

## MultiReporter.display_messages {doc}
Hook for displaying the messages of the reporter.

## MultiReporter.on_set_current_module {doc}
Hook called when a module starts to be analysed.

## MultiReporter.on_close {doc}
Hook called when a module finished analyzing.
