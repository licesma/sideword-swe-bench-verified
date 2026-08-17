---
style: sphinx
---

## _sentinel {lead}
a singleton sentinel value for parameter defaults

## Scaffold {doc}
Common behavior shared between :class:`~flask.Flask` and
    :class:`~flask.blueprints.Blueprint`.

    :param import_name: The import name of the module where this object
        is defined. Usually :attr:`__name__` should be used.
    :param static_folder: Path to a folder of static files to serve.
        If this is set, a static route will be added.
    :param static_url_path: URL prefix for the static route.
    :param template_folder: Path to a folder containing template files.
        for rendering. If this is set, a Jinja loader will be added.
    :param root_path: The path that static, template, and resource files
        are relative to. Typically not set, it is discovered based on
        the ``import_name``.

    .. versionadded:: 2.0
    

## Scaffold.import_name {lead}
: The name of the package or module that this object belongs
: to. Do not change this once it is set by the constructor.

## Scaffold.template_folder {lead}
: The path to the templates folder, relative to
: :attr:`root_path`, to add to the template loader. ``None`` if
: templates should not be added.

## Scaffold.root_path {lead}
: Absolute path to the package on the filesystem. Used to look
: up resources contained in the package.

## Scaffold.cli {lead}
: The Click command group for registering CLI commands for this
: object. The commands are available from the ``flask`` command
: once the application has been discovered and blueprints have
: been registered.

## Scaffold.view_functions {lead}
: A dictionary mapping endpoint names to view functions.
:
: To register a view function, use the :meth:`route` decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.error_handler_spec {lead}
: A data structure of registered error handlers, in the format
: ``{scope: {code: {class: handler}}}``. The ``scope`` key is
: the name of a blueprint the handlers are active for, or
: ``None`` for all requests. The ``code`` key is the HTTP
: status code for ``HTTPException``, or ``None`` for
: other exceptions. The innermost dictionary maps exception
: classes to handler functions.
:
: To register an error handler, use the :meth:`errorhandler`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.before_request_funcs {lead}
: A data structure of functions to call at the beginning of
: each request, in the format ``{scope: [functions]}``. The
: ``scope`` key is the name of a blueprint the functions are
: active for, or ``None`` for all requests.
:
: To register a function, use the :meth:`before_request`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.after_request_funcs {lead}
: A data structure of functions to call at the end of each
: request, in the format ``{scope: [functions]}``. The
: ``scope`` key is the name of a blueprint the functions are
: active for, or ``None`` for all requests.
:
: To register a function, use the :meth:`after_request`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.teardown_request_funcs {lead}
: A data structure of functions to call at the end of each
: request even if an exception is raised, in the format
: ``{scope: [functions]}``. The ``scope`` key is the name of a
: blueprint the functions are active for, or ``None`` for all
: requests.
:
: To register a function, use the :meth:`teardown_request`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.template_context_processors {lead}
: A data structure of functions to call to pass extra context
: values when rendering templates, in the format
: ``{scope: [functions]}``. The ``scope`` key is the name of a
: blueprint the functions are active for, or ``None`` for all
: requests.
:
: To register a function, use the :meth:`context_processor`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.url_value_preprocessors {lead}
: A data structure of functions to call to modify the keyword
: arguments passed to the view function, in the format
: ``{scope: [functions]}``. The ``scope`` key is the name of a
: blueprint the functions are active for, or ``None`` for all
: requests.
:
: To register a function, use the
: :meth:`url_value_preprocessor` decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.url_default_functions {lead}
: A data structure of functions to call to modify the keyword
: arguments when generating URLs, in the format
: ``{scope: [functions]}``. The ``scope`` key is the name of a
: blueprint the functions are active for, or ``None`` for all
: requests.
:
: To register a function, use the :meth:`url_defaults`
: decorator.
:
: This data structure is internal. It should not be modified
: directly and its format may change at any time.

## Scaffold.static_folder~1 {doc}
The absolute path to the configured static folder. ``None``
        if no static folder is set.
        

## Scaffold.has_static_folder {doc}
``True`` if :attr:`static_folder` is set.

        .. versionadded:: 0.5
        

## Scaffold.static_url_path~1 {doc}
The URL prefix that the static route will be accessible from.

        If it was not configured during init, it is derived from
        :attr:`static_folder`.
        

## Scaffold.get_send_file_max_age {doc}
Used by :func:`send_file` to determine the ``max_age`` cache
        value for a given file path if it wasn't passed.

        By default, this returns :data:`SEND_FILE_MAX_AGE_DEFAULT` from
        the configuration of :data:`~flask.current_app`. This defaults
        to ``None``, which tells the browser to use conditional requests
        instead of a timed cache, which is usually preferable.

        .. versionchanged:: 2.0
            The default configuration is ``None`` instead of 12 hours.

        .. versionadded:: 0.9
        

## Scaffold.send_static_file {doc}
The view function used to serve files from
        :attr:`static_folder`. A route is automatically registered for
        this view at :attr:`static_url_path` if :attr:`static_folder` is
        set.

        .. versionadded:: 0.5
        

## Scaffold.send_static_file#assign:max_age {lead}
send_file only knows to call get_send_file_max_age on the app,
call it here so it works for blueprints too.

## Scaffold.jinja_loader {doc}
The Jinja loader for this object's templates. By default this
        is a class :class:`jinja2.loaders.FileSystemLoader` to
        :attr:`template_folder` if it is set.

        .. versionadded:: 0.5
        

## Scaffold.open_resource {doc}
Open a resource file relative to :attr:`root_path` for
        reading.

        For example, if the file ``schema.sql`` is next to the file
        ``app.py`` where the ``Flask`` app is defined, it can be opened
        with:

        .. code-block:: python

            with app.open_resource("schema.sql") as f:
                conn.executescript(f.read())

        :param resource: Path to the resource relative to
            :attr:`root_path`.
        :param mode: Open the file in this mode. Only reading is
            supported, valid values are "r" (or "rt") and "rb".
        

## Scaffold.get {doc}
Shortcut for :meth:`route` with ``methods=["GET"]``.

        .. versionadded:: 2.0
        

## Scaffold.post {doc}
Shortcut for :meth:`route` with ``methods=["POST"]``.

        .. versionadded:: 2.0
        

## Scaffold.put {doc}
Shortcut for :meth:`route` with ``methods=["PUT"]``.

        .. versionadded:: 2.0
        

## Scaffold.delete {doc}
Shortcut for :meth:`route` with ``methods=["DELETE"]``.

        .. versionadded:: 2.0
        

## Scaffold.patch {doc}
Shortcut for :meth:`route` with ``methods=["PATCH"]``.

        .. versionadded:: 2.0
        

## Scaffold.route {doc}
Decorate a view function to register it with the given URL
        rule and options. Calls :meth:`add_url_rule`, which has more
        details about the implementation.

        .. code-block:: python

            @app.route("/")
            def index():
                return "Hello, World!"

        See :ref:`url-route-registrations`.

        The endpoint name for the route defaults to the name of the view
        function if the ``endpoint`` parameter isn't passed.

        The ``methods`` parameter defaults to ``["GET"]``. ``HEAD`` and
        ``OPTIONS`` are added automatically.

        :param rule: The URL rule string.
        :param options: Extra options passed to the
            :class:`~werkzeug.routing.Rule` object.
        

## Scaffold.add_url_rule {doc}
Register a rule for routing incoming requests and building
        URLs. The :meth:`route` decorator is a shortcut to call this
        with the ``view_func`` argument. These are equivalent:

        .. code-block:: python

            @app.route("/")
            def index():
                ...

        .. code-block:: python

            def index():
                ...

            app.add_url_rule("/", view_func=index)

        See :ref:`url-route-registrations`.

        The endpoint name for the route defaults to the name of the view
        function if the ``endpoint`` parameter isn't passed. An error
        will be raised if a function has already been registered for the
        endpoint.

        The ``methods`` parameter defaults to ``["GET"]``. ``HEAD`` is
        always added automatically, and ``OPTIONS`` is added
        automatically by default.

        ``view_func`` does not necessarily need to be passed, but if the
        rule should participate in routing an endpoint name must be
        associated with a view function at some point with the
        :meth:`endpoint` decorator.

        .. code-block:: python

            app.add_url_rule("/", endpoint="index")

            @app.endpoint("index")
            def index():
                ...

        If ``view_func`` has a ``required_methods`` attribute, those
        methods are added to the passed and automatic methods. If it
        has a ``provide_automatic_methods`` attribute, it is used as the
        default if the parameter is not passed.

        :param rule: The URL rule string.
        :param endpoint: The endpoint name to associate with the rule
            and view function. Used when routing and building URLs.
            Defaults to ``view_func.__name__``.
        :param view_func: The view function to associate with the
            endpoint name.
        :param provide_automatic_options: Add the ``OPTIONS`` method and
            respond to ``OPTIONS`` requests automatically.
        :param options: Extra options passed to the
            :class:`~werkzeug.routing.Rule` object.
        

## Scaffold.endpoint {doc}
Decorate a view function to register it for the given
        endpoint. Used if a rule is added without a ``view_func`` with
        :meth:`add_url_rule`.

        .. code-block:: python

            app.add_url_rule("/ex", endpoint="example")

            @app.endpoint("example")
            def example():
                ...

        :param endpoint: The endpoint name to associate with the view
            function.
        

## Scaffold.before_request {doc}
Register a function to run before each request.

        For example, this can be used to open a database connection, or
        to load the logged in user from the session.

        .. code-block:: python

            @app.before_request
            def load_user():
                if "user_id" in session:
                    g.user = db.session.get(session["user_id"])

        The function will be called without any arguments. If it returns
        a non-``None`` value, the value is handled as if it was the
        return value from the view, and further request handling is
        stopped.

        This is available on both app and blueprint objects. When used on an app, this
        executes before every request. When used on a blueprint, this executes before
        every request that the blueprint handles. To register with a blueprint and
        execute before every request, use :meth:`.Blueprint.before_app_request`.
        

## Scaffold.after_request {doc}
Register a function to run after each request to this object.

        The function is called with the response object, and must return
        a response object. This allows the functions to modify or
        replace the response before it is sent.

        If a function raises an exception, any remaining
        ``after_request`` functions will not be called. Therefore, this
        should not be used for actions that must execute, such as to
        close resources. Use :meth:`teardown_request` for that.

        This is available on both app and blueprint objects. When used on an app, this
        executes after every request. When used on a blueprint, this executes after
        every request that the blueprint handles. To register with a blueprint and
        execute after every request, use :meth:`.Blueprint.after_app_request`.
        

## Scaffold.teardown_request {doc}
Register a function to be called when the request context is
        popped. Typically this happens at the end of each request, but
        contexts may be pushed manually as well during testing.

        .. code-block:: python

            with app.test_request_context():
                ...

        When the ``with`` block exits (or ``ctx.pop()`` is called), the
        teardown functions are called just before the request context is
        made inactive.

        When a teardown function was called because of an unhandled
        exception it will be passed an error object. If an
        :meth:`errorhandler` is registered, it will handle the exception
        and the teardown will not receive it.

        Teardown functions must avoid raising exceptions. If they
        execute code that might fail they must surround that code with a
        ``try``/``except`` block and log any errors.

        The return values of teardown functions are ignored.

        This is available on both app and blueprint objects. When used on an app, this
        executes after every request. When used on a blueprint, this executes after
        every request that the blueprint handles. To register with a blueprint and
        execute after every request, use :meth:`.Blueprint.teardown_app_request`.
        

## Scaffold.context_processor {doc}
Registers a template context processor function. These functions run before
        rendering a template. The keys of the returned dict are added as variables
        available in the template.

        This is available on both app and blueprint objects. When used on an app, this
        is called for every rendered template. When used on a blueprint, this is called
        for templates rendered from the blueprint's views. To register with a blueprint
        and affect every template, use :meth:`.Blueprint.app_context_processor`.
        

## Scaffold.url_value_preprocessor {doc}
Register a URL value preprocessor function for all view
        functions in the application. These functions will be called before the
        :meth:`before_request` functions.

        The function can modify the values captured from the matched url before
        they are passed to the view. For example, this can be used to pop a
        common language code value and place it in ``g`` rather than pass it to
        every view.

        The function is passed the endpoint name and values dict. The return
        value is ignored.

        This is available on both app and blueprint objects. When used on an app, this
        is called for every request. When used on a blueprint, this is called for
        requests that the blueprint handles. To register with a blueprint and affect
        every request, use :meth:`.Blueprint.app_url_value_preprocessor`.
        

## Scaffold.url_defaults {doc}
Callback function for URL defaults for all view functions of the
        application.  It's called with the endpoint and values and should
        update the values passed in place.

        This is available on both app and blueprint objects. When used on an app, this
        is called for every request. When used on a blueprint, this is called for
        requests that the blueprint handles. To register with a blueprint and affect
        every request, use :meth:`.Blueprint.app_url_defaults`.
        

## Scaffold.errorhandler {doc}
Register a function to handle errors by code or exception class.

        A decorator that is used to register a function given an
        error code.  Example::

            @app.errorhandler(404)
            def page_not_found(error):
                return 'This page does not exist', 404

        You can also register handlers for arbitrary exceptions::

            @app.errorhandler(DatabaseError)
            def special_exception_handler(error):
                return 'Database connection failed', 500

        This is available on both app and blueprint objects. When used on an app, this
        can handle errors from every request. When used on a blueprint, this can handle
        errors from requests that the blueprint handles. To register with a blueprint
        and affect every request, use :meth:`.Blueprint.app_errorhandler`.

        .. versionadded:: 0.7
            Use :meth:`register_error_handler` instead of modifying
            :attr:`error_handler_spec` directly, for application wide error
            handlers.

        .. versionadded:: 0.7
           One can now additionally also register custom exception types
           that do not necessarily have to be a subclass of the
           :class:`~werkzeug.exceptions.HTTPException` class.

        :param code_or_exception: the code as integer for the handler, or
                                  an arbitrary exception
        

## Scaffold.register_error_handler {doc}
Alternative error attach function to the :meth:`errorhandler`
        decorator that is more straightforward to use for non decorator
        usage.

        .. versionadded:: 0.7
        

## Scaffold._get_exc_class_and_code {doc}
Get the exception class being handled. For HTTP status codes
        or ``HTTPException`` subclasses, return both the exception and
        status code.

        :param exc_class_or_code: Any exception class, or an HTTP status
            code as an integer.
        

## _endpoint_from_view_func {doc}
Internal helper that returns the default endpoint for a given
    function.  This always is the function name.
    

## _matching_loader_thinks_module_is_package {doc}
Attempt to figure out if the given name is a package or a module.

    :param: loader: The loader that handled the name.
    :param mod_name: The name of the package or module.
    

## _matching_loader_thinks_module_is_package#if:hasattr(loader, "is_package") {lead}
Use loader.is_package if it's available.

## _matching_loader_thinks_module_is_package#if:cls.__module__ == "_frozen_importlib" and cls.__name__ == "NamespaceLoader" {lead}
NamespaceLoader doesn't implement is_package, but all names it
loads must be packages.

## _matching_loader_thinks_module_is_package#raise:AttributeError {lead}
Otherwise we need to fail with an error that explains what went
wrong.

## _path_is_relative_to#try {lead}
Path.is_relative_to doesn't exist until Python 3.9

## _find_package_path {doc}
Find the path that contains the package or module.

## _find_package_path#try/except:(ImportError, ValueError) {lead}
ImportError: the machinery told us it does not exist
ValueError:
   - the module name was invalid
   - the module name is __main__
   - *we* raised `ValueError` due to `root_spec` being `None`

## _find_package_path#try/except:(ImportError, ValueError)/pass {trail}
handled below

## _find_package_path#try/else/if:root_spec.origin in {"namespace", None} {lead}
namespace package

## _find_package_path#try/else/if:root_spec.origin in {"namespace", None}/if:package_spec is not None and package_spec.submodule_search_locations/assign:package_path {lead}
Pick the path in the namespace that contains the submodule.

## _find_package_path#try/else/if:root_spec.origin in {"namespace", None}/if:package_spec is not None and package_spec.submodule_search_locations/else/assign:search_locations {lead}
Pick the first path.

## _find_package_path#try/else/if:root_spec.origin in {"namespace", None}/elif:root_spec.submodule_search_locations {lead}
a package (with __init__.py)

## _find_package_path#try/else/if:root_spec.origin in {"namespace", None}/else {lead}
just a normal module

## _find_package_path#assign:loader {lead}
we were unable to find the `package_path` using PEP 451 loaders

## _find_package_path#if:loader is None or root_mod_name == "__main__"/return {lead}
import name is not found, or interactive/main module

## _find_package_path#if:hasattr(loader, "get_filename")/elif:hasattr(loader, "archive")/assign:filename {lead}
zipimporter's loader.archive points to the .egg or .zip file.

## _find_package_path#if:hasattr(loader, "get_filename")/else/assign:filename {lead}
At least one loader is missing both get_filename and archive:
Google App Engine's HardenedModulesHook, use __file__.

## _find_package_path#if:_matching_loader_thinks_module_is_package(loader, root_mod_name) {lead}
If the imported name is a package, filename is currently pointing
to the root of the package, need to get the current directory.

## find_package {doc}
Find the prefix that a package is installed under, and the path
    that it would be imported from.

    The prefix is the directory containing the standard directory
    hierarchy (lib, bin, etc.). If the package is not installed to the
    system (:attr:`sys.prefix`) or a virtualenv (``site-packages``),
    ``None`` is returned.

    The path is the entry in :attr:`sys.path` that contains the package
    for import. If the package is not installed, it's assumed that the
    package was imported from the current working directory.
    

## find_package#if:_path_is_relative_to(pathlib.PurePath(package_path), py_prefix) {lead}
installed to the system

## find_package#if:site_folder.lower() == "site-packages" {lead}
installed to a virtualenv

## find_package#if:site_folder.lower() == "site-packages"/if:folder.lower() == "lib" {lead}
Windows (prefix/lib/site-packages)

## find_package#if:site_folder.lower() == "site-packages"/if:os.path.basename(parent).lower() == "lib" {lead}
Unix (prefix/lib/pythonX.Y/site-packages)

## find_package#if:site_folder.lower() == "site-packages"/return {lead}
something else (prefix/site-packages)

## find_package#return {lead}
not installed
