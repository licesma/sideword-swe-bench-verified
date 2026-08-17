---
style: plain
---

## <module> {doc}
 terminal reporting of the full testing process.

This is a good source for looking at the various reporting hooks.


## MoreQuietAction {doc}

    a modified copy of the argparse count action which counts down and updates
    the legacy quiet attribute at the same time

    used to unify verbosity handling
    

## MoreQuietAction.__call__#assign:namespace.quiet {lead}
todo Deprecate config.quiet

## pytest_report_teststatus#decorator:pytest.hookimpl {trail}
after _pytest.runner

## WarningReport {doc}

    Simple structure to hold warnings information captured by ``pytest_warning_captured``.

    :ivar str message: user friendly message about the warning
    :ivar str|None nodeid: node id that generated the warning (see ``get_location``).
    :ivar tuple|py.path.local fslocation:
        file system location of the source of the warning (see ``get_location``).
    

## WarningReport.get_location {doc}

        Returns the more user-friendly information about the location
        of a warning, or None.
        

## TerminalReporter.writer {lead}
self.writer will be deprecated in pytest-3.4

## TerminalReporter._determine_show_progress_info {doc}
Return True if we should display progress information based on the current config

## TerminalReporter._determine_show_progress_info#if:self.config.getoption("capture", "no") == "no" {lead}
do not show progress if we are not capturing output (#3038)

## TerminalReporter._determine_show_progress_info#if:self.config.getoption("setupshow", False) {lead}
do not show progress if we are showing fixture setup/teardown

## TerminalReporter.write_fspath_result#if:self.currentfspath is None or fspath != self.currentfspath {lead}
NOTE: explicitly check for None to work around py bug, and for less
overhead in general (https://github.com/pytest-dev/py/pull/207).

## TerminalReporter.rewrite {doc}

        Rewinds the terminal cursor to the beginning and writes the given line.

        :kwarg erase: if True, will also add spaces until the full terminal width to ensure
            previous lines are properly erased.

        The rest of the keyword arguments are markup instructions.
        

## TerminalReporter.pytest_warning_captured#import:_pytest.warnings {lead}
from _pytest.nodes import get_fslocation_from_item

## TerminalReporter.pytest_plugin_registered#if:self.config.option.traceconfig/call:self.write_line {lead}
XXX this event may happen during setup/teardown time
    which unfortunately captures our output here
    which garbles our output if we use self.write_line

## TerminalReporter.pytest_runtest_logstart#if:self.showlongtestinfo {lead}
ensure that the path is printed before the
1st test of a module starts running

## TerminalReporter.pytest_runtest_logreport#if:not letter and not word/return {lead}
probably passed setup/teardown

## TerminalReporter._width_of_current_line {doc}
Return the width of current line, using the superior implementation of py-1.6 when available

## TerminalReporter._width_of_current_line#try/except:AttributeError/return {lead}
py < 1.6.0

## TerminalReporter.report_collect#if:not final/assign:t {lead}
Only write "collecting" report every 0.5s.

## TerminalReporter._printcollecteditems#if:self.config.option.verbose < 0 {lead}
to print out items and their parent collectors
we take care to leave out Instances aka ()
because later versions are going to get rid of them anyway

## TerminalReporter._printcollecteditems#for:item in items/assign:needed_collectors {trail}
strip root node

## TerminalReporter._printcollecteditems#for:item in items/for:col in needed_collectors[len(stack) :]/if:col.name == "()" {trail}
Skip Instances.

## TerminalReporter.pytest_terminal_summary#call:self.summary_warnings~2 {lead}
Display any extra warnings from teardown here (if any).

## TerminalReporter._locationline.mkrel#if:domain and line.endswith(domain)/assign:values[0]/arg:"." {trail}
don't replace '.' in params

## TerminalReporter._locationline#if:fspath {lead}
collect_fspath comes from testid which has a "/"-normalized path

## TerminalReporter._getfailureheadline#return {trail}
XXX?

## TerminalReporter.getreports {lead}

summaries for sessionfinish


## TerminalReporter.short_test_summary#for:char in self.reportchars/if:action {trail}
skipping e.g. "P" (passed with output) here.

## _get_line_with_reprcrash_message {doc}
Get summary line for a report, trying to add reprcrash message.

## _get_line_with_reprcrash_message#if:len_line > termwidth - len_ellipsis/return {lead}
No space for an additional message.

## _get_line_with_reprcrash_message#try/else/assign:i {lead}
Only use the first line.

## _get_line_with_reprcrash_message#try/else/if:max_len_msg >= len_ellipsis/if:len_msg > max_len_msg/if:six.PY2/assign:msg {lead}
on python 2 systems with narrow unicode compilation, trying to
get a single character out of a multi-byte unicode character such as
u'😄' will result in a High Surrogate (U+D83D) character, which is
rendered as u'�'; in this case we just strip that character out as it
serves no purpose being rendered

## _folded_skips#for:event in skipped/if:event.when == "setup" and "skip" in keywords and "pytestmark" not in keywords {lead}
folding reports with global pytestmark variable
this is workaround, because for now we cannot identify the scope of a skip marker
TODO: revisit after marks scope would be fixed

## build_summary_stats_line#for:found_type in stats/if:found_type not in known_types/if:found_type {trail}
setup/teardown reports have an empty key, ignore them

## _plugin_nameversions#for:plugin, dist in plugininfo/assign:name {lead}
gets us name and version!

## _plugin_nameversions#for:plugin, dist in plugininfo/if:name.startswith("pytest-") {lead}
questionable convenience, but it keeps things short

## _plugin_nameversions#for:plugin, dist in plugininfo/if:name not in values {lead}
we decided to print python package names
they can have more than one plugin
