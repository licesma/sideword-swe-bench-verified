---
style: plain
---

## <module> {doc}
Report test results in JUnit-XML format, for use with Jenkins and build
integration servers.

Based on initial code from Ross Lawley.

Output conforms to
https://github.com/jenkinsci/xunit-plugin/blob/master/src/main/resources/org/jenkinsci/plugins/xunit/types/model/xsd/junit-10.xsd


## bin_xml_escape {doc}
Visually escape invalid XML characters.

    For example, transforms
        'hello\aworld\b'
    into
        'hello#x07world#x08'
    Note that the #xABs are *not* XML escapes - missing the ampersand &#xAB.
    The idea is to escape visually for the user rather than for XML itself.
    

## bin_xml_escape#assign:illegal_xml_re {lead}
The spec range of valid chars is:
Char ::= #x9 | #xA | #xD | [#x20-#xD7FF] | [#xE000-#xFFFD] | [#x10000-#x10FFFF]
For an unknown(?) reason, we disallow #x7F (DEL) as well.

## <module>#assign:families["xunit1"] {lead}
xUnit 1.x inherits legacy attributes.

## <module>#assign:families["xunit2"] {lead}
xUnit 2.x uses strict base attributes.

## _NodeReporter.make_properties_node {doc}
Return a Junit node containing custom properties, if any.

## _NodeReporter.record_testreport#call:self.attrs.update/arg:existing_attrs {trail}
Restore any user-defined attributes.

## _NodeReporter.record_testreport#if:self.family == "xunit1" {lead}
Preserve legacy testcase behavior.

## _NodeReporter.record_testreport#assign:temp_attrs {lead}
Filter out attributes not permitted by this test family.
Including custom attributes because they are not valid here.

## _NodeReporter.append_failure#if:hasattr(report, "wasxfail") {lead}
msg = str(report.longrepr.reprtraceback.extraline)

## _NodeReporter.append_collect_error#assert:report.longrepr is not None {lead}
msg = str(report.longrepr.reprtraceback.extraline)

## _NodeReporter.finalize#assign:self.to_xml {lead}
Type ignored because mypy doesn't like overriding a method.
Also the return value doesn't match...

## _warn_incompatibility_with_xunit2 {doc}
Emit a PytestWarning about the given fixture being incompatible with newer xunit revisions.

## record_property {doc}
Add extra properties to the calling test.

    User properties become part of the test report and are available to the
    configured reporters, like JUnit XML.

    The fixture is callable with ``name, value``. The value is automatically
    XML-encoded.

    Example::

        def test_function(record_property):
            record_property("example_key", 1)
    

## record_xml_attribute {doc}
Add extra xml attributes to the tag for the calling test.

    The fixture is callable with ``name, value``. The value is
    automatically XML-encoded.
    

## record_xml_attribute.add_attr_noop {lead}
Declare noop

## _check_record_param_type {doc}
Used by record_testsuite_property to check that the given parameter name is of the proper
    type.

## record_testsuite_property {doc}
Record a new ``<property>`` tag as child of the root ``<testsuite>``.

    This is suitable to writing global information regarding the entire test
    suite, and is compatible with ``xunit2`` JUnit family.

    This is a ``session``-scoped fixture which is called with ``(name, value)``. Example:

    .. code-block:: python

        def test_foo(record_testsuite_property):
            record_testsuite_property("ARCH", "PPC")
            record_testsuite_property("STORAGE_TYPE", "CEPH")

    ``name`` must be a string, ``value`` will be converted to a string and properly xml-escaped.

    .. warning::

        Currently this fixture **does not work** with the
        `pytest-xdist <https://github.com/pytest-dev/pytest-xdist>`__ plugin. See
        :issue:`7767` for details.
    

## record_testsuite_property.record_func {doc}
No-op function in case --junitxml was not passed in the command-line.

## pytest_addoption#call:parser.addini~4 {trail}
choices=['total', 'call'])

## pytest_configure#if:xmlpath and not hasattr(config, "workerinput") {lead}
Prevent opening xmllog on worker nodes (xdist).

## mangle_test_address#assign:names[0]~1 {lead}
Convert file path to dotted path.

## mangle_test_address#assign:names[-1] {lead}
Put any params back.

## LogXML.open_reports {lead}
List of reports that failed on call but teardown is pending.

## LogXML.__init__#if:self.family == "legacy" {lead}
Replaces convenience family with real family.

## LogXML.finalize#assign:workernode {lead}
Local hack to handle xdist report order.

## LogXML.node_reporter#assign:workernode {lead}
Local hack to handle xdist report order.

## LogXML.node_reporter#if:key in self.node_reporters/return {lead}
TODO: breaks for --dist=each

## LogXML.pytest_runtest_logreport {doc}
Handle a setup/call/teardown report, generating the appropriate
        XML tags as necessary.

        Note: due to plugins like xdist, this hook may be called in interlaced
        order with reports from other nodes. For example:

        Usual call order:
            -> setup node1
            -> call node1
            -> teardown node1
            -> setup node2
            -> call node2
            -> teardown node2

        Possible call order in xdist:
            -> setup node1
            -> call node1
            -> setup node2
            -> call node2
            -> teardown node2
            -> teardown node1
        

## LogXML.pytest_runtest_logreport#if:report.passed/if:report.when == "call" {trail}
ignore setup/teardown

## LogXML.pytest_runtest_logreport#if:report.passed/elif:report.failed/if:report.when == "teardown"/assign:report_wid {lead}
The following vars are needed when xdist plugin is used.

## LogXML.pytest_runtest_logreport#if:report.passed/elif:report.failed/if:report.when == "teardown"/if:close_report/call:self.finalize {lead}
We need to open new testcase in case we have failure in
call and error in teardown in order to follow junit
schema.

## LogXML.update_testcase_duration {doc}
Accumulate total duration for nodeid from given report and update
        the Junit.testcase with the new total if already created.

## LogXML._get_global_properties_node {doc}
Return a Junit node containing custom properties, if any.
