---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## set_config {doc}
Decorator for setting an option on the linter.

    Passing the args and kwargs back to the test function itself
    allows this decorator to be used on parameterized test cases.
    

## set_config._wrapper._forward {doc}
Set option via argparse.

## set_config._wrapper._forward#call:self.checker.open {lead}
Reopen checker in case, it may be interested in configuration change
