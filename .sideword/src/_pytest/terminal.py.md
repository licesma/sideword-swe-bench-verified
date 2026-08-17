---
style: sphinx
---

## <module> {doc}
Terminal reporting of the full testing process.

This is a good source for looking at the various reporting hooks.


## MoreQuietAction {doc}
A modified copy of the argparse count action which counts down and updates
    the legacy quiet attribute at the same time.

    Used to unify verbosity handling.
    

## MoreQuietAction.__call__#assign:namespace.quiet {lead}
todo Deprecate config.quiet

## pytest_report_teststatus#decorator:hookimpl {trail}
after _pytest.runner

## WarningReport {doc}
Simple structure to hold warnings information captured by ``pytest_warning_recorded``.

    :ivar str message:
        User friendly message about the warning.
    :ivar str|None nodeid:
        nodeid that generated the warning (see ``get_location``).
    :ivar tuple fslocation:
        File system location of the source of the warning (see ``get_location``).
    

## WarningReport.get_location {doc}
Return the more user-friendly information about the location of a warning, or None.

## TerminalReporter._determine_show_progress_info {doc}
Return whether we should display progress information based on the current config.

## TerminalReporter._determine_show_progress_info#if:self.config.getoption("capture", "no") == "no" {lead}
do not show progress if we are not capturing output (#3038)

## TerminalReporter._determine_show_progress_info#if:self.config.getoption("setupshow", False) {lead}
do not show progress if we are showing fixture setup/teardown

## TerminalReporter.rewrite {doc}
Rewinds the terminal cursor to the beginning and writes the given line.

        :param erase:
            If True, will also add spaces until the full terminal width to ensure
            previous lines are properly erased.

        The rest of the keyword arguments are markup instructions.
        

## TerminalReporter.pytest_plugin_registered#if:self.config.option.traceconfig/call:self.write_line {lead}
XXX This event may happen during setup/teardown time
    which unfortunately captures our output here
    which garbles our output if we use self.write_line.

## TerminalReporter.pytest_runtest_logstart#if:self.showlongtestinfo {lead}
Ensure that the path is printed before the
1st test of a module starts running.

## TerminalReporter.pytest_runtest_logreport#if:not letter and not word/return {lead}
Probably passed setup/teardown.

## TerminalReporter._width_of_current_line {doc}
Return the width of the current line.

## TerminalReporter.report_collect#if:not final/assign:t {lead}
Only write "collecting" report every 0.5s.

## TerminalReporter._printcollecteditems#for:item in items/assign:needed_collectors {trail}
strip root node

## TerminalReporter.pytest_terminal_summary#call:self.summary_warnings~2 {lead}
Display any extra warnings from teardown here (if any).

## TerminalReporter._locationline.mkrel#if:domain and line.endswith(domain)/assign:values[0]/arg:"." {trail}
don't replace '.' in params

## TerminalReporter._locationline#if:fspath {lead}
collect_fspath comes from testid which has a "/"-normalized path.

## TerminalReporter._getfailureheadline#return {trail}
XXX?

## TerminalReporter.getreports {lead}

Summaries for sessionfinish.


## TerminalReporter.short_test_summary#for:char in self.reportchars/if:action {trail}
skipping e.g. "P" (passed with output) here.

## TerminalReporter._set_main_color#for:found_type in self.stats.keys()/if:found_type {trail}
setup/teardown reports have an empty key, ignore them

## TerminalReporter.build_summary_stats_line {doc}

        Build the parts used in the last summary stats line.

        The summary stats line is the line shown at the end, "=== 12 passed, 2 errors in Xs===".

        This function builds a list of the "parts" that make up for the text in that line, in
        the example above it would be:

            [
                ("12 passed", {"green": True}),
                ("2 errors", {"red": True}
            ]

        That last dict for each line is a "markup dictionary", used by TerminalWriter to
        color output.

        The final color of the line is also determined by this function, and is the second
        element of the returned tuple.
        

## TerminalReporter._get_reports_to_display {doc}
Get test/collection reports for the given status key, such as `passed` or `error`.

## _format_trimmed {doc}
Format msg into format, ellipsizing it if doesn't fit in available_width.

    Returns None if even the ellipsis can't fit.
    

## _format_trimmed#assign:i {lead}
Only use the first line.

## _get_line_with_reprcrash_message {doc}
Get summary line for a report, trying to add reprcrash message.

## _get_line_with_reprcrash_message#try/assign:msg {lead}
Type ignored intentionally -- possible AttributeError expected.

## _folded_skips#for:event in skipped/assign:fspath {lead}
For consistency, report all fspaths in relative form.

## _folded_skips#for:event in skipped/if:event.when == "setup" and "skip" in keywords and "pytestmark" not in keywords {lead}
Folding reports with global pytestmark variable.
This is a workaround, because for now we cannot identify the scope of a skip marker
TODO: Revisit after marks scope would be fixed.

## pluralize#if:noun not in ["error", "warnings", "test"] {lead}
No need to pluralize words such as `failed` or `passed`.

## pluralize#assign:noun {lead}
The `warnings` key is plural. To avoid API breakage, we keep it that way but
set it to singular here so we can determine plurality in the same way as we do
for `error`.

## _plugin_nameversions#for:plugin, dist in plugininfo/assign:name {lead}
Gets us name and version!

## _plugin_nameversions#for:plugin, dist in plugininfo/if:name.startswith("pytest-") {lead}
Questionable convenience, but it keeps things short.

## _plugin_nameversions#for:plugin, dist in plugininfo/if:name not in values {lead}
We decided to print python package names they can have more than one plugin.

## format_session_duration {doc}
Format the given seconds in a human readable manner to show in the final summary.

## _get_raw_skip_reason {doc}
Get the reason string of a skip/xfail/xpass test report.

    The string is just the part given by the user.
    
