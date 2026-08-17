---
style: sphinx
---

## <module>#if:TYPE_CHECKING/import:_pytest.main {lead}
Imported here due to circular import.

## iterparentnodeids {doc}
Return the parent node IDs of a given node ID, inclusive.

    For the node ID

        "testing/code/test_excinfo.py::TestFormattedExcinfo::test_repr_source"

    the result would be

        ""
        "testing"
        "testing/code"
        "testing/code/test_excinfo.py"
        "testing/code/test_excinfo.py::TestFormattedExcinfo"
        "testing/code/test_excinfo.py::TestFormattedExcinfo::test_repr_source"

    Note that / components are only considered until the first ::.
    

## iterparentnodeids#yield {lead}
The root Session node - always present.

## iterparentnodeids#while:True~1 {lead}
Eagerly consume SEP parts until first colons.

## iterparentnodeids#while:True~2 {lead}
Eagerly consume :: parts.

## iterparentnodeids#if:nodeid {lead}
The node ID itself.

## Node {doc}
Base class for Collector and Item, the components of the test
    collection tree.

    Collector subclasses have children; Items are leaf nodes.
    

## Node.fspath {lead}
Implemented in the legacypath plugin.
: A ``LEGACY_PATH`` copy of the :attr:`path` attribute. Intended for usage
: for methods not migrated to ``pathlib.Path`` yet, such as
: :meth:`Item.reportinfo`. Will be deprecated in a future release, prefer
: using :attr:`path` instead.

## Node.__slots__ {lead}
Use __slots__ to make attribute access faster.
Note that __dict__ is still available.

## Node.name {lead}
: A unique name within the scope of the parent node.

## Node.parent {lead}
: The parent collector node.

## Node.config {lead}
: The pytest config object.

## Node.session {lead}
: The pytest session this node is part of.

## Node.path {lead}
: Filesystem path where this node was collected from (can be None).

## Node.keywords {lead}
The explicit annotation is to avoid publicly exposing NodeKeywords.
: Keywords/markers collected from all scopes.

## Node.own_markers {lead}
: The marker objects belonging to this node.

## Node.extra_keyword_matches {lead}
: Allow adding of extra keywords to use for matching.

## Node.stash {lead}
: A place where plugins can store information on the node for their
: own use.
:
: :type: Stash

## Node._store {lead}
Deprecated alias. Was never public. Can be removed in a few releases.

## Node.from_parent {doc}
Public constructor for Nodes.

        This indirection got introduced in order to enable removing
        the fragile logic from the node constructors.

        Subclasses can use ``super().from_parent(...)`` when overriding the
        construction.

        :param parent: The parent node of this Node.
        

## Node.ihook {doc}
fspath-sensitive hook proxy used to call pytest hooks.

## Node.warn {doc}
Issue a warning for this Node.

        Warnings will be displayed after the test session, unless explicitly suppressed.

        :param Warning warning:
            The warning instance to issue.

        :raises ValueError: If ``warning`` instance is not a subclass of Warning.

        Example usage:

        .. code-block:: python

            node.warn(PytestWarning("some message"))
            node.warn(UserWarning("some message"))

        .. versionchanged:: 6.2
            Any subclass of :class:`Warning` is now accepted, rather than only
            :class:`PytestWarning <pytest.PytestWarning>` subclasses.
        

## Node.warn#if:not isinstance(warning, Warning) {lead}
enforce type checks here to avoid getting a generic type error later otherwise.

## Node.nodeid#decorator:property {lead}
Methods for ordering nodes.

## Node.nodeid {doc}
A ::-separated string denoting its collection tree address.

## Node.listchain {doc}
Return list of all parent collectors up to self, starting from
        the root of collection tree.

## Node.add_marker {doc}
Dynamically add a marker object to the node.

        :param append:
            Whether to append the marker, or prepend it.
        

## Node.iter_markers {doc}
Iterate over all markers of the node.

        :param name: If given, filter the results by the name attribute.
        

## Node.iter_markers_with_node {doc}
Iterate over all markers of the node.

        :param name: If given, filter the results by the name attribute.
        :returns: An iterator of (node, mark) tuples.
        

## Node.get_closest_marker~3 {doc}
Return the first marker matching the name, from closest (for
        example function) to farther level (for example module level).

        :param default: Fallback return value if no marker was found.
        :param name: Name to filter by.
        

## Node.listextrakeywords {doc}
Return a set of all extra keywords in self and any parents.

## Node.addfinalizer {doc}
Register a function to be called when this node is finalized.

        This method can only be called when this node is active
        in a setup chain, for example during self.setup().
        

## Node.getparent {doc}
Get the next parent node (including self) which is an instance of
        the given class.

## Node._repr_failure_py#if:style is None {lead}
XXX should excinfo.getrepr record all data and toterminal() process it?

## Node._repr_failure_py#try {lead}
excinfo.getrepr() formats paths relative to the CWD if `abspath` is False.
It is possible for a fixture/test to change the CWD while this code runs, which
would then result in the user seeing confusing paths in the failure message.
To fix this, if the CWD changed, always display the full absolute path.
It will be better to just always display paths relative to invocation_dir, but
this requires a lot of plumbing (#6428).

## Node._repr_failure_py#return/arg:tbfilter {trail}
pruned already, or in --fulltrace mode.

## Node.repr_failure {doc}
Return a representation of a collection or test failure.

        .. seealso:: :ref:`non-python tests`

        :param excinfo: Exception information for the failure.
        

## get_fslocation_from_item {doc}
Try to extract the actual location from a node, depending on available attributes:

    * "location": a pair (path, lineno)
    * "obj": a Python object that the node wraps.
    * "fspath": just a path

    :rtype: A tuple of (str|Path, int) with filename and line number.
    

## get_fslocation_from_item#assign:location {lead}
See Item.location.

## Collector {doc}
Collector instances create children through collect() and thus
    iteratively build a tree.

## Collector.CollectError {doc}
An error during collection, contains a custom message.

## Collector.collect {doc}
Return a list of children (items and collectors) for this
        collection node.

## Collector.repr_failure {lead}
TODO: This omits the style= parameter which breaks Liskov Substitution.

## Collector.repr_failure {doc}
Return a representation of a collection failure.

        :param excinfo: Exception information for the failure.
        

## Collector.repr_failure#assign:tbstyle {lead}
Respect explicit tbstyle option, but default to "short"
(_repr_failure_py uses "long" with "fulltrace" option always).

## FSCollector.from_parent {doc}
The public constructor.

## File {doc}
Base class for collecting tests from a file.

    :ref:`non-python tests`.
    

## Item {doc}
A basic test invocation item.

    Note that for a single function there might be multiple test invocation items.
    

## Item.__init__#call:super().__init__ {lead}
The first two arguments are intentionally passed positionally,
to keep plugins who define a node type which inherits from
(pytest.Item, pytest.File) working (see issue #8435).
They can be made kwargs when the deprecation above is done.

## Item.user_properties {lead}
: A list of tuples (name, value) that holds user defined properties
: for this test.

## Item._check_item_and_collector_diamond_inheritance {doc}

        Check if the current type inherits from both File and Collector
        at the same time, emitting a warning accordingly (#8447).
        

## Item._check_item_and_collector_diamond_inheritance#assign:attr_name {lead}
We inject an attribute in the type to avoid issuing this warning
for the same class more than once, which is not helpful.
It is a hack, but was deemed acceptable in order to avoid
flooding the user in the common case.

## Item.runtest {doc}
Run the test case for this item.

        Must be implemented by subclasses.

        .. seealso:: :ref:`non-python tests`
        

## Item.add_report_section {doc}
Add a new report section, similar to what's done internally to add
        stdout and stderr captured output::

            item.add_report_section("call", "stdout", "report section contents")

        :param str when:
            One of the possible capture states, ``"setup"``, ``"call"``, ``"teardown"``.
        :param str key:
            Name of the section, can be customized at will. Pytest uses ``"stdout"`` and
            ``"stderr"`` internally.
        :param str content:
            The full contents as a string.
        

## Item.reportinfo {doc}
Get location information for this item for test reports.

        Returns a tuple with three elements:

        - The path of the test (default ``self.path``)
        - The line number of the test (default ``None``)
        - A name of the test to be shown (default ``""``)

        .. seealso:: :ref:`non-python tests`
        
