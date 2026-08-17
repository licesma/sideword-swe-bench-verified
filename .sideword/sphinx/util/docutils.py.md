---
style: plain
---

## <module> {doc}
Utility functions for docutils.

## _DEPRECATED_OBJECTS {lead}
deprecated name -> (object to return, canonical path or empty string)

## docutils_namespace {doc}
Create namespace for reST parsers.

## is_directive_registered {doc}
Check the *name* directive is already registered.

## register_directive {doc}
Register a directive to docutils.

    This modifies global state of docutils.  So it is better to use this
    inside ``docutils_namespace()`` to prevent side-effects.
    

## is_role_registered {doc}
Check the *name* role is already registered.

## register_role {doc}
Register a role to docutils.

    This modifies global state of docutils.  So it is better to use this
    inside ``docutils_namespace()`` to prevent side-effects.
    

## unregister_role {doc}
Unregister a role from docutils.

## is_node_registered {doc}
Check the *node* is already registered.

## register_node {doc}
Register a node to docutils.

    This modifies global state of some visitors.  So it is better to use this
    inside ``docutils_namespace()`` to prevent side-effects.
    

## unregister_node {doc}
Unregister a node from docutils.

    This is inverse of ``nodes._add_nodes_class_names()``.
    

## patched_get_language {doc}
Patch docutils.languages.get_language() temporarily.

    This ignores the second argument ``reporter`` to suppress warnings.
    refs: https://github.com/sphinx-doc/sphinx/issues/3788
    

## patched_get_language#try/finally/assign:docutils.languages.get_language {lead}
restore original implementations

## patched_rst_get_language {doc}
Patch docutils.parsers.rst.languages.get_language().
    Starting from docutils 0.17, get_language() in ``rst.languages``
    also has a reporter, which needs to be disabled temporarily.

    This should also work for old versions of docutils,
    because reporter is none by default.

    refs: https://github.com/sphinx-doc/sphinx/issues/10179
    

## patched_rst_get_language#try/finally/assign:docutils.parsers.rst.languages.get_language {lead}
restore original implementations

## using_user_docutils_conf {doc}
Let docutils know the location of ``docutils.conf`` for Sphinx.

## du19_footnotes#if:docutils.__version_info__[:2] == (0, 18) {lead}
Only apply on Docutils 0.18 or 0.18.1, as 0.17 and earlier used a <dl> based
approach, and 0.19 and later use the fixed approach by default.

## patch_docutils {doc}
Patch to docutils temporarily.

## CustomReSTDispatcher {doc}
Custom reST's mark-up dispatcher.

    This replaces docutils's directives and roles dispatch mechanism for reST parser
    by original one temporarily.
    

## sphinx_domains {doc}
Monkey-patch directive and role dispatch, so that domain-specific
    markup takes precedence.
    

## sphinx_domains.lookup_domain_element {doc}
Lookup a markup element (directive or role), given its name which can
        be a full name (with domain).
        

## sphinx_domains.lookup_domain_element#if:':' in name {lead}
explicit domain given?

## sphinx_domains.lookup_domain_element#if:':' in name/else {lead}
else look in the default domain

## sphinx_domains.lookup_domain_element#assign:element {lead}
always look in the std domain

## LoggingReporter.from_reporter {doc}
Create an instance of LoggingReporter from other reporter object.

## NullReporter {doc}
A dummy reporter; write nothing.

## switch_source_input {doc}
Switch current source input of state temporarily.

## switch_source_input#try/assign:get_source_and_line {lead}
remember the original ``get_source_and_line()`` method

## switch_source_input#try/assign:state_machine {lead}
replace it by new one

## switch_source_input#try/finally/assign:state.memo.reporter.get_source_and_line {lead}
restore the method

## SphinxFileOutput {doc}
Better FileOutput class for Sphinx.

## SphinxFileOutput.write#if:self.destination_path and self.autoclose and 'b' not in self.mode and self.overwrite_if_changed and os.path.exists(self.destination_path)/with:open(self.destination_path, encoding=self.encoding)/if:f.read() == data {lead}
skip writing: content not changed

## SphinxDirective {doc}
A base class for Sphinx directives.

    This class provides helper methods for Sphinx directives.

    .. note:: The subclasses of this class might not work with docutils.
              This class is strongly coupled with Sphinx.
    

## SphinxDirective.env {doc}
Reference to the :class:`.BuildEnvironment` object.

## SphinxDirective.config {doc}
Reference to the :class:`.Config` object.

## SphinxDirective.get_source_info {doc}
Get source and line number.

## SphinxDirective.set_source_info {doc}
Set source and line number to the node.

## SphinxDirective.get_location {doc}
Get current location info for logging.

## SphinxRole {doc}
A base class for Sphinx roles.

    This class provides helper methods for Sphinx roles.

    .. note:: The subclasses of this class might not work with docutils.
              This class is strongly coupled with Sphinx.
    

## SphinxRole.name {trail}
: The role name actually used in the document.

## SphinxRole.rawtext {trail}
: A string containing the entire interpreted text input.

## SphinxRole.text {trail}
: The interpreted text content.

## SphinxRole.lineno {trail}
: The line number where the interpreted text begins.

## SphinxRole.inliner {trail}
: The ``docutils.parsers.rst.states.Inliner`` object.

## SphinxRole.options {trail}
: A dictionary of directive options for customization

## SphinxRole.options {post}
: (from the "role" directive).

## SphinxRole.content {trail}
: A list of strings, the directive content for customization

## SphinxRole.content {post}
: (from the "role" directive).

## SphinxRole.__call__#if:name {lead}
guess role type

## SphinxRole.env {doc}
Reference to the :class:`.BuildEnvironment` object.

## SphinxRole.config {doc}
Reference to the :class:`.Config` object.

## SphinxRole.get_location {doc}
Get current location info for logging.

## ReferenceRole {doc}
A base class for reference roles.

    The reference roles can accept ``link title <target>`` style as a text for
    the role.  The parsed result; link title and target will be stored to
    ``self.title`` and ``self.target``.
    

## ReferenceRole.has_explicit_title {trail}
: A boolean indicates the role has explicit title or not.

## ReferenceRole.disabled {trail}
: A boolean indicates the reference is disabled.

## ReferenceRole.title {trail}
: The link title for the interpreted text.

## ReferenceRole.target {trail}
: The link target for the interpreted text.

## ReferenceRole.explicit_title_re {lead}
\x00 means the "<" was backslash-escaped

## ReferenceRole.__call__#assign:self.disabled {lead}
if the first character is a bang, don't cross-reference at all

## SphinxTranslator {doc}
A base class for Sphinx translators.

    This class adds a support for visitor/departure method for super node class
    if visitor/departure method for node class is not found.

    It also provides helper methods for Sphinx translators.

    .. note:: The subclasses of this class might not work with docutils.
              This class is strongly coupled with Sphinx.
    

## SphinxTranslator.dispatch_visit {doc}

        Dispatch node to appropriate visitor method.
        The priority of visitor method is:

        1. ``self.visit_{node_class}()``
        2. ``self.visit_{super_node_class}()``
        3. ``self.unknown_visit()``
        

## SphinxTranslator.dispatch_departure {doc}

        Dispatch node to appropriate departure method.
        The priority of departure method is:

        1. ``self.depart_{node_class}()``
        2. ``self.depart_{super_node_class}()``
        3. ``self.unknown_departure()``
        

## __document_cache__ {lead}
cache a vanilla instance of nodes.document
Used in new_document() function

## new_document {doc}
Return a new empty document object.  This is an alternative of docutils'.

    This is a simple wrapper for ``docutils.utils.new_document()``.  It
    caches the result of docutils' and use it on second call for instantiation.
    This makes an instantiation of document nodes much faster.
    

## new_document#if:settings is None/assign:settings {lead}
Make a copy of the cached settings to accelerate instantiation

## new_document#import:sphinx {lead}
Create a new instance of nodes.document using cached reporter
