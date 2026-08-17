---
style: plain
---

## <module> {doc}

    report test results in JUnit-XML format,
    for use with Jenkins and build integration servers.


Based on initial code from Ross Lawley.

Output conforms to https://github.com/jenkinsci/xunit-plugin/blob/master/
src/main/resources/org/jenkinsci/plugins/xunit/types/model/xsd/junit-10.xsd


## <module>#if:sys.version_info[0] < 3 {lead}
Python 2.X and 3.X compatibility

## _legal_chars {lead}
We need to get the subset of the invalid unicode ranges according to
XML 1.0 which are valid in this python build.  Hence we calculate
this dynamically instead of hardcoding it.  The spec range of valid
chars is: Char ::= #x9 | #xA | #xD | [#x20-#xD7FF] | [#xE000-#xFFFD]
                   | [#x10000-#x10FFFF]

## <module>#assign:families["xunit1"] {lead}
xUnit 1.x inherits legacy attributes

## <module>#assign:families["xunit2"] {lead}
xUnit 2.x uses strict base attributes

## _NodeReporter.make_properties_node {doc}
Return a Junit node containing custom properties, if any.
        

## _NodeReporter.record_testreport#call:self.attrs.update/arg:existing_attrs {trail}
restore any user-defined attributes

## _NodeReporter.record_testreport#if:self.family == "xunit1" {lead}
Preserve legacy testcase behavior

## _NodeReporter.record_testreport#assign:temp_attrs {lead}
Filter out attributes not permitted by this test family.
Including custom attributes because they are not valid here.

## _NodeReporter.write_captured_output#if:content_log or content_out/if:content_log and self.xml.logging == "system-out"/if:content_out/assign:content {lead}
syncing stdout and the log-output is not done yet. It's
probably not worth the effort. Therefore, first the captured
stdout is shown and then the captured logs.

## _NodeReporter.append_failure#if:hasattr(report, "wasxfail") {lead}
msg = str(report.longrepr.reprtraceback.extraline)

## _NodeReporter.append_collect_error#call:self.append {lead}
msg = str(report.longrepr.reprtraceback.extraline)

## _warn_incompatibility_with_xunit2 {doc}
Emits a PytestWarning about the given fixture being incompatible with newer xunit revisions

## record_property {doc}
Add an extra properties the calling test.
    User properties become part of the test report and are available to the
    configured reporters, like JUnit XML.
    The fixture is callable with ``(name, value)``, with value being automatically
    xml-encoded.

    Example::

        def test_function(record_property):
            record_property("example_key", 1)
    

## record_xml_attribute {doc}
Add extra xml attributes to the tag for the calling test.
    The fixture is callable with ``(name, value)``, with value being
    automatically xml-encoded
    

## record_xml_attribute.add_attr_noop {lead}
Declare noop

## _check_record_param_type {doc}
Used by record_testsuite_property to check that the given parameter name is of the proper
    type

## record_testsuite_property {doc}

    Records a new ``<property>`` tag as child of the root ``<testsuite>``. This is suitable to
    writing global information regarding the entire test suite, and is compatible with ``xunit2`` JUnit family.

    This is a ``session``-scoped fixture which is called with ``(name, value)``. Example:

    .. code-block:: python

        def test_foo(record_testsuite_property):
            record_testsuite_property("ARCH", "PPC")
            record_testsuite_property("STORAGE_TYPE", "CEPH")

    ``name`` must be a string, ``value`` will be converted to a string and properly xml-escaped.
    

## record_testsuite_property.record_func {doc}
noop function in case --junitxml was not passed in the command-line

## pytest_addoption#call:parser.addini~2 {trail}
choices=['no', 'stdout', 'stderr'])

## pytest_addoption#call:parser.addini~3 {trail}
choices=['total', 'call'])

## pytest_configure#if:xmlpath and not hasattr(config, "slaveinput") {lead}
prevent opening xmllog on slave nodes (xdist)

## mangle_test_address#assign:names[0]~1 {lead}
convert file path to dotted path

## mangle_test_address#assign:names[-1] {lead}
put any params back

## LogXML.node_reporters {trail}
nodeid -> _NodeReporter

## LogXML.open_reports {lead}
List of reports that failed on call but teardown is pending.

## LogXML.__init__#if:self.family == "legacy" {lead}
Replaces convenience family with real family

## LogXML.finalize#assign:slavenode {lead}
local hack to handle xdist report order

## LogXML.node_reporter#assign:slavenode {lead}
local hack to handle xdist report order

## LogXML.node_reporter#if:key in self.node_reporters/return {lead}
TODO: breasks for --dist=each

## LogXML.pytest_runtest_logreport {doc}
handle a setup/call/teardown report, generating the appropriate
        xml tags as necessary.

        note: due to plugins like xdist, this hook may be called in interlaced
        order with reports from other nodes. for example:

        usual call order:
            -> setup node1
            -> call node1
            -> teardown node1
            -> setup node2
            -> call node2
            -> teardown node2

        possible call order in xdist:
            -> setup node1
            -> call node1
            -> setup node2
            -> call node2
            -> teardown node2
            -> teardown node1
        

## LogXML.pytest_runtest_logreport#if:report.passed/if:report.when == "call" {trail}
ignore setup/teardown

## LogXML.pytest_runtest_logreport#if:report.passed/elif:report.failed/if:report.when == "teardown"/assign:report_wid {lead}
The following vars are needed when xdist plugin is used

## LogXML.pytest_runtest_logreport#if:report.passed/elif:report.failed/if:report.when == "teardown"/if:close_report/call:self.finalize {lead}
We need to open new testcase in case we have failure in
call and error in teardown in order to follow junit
schema

## LogXML.update_testcase_duration {doc}
accumulates total duration for nodeid from given report and updates
        the Junit.testcase with the new total if already created.
        

## LogXML._get_global_properties_node {doc}
Return a Junit node containing custom properties, if any.
        
