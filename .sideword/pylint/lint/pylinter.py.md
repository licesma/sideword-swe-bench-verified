---
style: sphinx
---

## <module> {lead}
Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
For details: https://github.com/PyCQA/pylint/blob/main/LICENSE
Copyright (c) https://github.com/PyCQA/pylint/blob/main/CONTRIBUTORS.txt

## _read_stdin#assert:isinstance(sys.stdin, TextIOWrapper) {lead}
See https://github.com/python/typeshed/pull/5623 for rationale behind assertion

## MSGS {lead}
Python Linter class #########################################################

## PyLinter {doc}
Lint Python modules using external checkers.

    This is the main checker controlling the other ones and the reports
    generation. It is itself both a raw checker and an astroid checker in order
    to:
    * handle message activation / deactivation at the module level
    * handle some basic but necessary stats' data (number of classes, methods...)

    IDE plugin developers: you may have to call
    `astroid.builder.MANAGER.astroid_cache.clear()` across runs if you want
    to ensure the latest code version is actually checked.

    This class needs to support pickling for parallel linting to work. The exception
    is reporter member; see check_parallel function for more details.
    

## PyLinter.crash_file_path {lead}
Will be used like this : datetime.now().strftime(crash_file_path)

## PyLinter.__init__#param:pylintrc {lead}
TODO: Deprecate passing the pylintrc parameter

## PyLinter.reporter {lead~1}
Some stuff has to be done before initialization of other ancestors...
messages store / checkers / reporter / astroid manager

## PyLinter.reporter {lead~2}
Attributes for reporters

## PyLinter._checkers {lead}
Attributes for checkers and plugins

## PyLinter.msgs_store {lead}
Attributes related to registering messages and their handling

## PyLinter.file_state {lead}
Attributes related to visiting files

## PyLinter.stats {lead}
Attributes related to stats

## PyLinter.options {lead}
Attributes related to (command-line) options and their parsing

## PyLinter.reports {lead}
provided reports

## PyLinter.option_groups~1#call:warnings.warn {lead}
TODO: 3.0: Remove deprecated attribute

## PyLinter.load_plugin_modules {doc}
Check a list pylint plugins modules, load and register them.

## PyLinter.load_plugin_configuration {doc}
Call the configuration hook for plugins.

        This walks through the list of plugins, grabs the "load_configuration"
        hook, if exposed, and calls it to allow plugins to configure specific
        settings.
        

## PyLinter._load_reporters {doc}
Load the reporters if they are available on _reporters.

## PyLinter._load_reporters#with:contextlib.ExitStack()/assign:close_output_files {lead}
Extend the lifetime of all opened output files

## PyLinter.set_reporter {doc}
Set the reporter used to display messages and reports.

## PyLinter.register_reporter {doc}
Registers a reporter class on the _reporters attribute.

## PyLinter.report_order#try/call:reports.pop {lead}
Remove the current reporter and add it
at the end of the list.

## PyLinter.register_checker {lead}
checkers manipulation methods ############################################

## PyLinter.register_checker {doc}
This method auto registers the checker.

## PyLinter.register_checker#if:not getattr(checker, "enabled", True) {lead}
Register the checker, but disable all of its messages.

## PyLinter.enable_fail_on_messages {doc}
Enable 'fail on' msgs.

        Convert values in config.fail_on (which might be msg category, msg id,
        or symbol) to specific msgs, then enable and flag them for later.
        

## PyLinter.enable_fail_on_messages#for:val in fail_on_vals/if:val in MSG_TYPES {lead}
If value is a category, add category, else add message

## PyLinter.enable_fail_on_messages#for:all_checkers in self._checkers.values() {lead}
For every message in every checker, if cat or msg flagged, enable check

## PyLinter.enable_fail_on_messages#for:all_checkers in self._checkers.values()/for:checker in all_checkers/for:msg in checker.messages/if:msg.msgid in fail_on_msgs or msg.symbol in fail_on_msgs/call:self.enable {lead}
message id/symbol matched, enable and flag it

## PyLinter.enable_fail_on_messages#for:all_checkers in self._checkers.values()/for:checker in all_checkers/for:msg in checker.messages/if:msg.msgid in fail_on_msgs or msg.symbol in fail_on_msgs/elif:msg.msgid[0] in fail_on_cats/call:self.fail_on_symbols.append {lead}
message starts with a category value, flag (but do not enable) it

## PyLinter.disable_reporters {doc}
Disable all reporters.

## PyLinter._parse_error_mode {doc}
Parse the current state of the error mode.

        Error mode: enable only errors; no reports, no persistent.
        

## PyLinter.get_checkers {lead}
code checking methods ###################################################

## PyLinter.get_checkers {doc}
Return all available checkers as an ordered list.

## PyLinter.get_checker_names {doc}
Get all the checker names that this linter knows about.

## PyLinter.prepare_checkers {doc}
Return checkers needed for activated messages and reports.

## PyLinter.prepare_checkers#assign:needed_checkers {lead}
get needed checkers

## PyLinter.should_analyze_file {doc}
Returns whether a module should be checked.

        This implementation returns True for all python source file, indicating
        that all files should be linted.

        Subclasses may override this method to indicate that modules satisfying
        certain conditions should not be linted.

        :param str modname: The name of the module to be checked.
        :param str path: The full path to the source code of the module.
        :param bool is_argument: Whether the file is an argument to pylint or not.
                                 Files which respect this property are always
                                 checked, since the user requested it explicitly.
        :returns: True if the module should be checked.
        

## PyLinter.initialize {doc}
Initialize linter for linting.

        This method is called before any linting is done.
        

## PyLinter.initialize#for:msg in self.msgs_store.messages {lead}
initialize msgs_state now that all messages have been registered into
the store

## PyLinter._discover_files {doc}
Discover python modules and packages in sub-directory.

        Returns iterator of paths to discovered modules and packages.
        

## PyLinter._discover_files#for:something in files_or_modules/if:os.path.isdir(something) and not os.path.isfile( os.path.join(something, "__init__.py") )/for:root, _, files in os.walk(something)/if:any(root.startswith(s) for s in skip_subtrees)/continue {lead}
Skip subtree of already discovered package.

## PyLinter.check {doc}
Main checking entry: check a list of files or modules from their name.

        files_or_modules is either a string or list of strings presenting modules to check.
        

## PyLinter.check#if:not isinstance(files_or_modules, (list, tuple))/call:warnings.warn {lead}
TODO: 3.0: Remove deprecated typing and update docstring

## PyLinter.check_single_file_item {doc}
Check single file item.

        The arguments are the same that are documented in _check_files

        initialize() should be called before calling this method
        

## PyLinter._check_files {doc}
Check all files from file_descrs.

## PyLinter._check_file {doc}
Check a file using the passed utility functions (get_ast and check_astroid_module).

        :param callable get_ast: callable returning AST from defined file taking the following arguments
        - filepath: path to the file to check
        - name: Python module name
        :param callable check_astroid_module: callable checking an AST taking the following arguments
        - ast: AST of the module
        :param FileItem file: data about the file
        

## PyLinter._check_file#assign:ast_node {lead}
get the module representation

## PyLinter._check_file#assign:self.current_file {lead}
fix the current file (if the source file was not available or
if it's actually a c extension)

## PyLinter._check_file#assign:spurious_messages {lead}
warn about spurious inline messages handling

## PyLinter._get_file_descr_from_stdin {doc}
Return file description (tuple of module name, file path, base name) from given file path.

        This method is used for creating suitable file description for _check_files when the
        source is standard input.
        

## PyLinter._get_file_descr_from_stdin#try/assign:modname {lead}
Note that this function does not really perform an
__import__ but may raise an ImportError exception, which
we want to catch here.

## PyLinter._iterate_file_descrs {doc}
Return generator yielding file descriptions (tuples of module name, file path, base name).

        The returned generator yield one item for each Python module that should be linted.
        

## PyLinter._expand_files {doc}
Get modules and errors from a list of modules and handle errors.

## PyLinter.set_current_module {doc}
Set the name of the currently analyzed module and
        init statistics for it.
        

## PyLinter.set_current_module#if:modname is None/call:warnings.warn {lead}
TODO: 3.0: Remove all modname or ""'s in this method

## PyLinter._astroid_module_checker {doc}
Context manager for checking ASTs.

        The value in the context is callable accepting AST as its only argument.
        

## PyLinter._astroid_module_checker#for:c in _checkers~1 {lead}
TODO: 3.0: Remove deprecated for-loop

## PyLinter._astroid_module_checker#for:c in _checkers~2 {lead}
TODO: 3.0: Remove deprecated if-statement

## PyLinter._astroid_module_checker#for:checker in _checkers {lead}
notify global begin

## PyLinter._astroid_module_checker#assign:self.stats.statement {lead}
notify global end

## PyLinter.get_ast {doc}
Return an ast(roid) representation of a module or a string.

        :param str filepath: path to checked file.
        :param str modname: The name of the module to be checked.
        :param str data: optional contents of the checked file.
        :returns: the AST
        :rtype: astroid.nodes.Module
        :raises AstroidBuildingError: Whenever we encounter an unexpected exception
        

## PyLinter.get_ast#try/except:Exception/raise:astroid.AstroidBuildingError {lead}
We raise BuildingError here as this is essentially an astroid issue
Creating an issue template and adding the 'astroid-error' message is handled
by caller: _check_files

## PyLinter.check_astroid_module {doc}
Check a module from its astroid representation.

        For return value see _check_astroid_module
        

## PyLinter.check_astroid_module#assert:self.current_name {lead}
TODO: 3.0: Remove unnecessary assertion

## PyLinter._check_astroid_module {doc}
Check given AST node with given walker and checkers.

        :param astroid.nodes.Module node: AST node of the module to check
        :param pylint.utils.ast_walker.ASTWalker walker: AST walker
        :param list rawcheckers: List of token checkers to use
        :param list tokencheckers: List of raw checkers to use

        :returns: True if the module was checked, False if ignored,
            None if the module contents could not be parsed
        

## PyLinter._check_astroid_module#if:not node.pure_python/else/call:self.process_tokens {lead}
assert astroid.file.endswith('.py')
Parse module/block level option pragma's

## PyLinter._check_astroid_module#if:not node.pure_python/else/call:self.file_state.collect_block_lines {lead}
walk ast to collect line numbers

## PyLinter._check_astroid_module#if:not node.pure_python/else/for:raw_checker in rawcheckers {lead}
run raw and tokens checkers

## PyLinter._check_astroid_module#call:walker.walk {lead}
generate events to astroid checkers

## PyLinter.open {doc}
Initialize counters.

## PyLinter.generate_reports {doc}
Close the whole package /module, it's time to make reports !

        if persistent run, pickle results for later comparison
        

## PyLinter.generate_reports#call:self.reporter.display_messages {lead}
Display whatever messages are left on the reporter.

## PyLinter.generate_reports#if:not self.file_state._is_base_filestate and self.file_state.base_name is not None {lead}
TODO: 3.0: Remove second half of if-statement

## PyLinter.generate_reports#if:not self.file_state._is_base_filestate and self.file_state.base_name is not None/assign:previous_stats {lead}
load previous results if any

## PyLinter.generate_reports#if:not self.file_state._is_base_filestate and self.file_state.base_name is not None/if:self.config.persistent {lead}
save results if persistent run

## PyLinter._report_evaluation {doc}
Make the global evaluation report.

## PyLinter._report_evaluation#assign:note {lead}
check with at least check 1 statements (usually 0 when there is a
syntax error preventing pylint from further processing)

## PyLinter._report_evaluation#assert:self.file_state.base_name is not None {lead}
TODO: 3.0: Remove assertion

## PyLinter._report_evaluation#assign:evaluation {lead}
get a global note for the code

## PyLinter._add_one_message {doc}
After various checks have passed a single Message is
        passed to the reporter and added to stats.
        

## PyLinter._add_one_message#if:node {lead}
Look up "location" data of node if not yet supplied

## PyLinter._add_one_message#if:not self.is_message_enabled(message_definition.msgid, line, confidence) {lead}
should this message be displayed

## PyLinter._add_one_message#assign:msg_cat {lead}
update stats

## PyLinter._add_one_message#assign:msg {lead}
Interpolate arguments into message string

## PyLinter._add_one_message#if:node is None {lead}
get module and object

## PyLinter._add_one_message#call:self.reporter.handle_message {lead}
add the message

## PyLinter.add_message {doc}
Adds a message given by ID or name.

        If provided, the message string is expanded using args.

        AST checkers must provide the node argument (but may optionally
        provide line if the line number is different), raw and token checkers
        must provide the line argument.
        

## PyLinter.add_ignored_message {doc}
Prepares a message to be added to the ignored message storage.

        Some checks return early in special cases and never reach add_message(),
        even though they would normally issue a message.
        This creates false positives for useless-suppression.
        This function avoids this by adding those message to the ignored msgs attribute
        
