---
style: plain
---

## <module> {doc}
Helper plugin for pytester; should not be loaded on its own.

## <module>#import:typing~1 {lead}
This plugin contains assertions used by pytester. pytester cannot
contain them itself, since it is imported by the `pytest` module,
hence cannot be subject to assertion rewriting, which requires a
module to not be already imported.

## assert_outcomes {doc}
Assert that the specified outcomes appear with the respective
    numbers (0 means it didn't occur) in the text output from a test run.
