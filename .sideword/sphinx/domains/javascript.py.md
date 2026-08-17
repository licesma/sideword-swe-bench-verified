---
style: sphinx
---

## <module> {doc}

    sphinx.domains.javascript
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    The JavaScript domain.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## JSObject {doc}

    Description of a JavaScript object.
    

## JSObject.has_arguments {lead}
: If set to ``True`` this object is callable and a `desc_parameterlist` is
: added

## JSObject.display_prefix {lead}
: what is displayed right before the documentation entry

## JSObject.allow_nesting {lead}
: If ``allow_nesting`` is ``True``, the object prefixes will be accumulated
: based on directive nesting

## JSObject.handle_signature {doc}
Breaks down construct signatures

        Parses out prefix and argument list from construct definition. The
        namespace and class will be determined by the nesting of domain
        directives.
        

## JSObject.handle_signature#assign:prefix {lead}
If construct is nested, prefix the current prefix

## JSObject.add_target_and_index#assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## JSObject.before_content {doc}
Handle object nesting before content

        :py:class:`JSObject` represents JavaScript language constructs. For
        constructs that are nestable, this method will build up a stack of the
        nesting hierarchy so that it can be later de-nested correctly, in
        :py:meth:`after_content`.

        For constructs that aren't nestable, the stack is bypassed, and instead
        only the most recent object is tracked. This object prefix name will be
        removed with :py:meth:`after_content`.

        The following keys are used in ``self.env.ref_context``:

            js:objects
                Stores the object prefix history. With each nested element, we
                add the object prefix to this list. When we exit that object's
                nesting level, :py:meth:`after_content` is triggered and the
                prefix is removed from the end of the list.

            js:object
                Current object prefix. This should generally reflect the last
                element in the prefix history
        

## JSObject.after_content {doc}
Handle object de-nesting after content

        If this class is a nestable object, removing the last nested class prefix
        ends further nesting in the object.

        If this class is not a nestable object, the list of classes should not
        be altered as we didn't affect the nesting levels in
        :py:meth:`before_content`.
        

## JSObject.make_old_id {doc}
Generate old styled node_id for JS objects.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## JSCallable {doc}
Description of a JavaScript function, method or constructor.

## JSConstructor {doc}
Like a callable but with a different prefix.

## JSModule {doc}

    Directive to mark description of a new JavaScript module.

    This directive specifies the module name that will be used by objects that
    follow this directive.

    Options
    -------

    noindex
        If the ``noindex`` option is specified, no linkable elements will be
        created, and the module won't be added to the global module index. This
        is useful for splitting up the module definition across multiple
        sections or files.

    :param mod_name: Module name
    

## JSModule.run#if:not noindex/call:domain.note_object {lead}
Make a duplicate entry in 'objects' to facilitate searching for
the module in JavaScriptDomain.find_obj()

## JSModule.run#if:not noindex/assign:old_node_id {lead}
Assign old styled node_id not to break old hyperlinks (if possible)
Note: Will be removed in Sphinx-5.0 (RemovedInSphinx50Warning)

## JSModule.make_old_id {doc}
Generate old styled node_id for JS modules.

        .. note:: Old Styled node_id was used until Sphinx-3.0.
                  This will be removed in Sphinx-5.0.
        

## JSXRefRole.process_link#assign:refnode['js:object'] {lead}
basically what sphinx.domains.python.PyXRefRole does

## JavaScriptDomain {doc}
JavaScript language domain.

## JavaScriptDomain.object_types {lead}
if you add a new object type make sure to edit JSObject.get_index_string

## JavaScriptDomain.initial_data#key:objects {trail}
fullname -> docname, node_id, objtype

## JavaScriptDomain.initial_data#key:modules {trail}
modname  -> docname, node_id

## JavaScriptDomain.objects#return/arg:'objects' {trail}
fullname -> docname, node_id, objtype

## JavaScriptDomain.modules#return/arg:'modules' {trail}
modname -> docname, node_id

## JavaScriptDomain.merge_domaindata#for:fullname, (fn, node_id, objtype) in otherdata['objects'].items() {lead}
XXX check duplicates
