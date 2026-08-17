---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _SCOPE_EXEMPT {lead}
The line/node distinction does not apply to fatal errors and reports.

## MAIN_CHECKER_NAME {lead}
You probably don't want to change the MAIN_CHECKER_NAME
This would affect rcfile generation and retro-compatibility
on all project using [MASTER] in their rcfile.

## OLD_DEFAULT_PYLINT_HOME {lead}
TODO: 3.0: Remove in 3.0 with all the surrounding code

## DELETED_MESSAGES#item:DeletedMessage("W1601", "apply-builtin")~1 {lead}
Everything until the next comment is from the
PY3K+ checker, see https://github.com/PyCQA/pylint/pull/4942

## DELETED_MESSAGES#item:DeletedMessage("W0312", "mixed-indentation") {lead}
https://github.com/PyCQA/pylint/pull/3578

## DELETED_MESSAGES#item:DeletedMessage( "C0326", "bad-whitespace", [ ("C0323", "no-space-after-operator"), ("C0324", "no-space-after-comma"), ("C0322", "no-space-before-operator"), ], ) {lead}
https://github.com/PyCQA/pylint/pull/3577

## DELETED_MESSAGES#item:DeletedMessage("C0330", "bad-continuation") {lead}
https://github.com/PyCQA/pylint/pull/3571

## DELETED_MESSAGES#item:DeletedMessage("R0921", "abstract-class-not-used") {lead}
No PR

## DELETED_MESSAGES#item:DeletedMessage("C0326", "bad-whitespace") {lead}
https://github.com/PyCQA/pylint/pull/3577

## DELETED_MESSAGES#item:DeletedMessage("W0142", "star-args") {lead}
Pylint 1.4.3

## DELETED_MESSAGES#item:DeletedMessage("W0232", "no-init") {lead}
https://github.com/PyCQA/pylint/issues/2409

## DELETED_MESSAGES#item:DeletedMessage("W0111", "assign-to-new-keyword") {lead}
https://github.com/PyCQA/pylint/pull/6421

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION {lead}
ignore some messages when emitting useless-suppression:
- cyclic-import: can show false positives due to incomplete context
- deprecated-{module, argument, class, method, decorator}:
  can cause false positives for multi-interpreter projects
  when linting with an interpreter on a lower python version

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"R0401" {trail}
cyclic-import

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"W0402" {trail}
deprecated-module

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"W1505" {trail}
deprecated-method

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"W1511" {trail}
deprecated-argument

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"W1512" {trail}
deprecated-class

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"W1513" {trail}
deprecated-decorator

## INCOMPATIBLE_WITH_USELESS_SUPPRESSION#arg:[ "R0401", "W0402", "W1505", "W1511", "W1512", "W1513", "R0801", ]/item:"R0801" {trail}
duplicate-code

## _warn_about_old_home {doc}
Warn users about the old pylint home being deprecated.

    The spam prevention mechanism is due to pylint being used in parallel by
    pre-commit, and the message being spammy in this context
    Also if you work with an old version of pylint that recreates the
    old pylint home, you can get the old message for a long time.
    

## _warn_about_old_home#if:old_home.exists() and not spam_prevention_file.exists()/if:pylint_home.exists() {lead}
Remove old spam prevention file

## _warn_about_old_home#if:old_home.exists() and not spam_prevention_file.exists()/try {lead}
Create spam prevention file for today

## _get_pylint_home {doc}
Return the pylint home.
