---
style: plain
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## <module> {doc}
Callback actions for various options.

## _CallbackAction {doc}
Custom callback action.

## _DoNothingAction {doc}
Action that just passes.

    This action is used to allow pre-processing of certain options
    without erroring when they are then processed again by argparse.
    

## _ExtendAction {doc}
Action that adds the value to a pre-existing list.

    It is directly copied from the stdlib implementation which is only available
    on 3.8+.
    

## _AccessRunObjectAction {doc}
Action that has access to the Run object.

## _MessageHelpAction {doc}
Display the help message of a message.

## _ListMessagesAction {doc}
Display all available messages.

## _ListMessagesEnabledAction {doc}
Display all enabled messages.

## _ListCheckGroupsAction {doc}
Display all the check groups that pylint knows about.

## _ListConfidenceLevelsAction {doc}
Display all the confidence levels that pylint knows about.

## _ListExtensionsAction {doc}
Display all extensions under pylint.extensions.

## _FullDocumentationAction {doc}
Display the full documentation.

## _GenerateRCFileAction {doc}
Generate a pylintrc file.

## _GenerateRCFileAction.__call__#with:warnings.catch_warnings() {lead}
TODO: 2.14: Deprecate this after discussion about this removal has been completed.

## _GenerateConfigFileAction {doc}
Generate a .toml format configuration file.

## _ErrorsOnlyModeAction {doc}
Turn on errors-only mode.

    Error mode:
        * disable all but error messages
        * disable the 'miscellaneous' checker which can be safely deactivated in
          debug
        * disable reports
        * do not save execution information
    

## _LongHelpAction {doc}
Display the long help message.

## _LongHelpAction.__call__#assign:self.run.linter._arg_parser.epilog {lead}
Add extra info as epilog to the help message

## _AccessLinterObjectAction {doc}
Action that has access to the Linter object.

## _DisableAction {doc}
Callback action for disabling a message.

## _EnableAction {doc}
Callback action for enabling a message.

## _OutputFormatAction {doc}
Callback action for setting the output format.
