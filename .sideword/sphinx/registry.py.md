---
style: plain
---

## <module> {doc}

    sphinx.registry
    ~~~~~~~~~~~~~~~

    Sphinx component registry.

    :copyright: Copyright 2007-2016 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## EXTENSION_BLACKLIST {lead}
list of deprecated extensions. Keys are extension name.
Values are Sphinx version that merge the extension.

## SphinxComponentRegistry.autodoc_attrgettrs {lead}
: special attrgetter for autodoc; class object -> attrgetter

## SphinxComponentRegistry.builders {lead}
: builders; a dict of builder name -> bulider class

## SphinxComponentRegistry.documenters {lead}
: autodoc documenters; a dict of documenter name -> documenter class

## SphinxComponentRegistry.css_files {lead}
: css_files; a list of tuple of filename and attributes

## SphinxComponentRegistry.domains {lead}
: domains; a dict of domain name -> domain class

## SphinxComponentRegistry.domain_directives {lead}
: additional directives for domains
: a dict of domain name -> dict of directive name -> directive

## SphinxComponentRegistry.domain_indices {lead}
: additional indices for domains
: a dict of domain name -> list of index class

## SphinxComponentRegistry.domain_object_types {lead}
: additional object types for domains
: a dict of domain name -> dict of objtype name -> objtype

## SphinxComponentRegistry.domain_roles {lead}
: additional roles for domains
: a dict of domain name -> dict of role name -> role impl.

## SphinxComponentRegistry.enumerable_nodes {lead}
: additional enumerable nodes
: a dict of node class -> tuple of figtype and title_getter function

## SphinxComponentRegistry.html_inline_math_renderers {lead}
: HTML inline and block math renderers
: a dict of name -> tuple of visit function and depart function

## SphinxComponentRegistry.js_files {lead}
: js_files; list of JS paths or URLs

## SphinxComponentRegistry.latex_packages {lead}
: LaTeX packages; list of package names and its options

## SphinxComponentRegistry.post_transforms {lead}
: post transforms; list of transforms

## SphinxComponentRegistry.source_parsers {lead}
: source paresrs; file type -> parser class

## SphinxComponentRegistry.source_inputs {lead}
: source inputs; file type -> input class

## SphinxComponentRegistry.source_suffix {lead}
: source suffix: suffix -> file type

## SphinxComponentRegistry.translators {lead}
: custom translators; builder name -> translator class

## SphinxComponentRegistry.translation_handlers {lead}
: custom handlers for translators
: a dict of builder name -> dict of node name -> visitor and departure functions

## SphinxComponentRegistry.transforms {lead}
: additional transforms; list of transforms

## SphinxComponentRegistry.create_domains#for:DomainClass in self.domains.values()/call:domain.directives.update {lead}
transplant components added by extensions

## SphinxComponentRegistry.add_object_type#assign:directive {lead}
create a subclass of GenericObject as the new directive

## SphinxComponentRegistry.add_crossref_type#assign:directive {lead}
create a subclass of Target as the new directive

## SphinxComponentRegistry.add_source_parser#for:filetype in parser.supported {lead}
create a map from filetype to parser

## SphinxComponentRegistry.get_source_input#try/except:KeyError/try/return {lead}
use special source_input for unknown filetype

## SphinxComponentRegistry.add_translation_handlers#for:builder_name, handlers in kwargs.items()/try/assign:visit, depart {trail}
unpack once for assertion

## SphinxComponentRegistry.create_translator#assign:handlers {lead}
transplant handlers for custom nodes to translator instance

## SphinxComponentRegistry.create_translator#if:handlers is None/assign:handlers {lead}
retry with builder.format

## SphinxComponentRegistry.load_extension {doc}
Load a Sphinx extension.

## SphinxComponentRegistry.load_extension#if:extname in app.extensions {trail}
already loaded

## SphinxComponentRegistry.load_extension#assign:prefix {lead}
update loading context

## SphinxComponentRegistry.load_extension#with:prefixed_warnings(prefix)/if:setup is None/else/try/except:VersionRequirementError/raise:VersionRequirementError {lead}
add the extension name to the version required

## merge_source_suffix {doc}
Merge source_suffix which specified by user and added by extensions.

## merge_source_suffix#for:suffix, filetype in app.registry.source_suffix.items()/if:suffix not in app.config.source_suffix/elif:app.config.source_suffix[suffix] is None/assign:app.config.source_suffix[suffix] {lead}
filetype is not specified (default filetype).
So it overrides default filetype by extensions setting.

## merge_source_suffix#assign:app.registry.source_suffix {lead}
copy config.source_suffix to registry
