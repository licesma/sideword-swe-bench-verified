---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
All alphanumeric unicode character are allowed in Python but due
to similarities in how they look they can be confused.

See: https://peps.python.org/pep-0672/#confusing-features

The following checkers are intended to make users are aware of these issues.


## NonAsciiNameChecker {doc}
A strict name checker only allowing ASCII.

    Note: This check only checks Names, so it ignores the content of
          docstrings and comments!
    

## NonAsciiNameChecker.msgs#key:W2402 {lead}
First %s will always be "file"

## NonAsciiNameChecker.msgs#key:W2402/item:"Some editors don't support non-ASCII file names properly. " "Even though Python supports UTF-8 files since Python 3.5 this isn't " "recommended for interoperability. Further reading:\n" "- https://peps.python.org/pep-0489/#export-hook-name\n" "- https://peps.python.org/pep-0672/#confusing-features\n" "- https://bugs.python.org/issue20485" {lead}
Some = PyCharm at the time of writing didn't display the non_ascii_name_loł
files and had big troubles with git.
Probably only a bug shows the problem quite good.
That's also why this is a warning and not only a convention!

## NonAsciiNameChecker.msgs#key:C2403 {lead}
First %s will always be "module"

## NonAsciiNameChecker._check_name {doc}
Check whether a name is using non-ASCII characters.

## NonAsciiNameChecker._check_name#if:name is None/return {lead}
For some nodes i.e. *kwargs from a dict, the name will be empty

## NonAsciiNameChecker._check_name#if:not str(name).isascii()/if:node_type == "file" {lead}
Some node types have customized messages

## NonAsciiNameChecker.visit_functiondef#assign:arguments {lead}
Check argument names

## NonAsciiNameChecker.visit_functiondef#if:arguments.posonlyargs {lead}
Check position only arguments

## NonAsciiNameChecker.visit_functiondef#if:arguments.args {lead}
Check "normal" arguments

## NonAsciiNameChecker.visit_functiondef#if:arguments.kwonlyargs {lead}
Check key word only arguments

## NonAsciiNameChecker.visit_assignname {doc}
Check module level assigned names.

## NonAsciiNameChecker.visit_assignname#assign:frame {lead}
The NameChecker from which this Checker originates knows a lot of different
versions of variables, i.e. constants, inline variables etc.
To simplify we use only `variable` here, as we don't need to apply different
rules to different types of variables.

## NonAsciiNameChecker.visit_assignname#if:isinstance(frame, nodes.FunctionDef)/if:node.parent in frame.body/call:self._check_name {lead}
Only perform the check if the assignment was done in within the body
of the function (and not the function parameter definition
(will be handled in visit_functiondef)
or within a decorator (handled in visit_call)

## NonAsciiNameChecker.visit_assignname#if:isinstance(frame, nodes.FunctionDef)/else/call:self._check_name {lead}
Possibilities here:
- isinstance(node.assign_type(), nodes.Comprehension) == inlinevar
- isinstance(frame, nodes.Module) == variable (constant?)
- some other kind of assignment missed but still most likely a variable

## NonAsciiNameChecker.visit_call {doc}
Check if the used keyword args are correct.
