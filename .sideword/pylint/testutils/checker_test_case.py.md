---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## CheckerTestCase {doc}
A base testcase class for unit testing individual checker classes.

## CheckerTestCase.CHECKER_CLASS {lead}
TODO: Figure out way to type this as type[BaseChecker] while also
setting self.checker correctly.

## CheckerTestCase.assertNoMessages {doc}
Assert that no messages are added by the given method.

## CheckerTestCase.assertAddsMessages {doc}
Assert that exactly the given method adds the given messages.

        The list of messages must exactly match *all* the messages added by the
        method. Additionally, we check to see whether the args in each message can
        actually be substituted into the message string.

        Using the keyword argument `ignore_position`, all checks for position
        arguments (line, col_offset, ...) will be skipped. This can be used to
        just test messages for the correct node.
        

## CheckerTestCase.assertAddsMessages#for:expected_msg, gotten_msg in zip(messages, got)/if:ignore_position/continue {lead}
Do not check for line, col_offset etc...

## CheckerTestCase.assertAddsMessages#for:expected_msg, gotten_msg in zip(messages, got)/if:PY38_PLUS and not IS_PYPY or PY39_PLUS/if:not expected_msg.end_line == gotten_msg.end_line {lead}
TODO: 3.0: Remove deprecated missing arguments and remove the warning

## CheckerTestCase.walk {doc}
Recursive walk on the given node.
