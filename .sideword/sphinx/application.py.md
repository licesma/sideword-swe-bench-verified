---
style: plain
---

## <module> {doc}

    sphinx.application
    ~~~~~~~~~~~~~~~~~~

    Sphinx application class and extensibility interface.

    Gracefully adapted from the TextPress system by Armin.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

## builtin_extensions#item:'sphinx.environment.collectors.dependencies' {lead}
collectors should be loaded by specific order

## builtin_extensions#item:'sphinxcontrib.applehelp' {lead}
1st party extensions

## builtin_extensions#item:'alabaster' {lead}
Strictly, alabaster theme is not a builtin extension,
but it is loaded automatically to use it as default theme.

## Sphinx {doc}
The main application class and extensibility interface.

    :ivar srcdir: Directory containing source.
    :ivar confdir: Directory containing ``conf.py``.
    :ivar doctreedir: Directory for storing pickled doctrees.
    :ivar outdir: Directory for storing build documents.
    

## Sphinx.srcdir {lead}
validate provided directories

## Sphinx.__init__#if:self.confdir {trail}
confdir is optional

## Sphinx.messagelog {lead}
keep last few messages for traceback
This will be filled by sphinx.util.logging.LastMessagesWriter

## Sphinx.__init__#call:logger.info {lead}
say hello to the world

## Sphinx.__init__#if:sys.version_info > (3, 8) and platform.system() == 'Darwin' and parallel > 1 {lead}
notice for parallel build on macOS and py38+

## Sphinx.statuscode {lead}
status code for command-line application

## Sphinx.tags {lead}
read config

## Sphinx.__init__#call:self.config.pre_init_values {lead}
initialize some limited config variables before initialize i18n and loading
extensions

## Sphinx.__init__#call:self._init_i18n {lead}
set up translation infrastructure

## Sphinx.__init__#if:self.config.needs_sphinx and self.config.needs_sphinx > sphinx.__display_version__ {lead}
check the Sphinx version if requested

## Sphinx.__init__#if:self.confdir is None~2 {lead}
set confdir to srcdir if -C given (!= no confdir); a few pieces
of code expect a confdir to be set

## Sphinx.__init__#for:extension in builtin_extensions {lead}
load all built-in extension modules

## Sphinx.__init__#for:extension in self.config.extensions {lead}
load all user-given extension modules

## Sphinx.__init__#call:self.preload_builder {lead}
preload builder module (before init config values)

## Sphinx.__init__#if:self.config.setup {lead}
the config file itself can be an extension

## Sphinx.__init__#call:self.config.init_values {lead}
now that we know all config values, collect them from conf.py

## Sphinx.__init__#assign:self.project~2 {lead}
create the project

## Sphinx.__init__#assign:self.builder~2 {lead}
create the builder

## Sphinx.__init__#call:self._init_env {lead}
set up the build environment

## Sphinx.__init__#call:self._init_builder {lead}
set up the builder

## Sphinx._init_i18n {doc}
Load translated strings from the configured localedirs if enabled in
        the configuration.
        

## Sphinx._init_i18n#if:self.config.language is None/else/assign:repo {lead}
compile mo files if sphinx.po file in user locale directories are updated

## Sphinx._init_i18n#if:self.config.language is None/else/if:has_translation or self.config.language == 'en'/call:logger.info {lead}
"en" never needs to be translated

## Sphinx.build {lead}
---- main "build" method -------------------------------------------------

## Sphinx.build#try/except:Exception/assign:envfile {lead}
delete the saved env to force a fresh build next time

## Sphinx.setup_extension {lead}
---- general extensibility interface -------------------------------------

## Sphinx.setup_extension {doc}
Import and setup a Sphinx extension module.

        Load the extension given by the module *name*.  Use this if your
        extension needs the features provided by another extension.  No-op if
        called twice.
        

## Sphinx.require_sphinx {doc}
Check the Sphinx version if requested.

        Compare *version* (which must be a ``major.minor`` version string, e.g.
        ``'1.1'``) with the version of the running Sphinx, and abort the build
        when it is too old.

        .. versionadded:: 1.0
        

## Sphinx.connect {lead}
event interface

## Sphinx.connect {doc}
Register *callback* to be called when *event* is emitted.

        For details on available core events and the arguments of callback
        functions, please see :ref:`events`.

        Registered callbacks will be invoked on event in the order of *priority* and
        registration.  The priority is ascending order.

        The method returns a "listener ID" that can be used as an argument to
        :meth:`disconnect`.

        .. versionchanged:: 3.0

           Support *priority*
        

## Sphinx.disconnect {doc}
Unregister callback by *listener_id*.

## Sphinx.emit {doc}
Emit *event* and pass *arguments* to the callback functions.

        Return the return values of all callbacks as a list.  Do not emit core
        Sphinx events in extensions!

        .. versionchanged:: 3.1

           Added *allowed_exceptions* to specify path-through exceptions
        

## Sphinx.emit_firstresult {doc}
Emit *event* and pass *arguments* to the callback functions.

        Return the result of the first callback that doesn't return ``None``.

        .. versionadded:: 0.5
        .. versionchanged:: 3.1

           Added *allowed_exceptions* to specify path-through exceptions
        

## Sphinx.add_builder {lead}
registering addon parts

## Sphinx.add_builder {doc}
Register a new builder.

        *builder* must be a class that inherits from :class:`~sphinx.builders.Builder`.

        If *override* is True, the given *builder* is forcedly installed even if
        a builder having the same name is already installed.

        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_config_value {lead}
TODO(stephenfin): Describe 'types' parameter

## Sphinx.add_config_value {doc}
Register a configuration value.

        This is necessary for Sphinx to recognize new values and set default
        values accordingly.  The *name* should be prefixed with the extension
        name, to avoid clashes.  The *default* value can be any Python object.
        The string value *rebuild* must be one of those values:

        * ``'env'`` if a change in the setting only takes effect when a
          document is parsed -- this means that the whole environment must be
          rebuilt.
        * ``'html'`` if a change in the setting needs a full rebuild of HTML
          documents.
        * ``''`` if a change in the setting will not need any special rebuild.

        .. versionchanged:: 0.6
           Changed *rebuild* from a simple boolean (equivalent to ``''`` or
           ``'env'``) to a string.  However, booleans are still accepted and
           converted internally.

        .. versionchanged:: 0.4
           If the *default* value is a callable, it will be called with the
           config object as its argument in order to get the default value.
           This can be used to implement config values whose default depends on
           other values.
        

## Sphinx.add_event {doc}
Register an event called *name*.

        This is needed to be able to emit it.
        

## Sphinx.set_translator {doc}
Register or override a Docutils translator class.

        This is used to register a custom output translator or to replace a
        builtin translator.  This allows extensions to use custom translator
        and define custom nodes for the translator (see :meth:`add_node`).

        If *override* is True, the given *translator_class* is forcedly installed even if
        a translator for *name* is already installed.

        .. versionadded:: 1.3
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_node {doc}
Register a Docutils node class.

        This is necessary for Docutils internals.  It may also be used in the
        future to validate nodes in the parsed documents.

        Node visitor functions for the Sphinx HTML, LaTeX, text and manpage
        writers can be given as keyword arguments: the keyword should be one or
        more of ``'html'``, ``'latex'``, ``'text'``, ``'man'``, ``'texinfo'``
        or any other supported translators, the value a 2-tuple of ``(visit,
        depart)`` methods.  ``depart`` can be ``None`` if the ``visit``
        function raises :exc:`docutils.nodes.SkipNode`.  Example:

        .. code-block:: python

           class math(docutils.nodes.Element): pass

           def visit_math_html(self, node):
               self.body.append(self.starttag(node, 'math'))
           def depart_math_html(self, node):
               self.body.append('</math>')

           app.add_node(math, html=(visit_math_html, depart_math_html))

        Obviously, translators for which you don't specify visitor methods will
        choke on the node when encountered in a document to translate.

        If *override* is True, the given *node* is forcedly installed even if
        a node having the same name is already installed.

        .. versionchanged:: 0.5
           Added the support for keyword arguments giving visit functions.
        

## Sphinx.add_enumerable_node {doc}
Register a Docutils node class as a numfig target.

        Sphinx numbers the node automatically. And then the users can refer it
        using :rst:role:`numref`.

        *figtype* is a type of enumerable nodes.  Each figtypes have individual
        numbering sequences.  As a system figtypes, ``figure``, ``table`` and
        ``code-block`` are defined.  It is able to add custom nodes to these
        default figtypes.  It is also able to define new custom figtype if new
        figtype is given.

        *title_getter* is a getter function to obtain the title of node.  It
        takes an instance of the enumerable node, and it must return its title
        as string.  The title is used to the default title of references for
        :rst:role:`ref`.  By default, Sphinx searches
        ``docutils.nodes.caption`` or ``docutils.nodes.title`` from the node as
        a title.

        Other keyword arguments are used for node visitor functions. See the
        :meth:`.Sphinx.add_node` for details.

        If *override* is True, the given *node* is forcedly installed even if
        a node having the same name is already installed.

        .. versionadded:: 1.4
        

## Sphinx.add_directive {doc}
Register a Docutils directive.

        *name* must be the prospective directive name.  *cls* is a directive
        class which inherits ``docutils.parsers.rst.Directive``.  For more
        details, see `the Docutils docs
        <http://docutils.sourceforge.net/docs/howto/rst-directives.html>`_ .

        For example, a custom directive named ``my-directive`` would be added
        like this:

        .. code-block:: python

           from docutils.parsers.rst import Directive, directives

           class MyDirective(Directive):
               has_content = True
               required_arguments = 1
               optional_arguments = 0
               final_argument_whitespace = True
               option_spec = {
                   'class': directives.class_option,
                   'name': directives.unchanged,
               }

               def run(self):
                   ...

           def setup(app):
               add_directive('my-directive', MyDirective)

        If *override* is True, the given *cls* is forcedly installed even if
        a directive named as *name* is already installed.

        .. versionchanged:: 0.6
           Docutils 0.5-style directive classes are now supported.
        .. deprecated:: 1.8
           Docutils 0.4-style (function based) directives support is deprecated.
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_role {doc}
Register a Docutils role.

        *name* must be the role name that occurs in the source, *role* the role
        function. Refer to the `Docutils documentation
        <http://docutils.sourceforge.net/docs/howto/rst-roles.html>`_ for
        more information.

        If *override* is True, the given *role* is forcedly installed even if
        a role named as *name* is already installed.

        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_generic_role {doc}
Register a generic Docutils role.

        Register a Docutils role that does nothing but wrap its contents in the
        node given by *nodeclass*.

        If *override* is True, the given *nodeclass* is forcedly installed even if
        a role named as *name* is already installed.

        .. versionadded:: 0.6
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_generic_role#call:logger.debug {lead}
Don't use ``roles.register_generic_role`` because it uses
``register_canonical_role``.

## Sphinx.add_domain {doc}
Register a domain.

        Make the given *domain* (which must be a class; more precisely, a
        subclass of :class:`~sphinx.domains.Domain`) known to Sphinx.

        If *override* is True, the given *domain* is forcedly installed even if
        a domain having the same name is already installed.

        .. versionadded:: 1.0
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_directive_to_domain {doc}
Register a Docutils directive in a domain.

        Like :meth:`add_directive`, but the directive is added to the domain
        named *domain*.

        If *override* is True, the given *directive* is forcedly installed even if
        a directive named as *name* is already installed.

        .. versionadded:: 1.0
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_role_to_domain {doc}
Register a Docutils role in a domain.

        Like :meth:`add_role`, but the role is added to the domain named
        *domain*.

        If *override* is True, the given *role* is forcedly installed even if
        a role named as *name* is already installed.

        .. versionadded:: 1.0
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_index_to_domain {doc}
Register a custom index for a domain.

        Add a custom *index* class to the domain named *domain*.  *index* must
        be a subclass of :class:`~sphinx.domains.Index`.

        If *override* is True, the given *index* is forcedly installed even if
        an index having the same name is already installed.

        .. versionadded:: 1.0
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_object_type {doc}
Register a new object type.

        This method is a very convenient way to add a new :term:`object` type
        that can be cross-referenced.  It will do this:

        - Create a new directive (called *directivename*) for documenting an
          object.  It will automatically add index entries if *indextemplate*
          is nonempty; if given, it must contain exactly one instance of
          ``%s``.  See the example below for how the template will be
          interpreted.
        - Create a new role (called *rolename*) to cross-reference to these
          object descriptions.
        - If you provide *parse_node*, it must be a function that takes a
          string and a docutils node, and it must populate the node with
          children parsed from the string.  It must then return the name of the
          item to be used in cross-referencing and index entries.  See the
          :file:`conf.py` file in the source for this documentation for an
          example.
        - The *objname* (if not given, will default to *directivename*) names
          the type of object.  It is used when listing objects, e.g. in search
          results.

        For example, if you have this call in a custom Sphinx extension::

           app.add_object_type('directive', 'dir', 'pair: %s; directive')

        you can use this markup in your documents::

           .. rst:directive:: function

              Document a function.

           <...>

           See also the :rst:dir:`function` directive.

        For the directive, an index entry will be generated as if you had prepended ::

           .. index:: pair: function; directive

        The reference node will be of class ``literal`` (so it will be rendered
        in a proportional font, as appropriate for code) unless you give the
        *ref_nodeclass* argument, which must be a docutils node class.  Most
        useful are ``docutils.nodes.emphasis`` or ``docutils.nodes.strong`` --
        you can also use ``docutils.nodes.generated`` if you want no further
        text decoration.  If the text should be treated as literal (e.g. no
        smart quote replacement), but not have typewriter styling, use
        ``sphinx.addnodes.literal_emphasis`` or
        ``sphinx.addnodes.literal_strong``.

        For the role content, you have the same syntactical possibilities as
        for standard Sphinx roles (see :ref:`xref-syntax`).

        If *override* is True, the given object_type is forcedly installed even if
        an object_type having the same name is already installed.

        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_crossref_type {doc}
Register a new crossref object type.

        This method is very similar to :meth:`add_object_type` except that the
        directive it generates must be empty, and will produce no output.

        That means that you can add semantic targets to your sources, and refer
        to them using custom roles instead of generic ones (like
        :rst:role:`ref`).  Example call::

           app.add_crossref_type('topic', 'topic', 'single: %s',
                                 docutils.nodes.emphasis)

        Example usage::

           .. topic:: application API

           The application API
           -------------------

           Some random text here.

           See also :topic:`this section <application API>`.

        (Of course, the element following the ``topic`` directive needn't be a
        section.)

        If *override* is True, the given crossref_type is forcedly installed even if
        a crossref_type having the same name is already installed.

        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_transform {doc}
Register a Docutils transform to be applied after parsing.

        Add the standard docutils :class:`Transform` subclass *transform* to
        the list of transforms that are applied after Sphinx parses a reST
        document.

        .. list-table:: priority range categories for Sphinx transforms
           :widths: 20,80

           * - Priority
             - Main purpose in Sphinx
           * - 0-99
             - Fix invalid nodes by docutils. Translate a doctree.
           * - 100-299
             - Preparation
           * - 300-399
             - early
           * - 400-699
             - main
           * - 700-799
             - Post processing. Deadline to modify text and referencing.
           * - 800-899
             - Collect referencing and referenced nodes. Domain processing.
           * - 900-999
             - Finalize and clean up.

        refs: `Transform Priority Range Categories`__

        __ http://docutils.sourceforge.net/docs/ref/transforms.html#transform-priority-range-categories
        

## Sphinx.add_post_transform {doc}
Register a Docutils transform to be applied before writing.

        Add the standard docutils :class:`Transform` subclass *transform* to
        the list of transforms that are applied before Sphinx writes a
        document.
        

## Sphinx.add_javascript {doc}
An alias of :meth:`add_js_file`.

## Sphinx.add_js_file {doc}
Register a JavaScript file to include in the HTML output.

        Add *filename* to the list of JavaScript files that the default HTML
        template will include.  The filename must be relative to the HTML
        static path , or a full URI with scheme.  If the keyword argument
        ``body`` is given, its value will be added between the
        ``<script>`` tags. Extra keyword arguments are included as
        attributes of the ``<script>`` tag.

        Example::

            app.add_js_file('example.js')
            # => <script src="_static/example.js"></script>

            app.add_js_file('example.js', async="async")
            # => <script src="_static/example.js" async="async"></script>

            app.add_js_file(None, body="var myVariable = 'foo';")
            # => <script>var myVariable = 'foo';</script>

        .. versionadded:: 0.5

        .. versionchanged:: 1.8
           Renamed from ``app.add_javascript()``.
           And it allows keyword arguments as attributes of script tag.
        

## Sphinx.add_css_file {doc}
Register a stylesheet to include in the HTML output.

        Add *filename* to the list of CSS files that the default HTML template
        will include.  The filename must be relative to the HTML static path,
        or a full URI with scheme.  The keyword arguments are also accepted for
        attributes of ``<link>`` tag.

        Example::

            app.add_css_file('custom.css')
            # => <link rel="stylesheet" href="_static/custom.css" type="text/css" />

            app.add_css_file('print.css', media='print')
            # => <link rel="stylesheet" href="_static/print.css"
            #          type="text/css" media="print" />

            app.add_css_file('fancy.css', rel='alternate stylesheet', title='fancy')
            # => <link rel="alternate stylesheet" href="_static/fancy.css"
            #          type="text/css" title="fancy" />

        .. versionadded:: 1.0

        .. versionchanged:: 1.6
           Optional ``alternate`` and/or ``title`` attributes can be supplied
           with the *alternate* (of boolean type) and *title* (a string)
           arguments. The default is no title and *alternate* = ``False``. For
           more information, refer to the `documentation
           <https://mdn.io/Web/CSS/Alternative_style_sheets>`__.

        .. versionchanged:: 1.8
           Renamed from ``app.add_stylesheet()``.
           And it allows keyword arguments as attributes of link tag.
        

## Sphinx.add_stylesheet {doc}
An alias of :meth:`add_css_file`.

## Sphinx.add_latex_package {doc}
Register a package to include in the LaTeX source code.

        Add *packagename* to the list of packages that LaTeX source code will
        include.  If you provide *options*, it will be taken to `\usepackage`
        declaration.  If you set *after_hyperref* truthy, the package will be
        loaded after ``hyperref`` package.

        .. code-block:: python

           app.add_latex_package('mypackage')
           # => \usepackage{mypackage}
           app.add_latex_package('mypackage', 'foo,bar')
           # => \usepackage[foo,bar]{mypackage}

        .. versionadded:: 1.3
        .. versionadded:: 3.1

           *after_hyperref* option.
        

## Sphinx.add_lexer {doc}
Register a new lexer for source code.

        Use *lexer* to highlight code blocks with the given language *alias*.

        .. versionadded:: 0.6
        .. versionchanged:: 2.1
           Take a lexer class as an argument.  An instance of lexers are
           still supported until Sphinx-3.x.
        

## Sphinx.add_autodocumenter {doc}
Register a new documenter class for the autodoc extension.

        Add *cls* as a new documenter class for the :mod:`sphinx.ext.autodoc`
        extension.  It must be a subclass of
        :class:`sphinx.ext.autodoc.Documenter`.  This allows to auto-document
        new types of objects.  See the source of the autodoc module for
        examples on how to subclass :class:`Documenter`.

        If *override* is True, the given *cls* is forcedly installed even if
        a documenter having the same name is already installed.

        .. todo:: Add real docs for Documenter and subclassing

        .. versionadded:: 0.6
        .. versionchanged:: 2.2
           Add *override* keyword.
        

## Sphinx.add_autodoc_attrgetter {doc}
Register a new ``getattr``-like function for the autodoc extension.

        Add *getter*, which must be a function with an interface compatible to
        the :func:`getattr` builtin, as the autodoc attribute getter for
        objects that are instances of *typ*.  All cases where autodoc needs to
        get an attribute of a type are then handled by this function instead of
        :func:`getattr`.

        .. versionadded:: 0.6
        

## Sphinx.add_search_language {doc}
Register a new language for the HTML search index.

        Add *cls*, which must be a subclass of
        :class:`sphinx.search.SearchLanguage`, as a support language for
        building the HTML full-text search index.  The class must have a *lang*
        attribute that indicates the language it should be used for.  See
        :confval:`html_search_language`.

        .. versionadded:: 1.1
        

## Sphinx.add_source_suffix {doc}
Register a suffix of source files.

        Same as :confval:`source_suffix`.  The users can override this
        using the setting.

        If *override* is True, the given *suffix* is forcedly installed even if
        a same suffix is already installed.

        .. versionadded:: 1.8
        

## Sphinx.add_source_parser {doc}
Register a parser class.

        If *override* is True, the given *parser* is forcedly installed even if
        a parser for the same suffix is already installed.

        .. versionadded:: 1.4
        .. versionchanged:: 1.8
           *suffix* argument is deprecated.  It only accepts *parser* argument.
           Use :meth:`add_source_suffix` API to register suffix instead.
        .. versionchanged:: 1.8
           Add *override* keyword.
        

## Sphinx.add_env_collector {doc}
Register an environment collector class.

        Refer to :ref:`collector-api`.

        .. versionadded:: 1.6
        

## Sphinx.add_html_theme {doc}
Register a HTML Theme.

        The *name* is a name of theme, and *path* is a full path to the theme
        (refs: :ref:`distribute-your-theme`).

        .. versionadded:: 1.6
        

## Sphinx.add_html_math_renderer {doc}
Register a math renderer for HTML.

        The *name* is a name of math renderer.  Both *inline_renderers* and
        *block_renderers* are used as visitor functions for the HTML writer:
        the former for inline math node (``nodes.math``), the latter for
        block math node (``nodes.math_block``).  Regarding visitor functions,
        see :meth:`add_node` for details.

        .. versionadded:: 1.8

        

## Sphinx.add_message_catalog {doc}
Register a message catalog.

        The *catalog* is a name of catalog, and *locale_dir* is a base path
        of message catalog.  For more details, see
        :func:`sphinx.locale.get_translation()`.

        .. versionadded:: 1.8
        

## Sphinx.is_parallel_allowed {lead}
---- other methods -------------------------------------------------

## Sphinx.is_parallel_allowed {doc}
Check parallel processing is allowed or not.

        ``typ`` is a type of processing; ``'read'`` or ``'write'``.
        

## TemplateBridge {doc}

    This class defines the interface for a "template bridge", that is, a class
    that renders templates given a template name and a context.
    

## TemplateBridge.init {doc}
Called by the builder to initialize the template system.

        *builder* is the builder object; you'll probably want to look at the
        value of ``builder.config.templates_path``.

        *theme* is a :class:`sphinx.theming.Theme` object or None; in the latter
        case, *dirs* can be list of fixed directories to look for templates.
        

## TemplateBridge.newest_template_mtime {doc}
Called by the builder to determine if output files are outdated
        because of template changes.  Return the mtime of the newest template
        file that was changed.  The default implementation returns ``0``.
        

## TemplateBridge.render {doc}
Called by the builder to render a template given as a filename with
        a specified context (a Python dictionary).
        

## TemplateBridge.render_string {doc}
Called by the builder to render a template given as a string with a
        specified context (a Python dictionary).
        
