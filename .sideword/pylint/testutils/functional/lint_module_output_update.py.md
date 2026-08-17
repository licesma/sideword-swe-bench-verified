---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## LintModuleOutputUpdate {doc}
Class to be used if expected output files should be updated instead of checked.

## LintModuleOutputUpdate.TestDialect {doc}
Dialect used by the csv writer.

## LintModuleOutputUpdate._check_output_text {doc}
Overwrite or remove the expected output file based on actual output.

## LintModuleOutputUpdate._check_output_text#if:not expected_output and not actual_output {lead}
Remove the file if no output is actually expected and a file exists

## LintModuleOutputUpdate._check_output_text#with:open(self._test_file.expected_output, "w", encoding="utf-8") {lead}
Write file with expected output
