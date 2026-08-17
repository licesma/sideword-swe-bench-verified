---
style: sphinx
---

## _splitnode {doc}
Split a nodeid into constituent 'parts'.

    Node IDs are strings, and can be things like:
        ''
        'testing/code'
        'testing/code/test_excinfo.py'
        'testing/code/test_excinfo.py::TestFormattedExcinfo'

    Return values are lists e.g.
        []
        ['testing', 'code']
        ['testing', 'code', 'test_excinfo.py']
        ['testing', 'code', 'test_excinfo.py', 'TestFormattedExcinfo', '()']
    

## _splitnode#if:nodeid == ""/return {lead}
If there is no root node at all, return an empty list so the caller's logic can remain sane

## _splitnode#assign:parts[-1:] {lead}
Replace single last element 'test_foo.py::Bar' with multiple elements 'test_foo.py', 'Bar'

## ischildnode {doc}
Return True if the nodeid is a child node of the baseid.

    E.g. 'foo/bar::Baz' is a child of 'foo', 'foo/bar' and 'foo/bar::Baz', but not of 'foo/blorp'
    

## Node {doc}
 base class for Collector and Item the test collection tree.
    Collector subclasses have children, Items are terminal nodes.

## Node.name {lead}
: a unique name within the scope of the parent node

## Node.parent {lead}
: the parent collector node.

## Node.config {lead}
: the pytest config object

## Node.session {lead}
: the session this node is part of

## Node.fspath {lead}
: filesystem path where this node was collected from (can be None)

## Node.keywords {lead}
: keywords/markers collected from all scopes

## Node.own_markers {lead}
: the marker objects belonging to this node

## Node.extra_keyword_matches {lead}
: allow adding of extra keywords to use for matching

## Node._name2pseudofixturedef {lead}
used for storing artificial fixturedefs for direct parametrization

## Node.ihook {doc}
 fspath sensitive hook proxy used to call pytest hooks

## Node.warn {doc}
Issue a warning for this item.

        Warnings will be displayed after the test session, unless explicitly suppressed

        :param Warning warning: the warning instance to issue. Must be a subclass of PytestWarning.

        :raise ValueError: if ``warning`` instance is not a subclass of PytestWarning.

        Example usage:

        .. code-block:: python

            node.warn(PytestWarning("some message"))

        

## Node.nodeid#decorator:property {lead}
methods for ordering nodes

## Node.nodeid {doc}
 a ::-separated string denoting its collection tree address. 

## Node.listchain {doc}
 return list of all parent collectors up to self,
            starting from root of collection tree. 

## Node.add_marker {doc}
dynamically add a marker object to the node.

        :type marker: ``str`` or ``pytest.mark.*``  object
        :param marker:
            ``append=True`` whether to append the marker,
            if ``False`` insert at position ``0``.
        

## Node.iter_markers {doc}

        :param name: if given, filter the results by the name attribute

        iterate over all markers of the node
        

## Node.iter_markers_with_node {doc}

        :param name: if given, filter the results by the name attribute

        iterate over all markers of the node
        returns sequence of tuples (node, mark)
        

## Node.get_closest_marker {doc}
return the first marker matching the name, from closest (for example function) to farther level (for example
        module level).

        :param default: fallback return value of no marker was found
        :param name: name to filter by
        

## Node.listextrakeywords {doc}
 Return a set of all extra keywords in self and any parents.

## Node.addfinalizer {doc}
 register a function to be called when this node is finalized.

        This method can only be called when this node is active
        in a setup chain, for example during self.setup().
        

## Node.getparent {doc}
 get the next parent node (including ourself)
        which is an instance of the given class

## Node._repr_failure_py#if:self.config.getoption("fulltrace", False)/else/assign:tbfilter {trail}
prunetraceback already does it

## Node._repr_failure_py#if:style is None {lead}
XXX should excinfo.getrepr record all data and toterminal() process it?

## get_fslocation_from_item {doc}
Tries to extract the actual location from an item, depending on available attributes:

    * "fslocation": a pair (path, lineno)
    * "obj": a Python object that the item wraps.
    * "fspath": just a path

    :rtype: a tuple of (str|LocalPath, int) with filename and line number.
    

## Collector {doc}
 Collector instances create children through collect()
        and thus iteratively build a tree.
    

## Collector.CollectError {doc}
 an error during collection, contains a custom message. 

## Collector.collect {doc}
 returns a list of children (items and collectors)
            for this collection node.
        

## Collector.repr_failure {doc}
 represent a collection failure. 

## Collector.repr_failure#assign:tbstyle {lead}
Respect explicit tbstyle option, but default to "short"
(None._repr_failure_py defaults to "long" without "fulltrace" option).

## FSCollector.__init__#assign:fspath/arg:fspath {trail}
xxx only for test_resultlog.py?

## File {doc}
 base class for collecting tests from a file. 

## Item {doc}
 a basic test invocation item. Note that for a single function
    there might be multiple test invocation items.
    

## Item.user_properties {lead}
: user properties is a list of tuples (name, value) that holds user
: defined properties for this test.

## Item.add_report_section {doc}

        Adds a new report section, similar to what's done internally to add stdout and
        stderr captured output::

            item.add_report_section("call", "stdout", "report section contents")

        :param str when:
            One of the possible capture states, ``"setup"``, ``"call"``, ``"teardown"``.
        :param str key:
            Name of the section, can be customized at will. Pytest uses ``"stdout"`` and
            ``"stderr"`` internally.

        :param str content:
            The full contents as a string.
        
