---
style: sphinx
---

## Flask {doc}
The flask object implements a WSGI application and acts as the central
    object.  It is passed the name of the module or package of the
    application.  Once it is created it will act as a central registry for
    the view functions, the URL rules, template configuration and much more.

    The name of the package is used to resolve resources from inside the
    package or the folder the module is contained in depending on if the
    package parameter resolves to an actual python package (a folder with
    an :file:`__init__.py` file inside) or a standard module (just a ``.py`` file).

    For more information about resource loading, see :func:`open_resource`.

    Usually you create a :class:`Flask` instance in your main module or
    in the :file:`__init__.py` file of your package like this::

        from flask import Flask
        app = Flask(__name__)

    .. admonition:: About the First Parameter

        The idea of the first parameter is to give Flask an idea of what
        belongs to your application.  This name is used to find resources
        on the filesystem, can be used by extensions to improve debugging
        information and a lot more.

        So it's important what you provide there.  If you are using a single
        module, `__name__` is always the correct value.  If you however are
        using a package, it's usually recommended to hardcode the name of
        your package there.

        For example if your application is defined in :file:`yourapplication/app.py`
        you should create it with one of the two versions below::

            app = Flask('yourapplication')
            app = Flask(__name__.split('.')[0])

        Why is that?  The application will work even with `__name__`, thanks
        to how resources are looked up.  However it will make debugging more
        painful.  Certain extensions can make assumptions based on the
        import name of your application.  For example the Flask-SQLAlchemy
        extension will look for the code in your application that triggered
        an SQL query in debug mode.  If the import name is not properly set
        up, that debugging information is lost.  (For example it would only
        pick up SQL queries in `yourapplication.app` and not
        `yourapplication.views.frontend`)

    .. versionadded:: 0.7
       The `static_url_path`, `static_folder`, and `template_folder`
       parameters were added.

    .. versionadded:: 0.8
       The `instance_path` and `instance_relative_config` parameters were
       added.

    .. versionadded:: 0.11
       The `root_path` parameter was added.

    .. versionadded:: 1.0
       The ``host_matching`` and ``static_host`` parameters were added.

    .. versionadded:: 1.0
       The ``subdomain_matching`` parameter was added. Subdomain
       matching needs to be enabled manually now. Setting
       :data:`SERVER_NAME` does not implicitly enable it.

    :param import_name: the name of the application package
    :param static_url_path: can be used to specify a different path for the
                            static files on the web.  Defaults to the name
                            of the `static_folder` folder.
    :param static_folder: The folder with static files that is served at
        ``static_url_path``. Relative to the application ``root_path``
        or an absolute path. Defaults to ``'static'``.
    :param static_host: the host to use when adding the static route.
        Defaults to None. Required when using ``host_matching=True``
        with a ``static_folder`` configured.
    :param host_matching: set ``url_map.host_matching`` attribute.
        Defaults to False.
    :param subdomain_matching: consider the subdomain relative to
        :data:`SERVER_NAME` when matching routes. Defaults to False.
    :param template_folder: the folder that contains the templates that should
                            be used by the application.  Defaults to
                            ``'templates'`` folder in the root path of the
                            application.
    :param instance_path: An alternative instance path for the application.
                          By default the folder ``'instance'`` next to the
                          package or module is assumed to be the instance
                          path.
    :param instance_relative_config: if set to ``True`` relative filenames
                                     for loading the config are assumed to
                                     be relative to the instance path instead
                                     of the application root.
    :param root_path: The path to the root of the application files.
        This should only be set manually when it can't be detected
        automatically, such as for namespace packages.
    

## Flask.request_class {lead}
: The class that is used for request objects.  See :class:`~flask.Request`
: for more information.

## Flask.response_class {lead}
: The class that is used for response objects.  See
: :class:`~flask.Response` for more information.

## Flask.aborter_class {lead}
: The class of the object assigned to :attr:`aborter`, created by
: :meth:`create_aborter`. That object is called by
: :func:`flask.abort` to raise HTTP errors, and can be
: called directly as well.
:
: Defaults to :class:`werkzeug.exceptions.Aborter`.
:
: .. versionadded:: 2.2

## Flask.jinja_environment {lead}
: The class that is used for the Jinja environment.
:
: .. versionadded:: 0.11

## Flask.app_ctx_globals_class {lead}
: The class that is used for the :data:`~flask.g` instance.
:
: Example use cases for a custom class:
:
: 1. Store arbitrary attributes on flask.g.
: 2. Add a property for lazy per-request database connectors.
: 3. Return None instead of AttributeError on unexpected attributes.
: 4. Raise exception if an unexpected attr is set, a "controlled" flask.g.
:
: In Flask 0.9 this property was called `request_globals_class` but it
: was changed in 0.10 to :attr:`app_ctx_globals_class` because the
: flask.g object is now application context scoped.
:
: .. versionadded:: 0.10

## Flask.config_class {lead}
: The class that is used for the ``config`` attribute of this app.
: Defaults to :class:`~flask.Config`.
:
: Example use cases for a custom class:
:
: 1. Default values for certain config options.
: 2. Access to config values through attributes in addition to keys.
:
: .. versionadded:: 0.11

## Flask.testing {lead}
: The testing flag.  Set this to ``True`` to enable the test mode of
: Flask extensions (and in the future probably also Flask itself).
: For example this might activate test helpers that have an
: additional runtime cost which should not be enabled by default.
:
: If this is enabled and PROPAGATE_EXCEPTIONS is not changed from the
: default it's implicitly enabled.
:
: This attribute can also be configured from the config with the
: ``TESTING`` configuration key.  Defaults to ``False``.

## Flask.secret_key {lead}
: If a secret key is set, cryptographic components can use this to
: sign cookies and other things. Set this to a complex random value
: when you want to use the secure cookie for instance.
:
: This attribute can also be configured from the config with the
: :data:`SECRET_KEY` configuration key. Defaults to ``None``.

## Flask.permanent_session_lifetime {lead}
: A :class:`~datetime.timedelta` which is used to set the expiration
: date of a permanent session.  The default is 31 days which makes a
: permanent session survive for roughly one month.
:
: This attribute can also be configured from the config with the
: ``PERMANENT_SESSION_LIFETIME`` configuration key.  Defaults to
: ``timedelta(days=31)``

## Flask.jinja_options {lead}
: Options that are passed to the Jinja environment in
: :meth:`create_jinja_environment`. Changing these options after
: the environment is created (accessing :attr:`jinja_env`) will
: have no effect.
:
: .. versionchanged:: 1.1.0
:     This is a ``dict`` instead of an ``ImmutableDict`` to allow
:     easier configuration.
:

## Flask.default_config {lead}
: Default configuration parameters.

## Flask.url_rule_class {lead}
: The rule object to use for URL rules created.  This is used by
: :meth:`add_url_rule`.  Defaults to :class:`werkzeug.routing.Rule`.
:
: .. versionadded:: 0.7

## Flask.url_map_class {lead}
: The map object to use for storing the URL rules and routing
: configuration parameters. Defaults to :class:`werkzeug.routing.Map`.
:
: .. versionadded:: 1.1.0

## Flask.test_client_class {lead}
: The :meth:`test_client` method creates an instance of this test
: client class. Defaults to :class:`~flask.testing.FlaskClient`.
:
: .. versionadded:: 0.7

## Flask.test_cli_runner_class {lead}
: The :class:`~click.testing.CliRunner` subclass, by default
: :class:`~flask.testing.FlaskCliRunner` that is used by
: :meth:`test_cli_runner`. Its ``__init__`` method should take a
: Flask app object as the first argument.
:
: .. versionadded:: 1.0

## Flask.session_interface {lead}
: the session interface to use.  By default an instance of
: :class:`~flask.sessions.SecureCookieSessionInterface` is used here.
:
: .. versionadded:: 0.8

## Flask.instance_path {lead}
: Holds the path to the instance folder.
:
: .. versionadded:: 0.8

## Flask.config {lead}
: The configuration dictionary as :class:`Config`.  This behaves
: exactly like a regular dictionary but supports additional methods
: to load a config from files.

## Flask.aborter {lead}
: An instance of :attr:`aborter_class` created by
: :meth:`make_aborter`. This is called by :func:`flask.abort`
: to raise HTTP errors, and can be called directly as well.
:
: .. versionadded:: 2.2
:     Moved from ``flask.abort``, which calls this object.

## Flask.url_build_error_handlers {lead}
: A list of functions that are called by
: :meth:`handle_url_build_error` when :meth:`.url_for` raises a
: :exc:`~werkzeug.routing.BuildError`. Each function is called
: with ``error``, ``endpoint`` and ``values``. If a function
: returns ``None`` or raises a ``BuildError``, it is skipped.
: Otherwise, its return value is returned by ``url_for``.
:
: .. versionadded:: 0.9

## Flask.teardown_appcontext_funcs {lead}
: A list of functions that are called when the application context
: is destroyed.  Since the application context is also torn down
: if the request ends this is the place to store code that disconnects
: from databases.
:
: .. versionadded:: 0.9

## Flask.shell_context_processors {lead}
: A list of shell context processor functions that should be run
: when a shell context is created.
:
: .. versionadded:: 0.11

## Flask.blueprints {lead}
: Maps registered blueprint names to blueprint objects. The
: dict retains the order the blueprints were registered in.
: Blueprints can be registered multiple times, this dict does
: not track how often they were attached.
:
: .. versionadded:: 0.7

## Flask.extensions {lead}
: a place where extensions can store application specific state.  For
: example this is where an extension could store database engines and
: similar things.
:
: The key must match the name of the extension module. For example in
: case of a "Flask-Foo" extension in `flask_foo`, the key would be
: ``'foo'``.
:
: .. versionadded:: 0.7

## Flask.url_map {lead}
: The :class:`~werkzeug.routing.Map` for this instance.  You can use
: this to change the routing converters after the class was created
: but before any routes are connected.  Example::
:
:    from werkzeug.routing import BaseConverter
:
:    class ListConverter(BaseConverter):
:        def to_python(self, value):
:            return value.split(',')
:        def to_url(self, values):
:            return ','.join(super(ListConverter, self).to_url(value)
:                            for value in values)
:
:    app = Flask(__name__)
:    app.url_map.converters['list'] = ListConverter

## Flask._got_first_request {lead}
tracks internally if the application already handled at least one
request.

## Flask.__init__#if:self.has_static_folder {lead}
Add a static route using the provided static_url_path, static_host,
and static_folder if there is a configured static_folder.
Note we do this without checking if static_folder exists.
For one, it might be created while the server is running (e.g. during
development). Also, Google App Engine stores static files somewhere

## Flask.__init__#if:self.has_static_folder/assign:self_ref {lead}
Use a weakref to avoid creating a reference cycle between the app
and the view function (see #3761).

## Flask.__init__#assign:self.cli.name {lead}
Set the name of the Click group in case someone wants to add
the app's commands to another CLI tool.

## Flask.name {doc}
The name of the application.  This is usually the import name
        with the difference that it's guessed from the run file if the
        import name is main.  This name is used as a display name when
        Flask needs the name of the application.  It can be set and overridden
        to change the value.

        .. versionadded:: 0.8
        

## Flask.logger {doc}
A standard Python :class:`~logging.Logger` for the app, with
        the same name as :attr:`name`.

        In debug mode, the logger's :attr:`~logging.Logger.level` will
        be set to :data:`~logging.DEBUG`.

        If there are no handlers configured, a default handler will be
        added. See :doc:`/logging` for more information.

        .. versionchanged:: 1.1.0
            The logger takes the same name as :attr:`name` rather than
            hard-coding ``"flask.app"``.

        .. versionchanged:: 1.0.0
            Behavior was simplified. The logger is always named
            ``"flask.app"``. The level is only set during configuration,
            it doesn't check ``app.debug`` each time. Only one format is
            used, not different ones depending on ``app.debug``. No
            handlers are removed, and a handler is only added if no
            handlers are already configured.

        .. versionadded:: 0.3
        

## Flask.jinja_env {doc}
The Jinja environment used to load templates.

        The environment is created the first time this property is
        accessed. Changing :attr:`jinja_options` after that will have no
        effect.
        

## Flask.got_first_request {doc}
This attribute is set to ``True`` if the application started
        handling the first request.

        .. deprecated:: 2.3
            Will be removed in Flask 2.4.

        .. versionadded:: 0.8
        

## Flask.make_config {doc}
Used to create the config attribute by the Flask constructor.
        The `instance_relative` parameter is passed in from the constructor
        of Flask (there named `instance_relative_config`) and indicates if
        the config should be relative to the instance path or the root path
        of the application.

        .. versionadded:: 0.8
        

## Flask.make_aborter {doc}
Create the object to assign to :attr:`aborter`. That object
        is called by :func:`flask.abort` to raise HTTP errors, and can
        be called directly as well.

        By default, this creates an instance of :attr:`aborter_class`,
        which defaults to :class:`werkzeug.exceptions.Aborter`.

        .. versionadded:: 2.2
        

## Flask.auto_find_instance_path {doc}
Tries to locate the instance path if it was not provided to the
        constructor of the application class.  It will basically calculate
        the path to a folder named ``instance`` next to your main file or
        the package.

        .. versionadded:: 0.8
        

## Flask.open_instance_resource {doc}
Opens a resource from the application's instance folder
        (:attr:`instance_path`).  Otherwise works like
        :meth:`open_resource`.  Instance resources can also be opened for
        writing.

        :param resource: the name of the resource.  To access resources within
                         subfolders use forward slashes as separator.
        :param mode: resource file opening mode, default is 'rb'.
        

## Flask.create_jinja_environment {doc}
Create the Jinja environment based on :attr:`jinja_options`
        and the various Jinja-related methods of the app. Changing
        :attr:`jinja_options` after this will have no effect. Also adds
        Flask-related globals and filters to the environment.

        .. versionchanged:: 0.11
           ``Environment.auto_reload`` set in accordance with
           ``TEMPLATES_AUTO_RELOAD`` configuration option.

        .. versionadded:: 0.5
        

## Flask.create_jinja_environment#call:rv.globals.update/arg:request {lead}
request, session and g are normally added with the
context processor for efficiency reasons but for imported
templates we also want the proxies in there.

## Flask.create_global_jinja_loader {doc}
Creates the loader for the Jinja2 environment.  Can be used to
        override just the loader and keeping the rest unchanged.  It's
        discouraged to override this function.  Instead one should override
        the :meth:`jinja_loader` function instead.

        The global loader dispatches between the loaders of the application
        and the individual blueprints.

        .. versionadded:: 0.7
        

## Flask.select_jinja_autoescape {doc}
Returns ``True`` if autoescaping should be active for the given
        template name. If no template name is given, returns `True`.

        .. versionchanged:: 2.2
            Autoescaping is now enabled by default for ``.svg`` files.

        .. versionadded:: 0.5
        

## Flask.update_template_context {doc}
Update the template context with some commonly used variables.
        This injects request, session, config and g into the template
        context as well as everything template context processors want
        to inject.  Note that the as of Flask 0.6, the original values
        in the context will not be overridden if a context processor
        decides to return a value with the same key.

        :param context: the context as a dictionary that is updated in place
                        to add extra variables.
        

## Flask.update_template_context#if:request {lead}
A template may be rendered outside a request context.

## Flask.update_template_context#assign:orig_ctx {lead}
The values passed to render_template take precedence. Keep a
copy to re-apply after all context functions.

## Flask.make_shell_context {doc}
Returns the shell context for an interactive shell for this
        application.  This runs all the registered shell context
        processors.

        .. versionadded:: 0.11
        

## Flask.debug~1 {doc}
Whether debug mode is enabled. When using ``flask run`` to start the
        development server, an interactive debugger will be shown for unhandled
        exceptions, and the server will be reloaded when code changes. This maps to the
        :data:`DEBUG` config key. It may not behave as expected if set late.

        **Do not enable debug mode when deploying in production.**

        Default: ``False``
        

## Flask.run {doc}
Runs the application on a local development server.

        Do not use ``run()`` in a production setting. It is not intended to
        meet security and performance requirements for a production server.
        Instead, see :doc:`/deploying/index` for WSGI server recommendations.

        If the :attr:`debug` flag is set the server will automatically reload
        for code changes and show a debugger in case an exception happened.

        If you want to run the application in debug mode, but disable the
        code execution on the interactive debugger, you can pass
        ``use_evalex=False`` as parameter.  This will keep the debugger's
        traceback screen active, but disable code execution.

        It is not recommended to use this function for development with
        automatic reloading as this is badly supported.  Instead you should
        be using the :command:`flask` command line script's ``run`` support.

        .. admonition:: Keep in Mind

           Flask will suppress any server error with a generic error page
           unless it is in debug mode.  As such to enable just the
           interactive debugger without the code reloading, you have to
           invoke :meth:`run` with ``debug=True`` and ``use_reloader=False``.
           Setting ``use_debugger`` to ``True`` without being in debug mode
           won't catch any exceptions because there won't be any to
           catch.

        :param host: the hostname to listen on. Set this to ``'0.0.0.0'`` to
            have the server available externally as well. Defaults to
            ``'127.0.0.1'`` or the host in the ``SERVER_NAME`` config variable
            if present.
        :param port: the port of the webserver. Defaults to ``5000`` or the
            port defined in the ``SERVER_NAME`` config variable if present.
        :param debug: if given, enable or disable debug mode. See
            :attr:`debug`.
        :param load_dotenv: Load the nearest :file:`.env` and :file:`.flaskenv`
            files to set environment variables. Will also change the working
            directory to the directory containing the first file found.
        :param options: the options to be forwarded to the underlying Werkzeug
            server. See :func:`werkzeug.serving.run_simple` for more
            information.

        .. versionchanged:: 1.0
            If installed, python-dotenv will be used to load environment
            variables from :file:`.env` and :file:`.flaskenv` files.

            The :envvar:`FLASK_DEBUG` environment variable will override :attr:`debug`.

            Threaded mode is enabled by default.

        .. versionchanged:: 0.10
            The default port is now picked from the ``SERVER_NAME``
            variable.
        

## Flask.run#if:os.environ.get("FLASK_RUN_FROM_CLI") == "true" {lead}
Ignore this call so that it doesn't start another server if
the 'flask run' command is used.

## Flask.run#if:get_load_dotenv(load_dotenv)/if:"FLASK_DEBUG" in os.environ {lead}
if set, env var overrides existing value

## Flask.run#if:debug is not None {lead}
debug passed to method overrides all other sources

## Flask.run#try/finally/assign:self._got_first_request {lead}
reset the first request information if the development server
reset normally.  This makes it possible to restart the server
without reloader and that stuff from an interactive shell.

## Flask.test_client {doc}
Creates a test client for this application.  For information
        about unit testing head over to :doc:`/testing`.

        Note that if you are testing for assertions or exceptions in your
        application code, you must set ``app.testing = True`` in order for the
        exceptions to propagate to the test client.  Otherwise, the exception
        will be handled by the application (not visible to the test client) and
        the only indication of an AssertionError or other exception will be a
        500 status code response to the test client.  See the :attr:`testing`
        attribute.  For example::

            app.testing = True
            client = app.test_client()

        The test client can be used in a ``with`` block to defer the closing down
        of the context until the end of the ``with`` block.  This is useful if
        you want to access the context locals for testing::

            with app.test_client() as c:
                rv = c.get('/?vodka=42')
                assert request.args['vodka'] == '42'

        Additionally, you may pass optional keyword arguments that will then
        be passed to the application's :attr:`test_client_class` constructor.
        For example::

            from flask.testing import FlaskClient

            class CustomClient(FlaskClient):
                def __init__(self, *args, **kwargs):
                    self._authentication = kwargs.pop("authentication")
                    super(CustomClient,self).__init__( *args, **kwargs)

            app.test_client_class = CustomClient
            client = app.test_client(authentication='Basic ....')

        See :class:`~flask.testing.FlaskClient` for more information.

        .. versionchanged:: 0.4
           added support for ``with`` block usage for the client.

        .. versionadded:: 0.7
           The `use_cookies` parameter was added as well as the ability
           to override the client to be used by setting the
           :attr:`test_client_class` attribute.

        .. versionchanged:: 0.11
           Added `**kwargs` to support passing additional keyword arguments to
           the constructor of :attr:`test_client_class`.
        

## Flask.test_cli_runner {doc}
Create a CLI runner for testing CLI commands.
        See :ref:`testing-cli`.

        Returns an instance of :attr:`test_cli_runner_class`, by default
        :class:`~flask.testing.FlaskCliRunner`. The Flask app object is
        passed as the first argument.

        .. versionadded:: 1.0
        

## Flask.register_blueprint {doc}
Register a :class:`~flask.Blueprint` on the application. Keyword
        arguments passed to this method will override the defaults set on the
        blueprint.

        Calls the blueprint's :meth:`~flask.Blueprint.register` method after
        recording the blueprint in the application's :attr:`blueprints`.

        :param blueprint: The blueprint to register.
        :param url_prefix: Blueprint routes will be prefixed with this.
        :param subdomain: Blueprint routes will match on this subdomain.
        :param url_defaults: Blueprint routes will use these default values for
            view arguments.
        :param options: Additional keyword arguments are passed to
            :class:`~flask.blueprints.BlueprintSetupState`. They can be
            accessed in :meth:`~flask.Blueprint.record` callbacks.

        .. versionchanged:: 2.0.1
            The ``name`` option can be used to change the (pre-dotted)
            name the blueprint is registered with. This allows the same
            blueprint to be registered multiple times with unique names
            for ``url_for``.

        .. versionadded:: 0.7
        

## Flask.iter_blueprints {doc}
Iterates over all blueprints by the order they were registered.

        .. versionadded:: 0.11
        

## Flask.add_url_rule#if:methods is None {lead}
if the methods are not given and the view_func object knows its
methods we can use that instead.  If neither exists, we go with
a tuple of only ``GET`` as default.

## Flask.add_url_rule#assign:required_methods {lead}
Methods that should always be added

## Flask.add_url_rule#if:provide_automatic_options is None~1 {lead}
starting with Flask 0.8 the view_func object can disable and
force-enable the automatic options handling.

## Flask.add_url_rule#assign:methods~3 {lead}
Add the required methods now.

## Flask.template_filter {doc}
A decorator that is used to register custom template filter.
        You can specify a name for the filter, otherwise the function
        name will be used. Example::

          @app.template_filter()
          def reverse(s):
              return s[::-1]

        :param name: the optional name of the filter, otherwise the
                     function name will be used.
        

## Flask.add_template_filter {doc}
Register a custom template filter.  Works exactly like the
        :meth:`template_filter` decorator.

        :param name: the optional name of the filter, otherwise the
                     function name will be used.
        

## Flask.template_test {doc}
A decorator that is used to register custom template test.
        You can specify a name for the test, otherwise the function
        name will be used. Example::

          @app.template_test()
          def is_prime(n):
              if n == 2:
                  return True
              for i in range(2, int(math.ceil(math.sqrt(n))) + 1):
                  if n % i == 0:
                      return False
              return True

        .. versionadded:: 0.10

        :param name: the optional name of the test, otherwise the
                     function name will be used.
        

## Flask.add_template_test {doc}
Register a custom template test.  Works exactly like the
        :meth:`template_test` decorator.

        .. versionadded:: 0.10

        :param name: the optional name of the test, otherwise the
                     function name will be used.
        

## Flask.template_global {doc}
A decorator that is used to register a custom template global function.
        You can specify a name for the global function, otherwise the function
        name will be used. Example::

            @app.template_global()
            def double(n):
                return 2 * n

        .. versionadded:: 0.10

        :param name: the optional name of the global function, otherwise the
                     function name will be used.
        

## Flask.add_template_global {doc}
Register a custom template global function. Works exactly like the
        :meth:`template_global` decorator.

        .. versionadded:: 0.10

        :param name: the optional name of the global function, otherwise the
                     function name will be used.
        

## Flask.teardown_appcontext {doc}
Registers a function to be called when the application
        context is popped. The application context is typically popped
        after the request context for each request, at the end of CLI
        commands, or after a manually pushed context ends.

        .. code-block:: python

            with app.app_context():
                ...

        When the ``with`` block exits (or ``ctx.pop()`` is called), the
        teardown functions are called just before the app context is
        made inactive. Since a request context typically also manages an
        application context it would also be called when you pop a
        request context.

        When a teardown function was called because of an unhandled
        exception it will be passed an error object. If an
        :meth:`errorhandler` is registered, it will handle the exception
        and the teardown will not receive it.

        Teardown functions must avoid raising exceptions. If they
        execute code that might fail they must surround that code with a
        ``try``/``except`` block and log any errors.

        The return values of teardown functions are ignored.

        .. versionadded:: 0.9
        

## Flask.shell_context_processor {doc}
Registers a shell context processor function.

        .. versionadded:: 0.11
        

## Flask._find_error_handler {doc}
Return a registered error handler for an exception in this order:
        blueprint handler for a specific code, app handler for a specific code,
        blueprint handler for an exception class, app handler for an exception
        class, or ``None`` if a suitable handler is not found.
        

## Flask.handle_http_exception {doc}
Handles an HTTP exception.  By default this will invoke the
        registered error handlers and fall back to returning the
        exception as response.

        .. versionchanged:: 1.0.3
            ``RoutingException``, used internally for actions such as
             slash redirects during routing, is not passed to error
             handlers.

        .. versionchanged:: 1.0
            Exceptions are looked up by code *and* by MRO, so
            ``HTTPException`` subclasses can be handled with a catch-all
            handler for the base ``HTTPException``.

        .. versionadded:: 0.3
        

## Flask.handle_http_exception#if:e.code is None {lead}
Proxy exceptions don't have error codes.  We want to always return
those unchanged as errors

## Flask.handle_http_exception#if:isinstance(e, RoutingException) {lead}
RoutingExceptions are used internally to trigger routing
actions, such as slash redirects raising RequestRedirect. They
are not raised or handled in user code.

## Flask.trap_http_exception {doc}
Checks if an HTTP exception should be trapped or not.  By default
        this will return ``False`` for all exceptions except for a bad request
        key error if ``TRAP_BAD_REQUEST_ERRORS`` is set to ``True``.  It
        also returns ``True`` if ``TRAP_HTTP_EXCEPTIONS`` is set to ``True``.

        This is called for all HTTP exceptions raised by a view function.
        If it returns ``True`` for any exception the error handler for this
        exception is not called and it shows up as regular exception in the
        traceback.  This is helpful for debugging implicitly raised HTTP
        exceptions.

        .. versionchanged:: 1.0
            Bad request errors are not trapped by default in debug mode.

        .. versionadded:: 0.8
        

## Flask.trap_http_exception#if:trap_bad_request is None and self.debug and isinstance(e, BadRequestKeyError) {lead}
if unset, trap key errors in debug mode

## Flask.handle_user_exception {doc}
This method is called whenever an exception occurs that
        should be handled. A special case is :class:`~werkzeug
        .exceptions.HTTPException` which is forwarded to the
        :meth:`handle_http_exception` method. This function will either
        return a response value or reraise the exception with the same
        traceback.

        .. versionchanged:: 1.0
            Key errors raised from request data like ``form`` show the
            bad key in debug mode rather than a generic bad request
            message.

        .. versionadded:: 0.7
        

## Flask.handle_exception {doc}
Handle an exception that did not have an error handler
        associated with it, or that was raised from an error handler.
        This always causes a 500 ``InternalServerError``.

        Always sends the :data:`got_request_exception` signal.

        If :data:`PROPAGATE_EXCEPTIONS` is ``True``, such as in debug
        mode, the error will be re-raised so that the debugger can
        display it. Otherwise, the original exception is logged, and
        an :exc:`~werkzeug.exceptions.InternalServerError` is returned.

        If an error handler is registered for ``InternalServerError`` or
        ``500``, it will be used. For consistency, the handler will
        always receive the ``InternalServerError``. The original
        unhandled exception is available as ``e.original_exception``.

        .. versionchanged:: 1.1.0
            Always passes the ``InternalServerError`` instance to the
            handler, setting ``original_exception`` to the unhandled
            error.

        .. versionchanged:: 1.1.0
            ``after_request`` functions and other finalization is done
            even for the default 500 response when there is no handler.

        .. versionadded:: 0.3
        

## Flask.handle_exception#if:propagate/if:exc_info[1] is e {lead}
Re-raise if called with an active exception, otherwise
raise the passed in exception.

## Flask.log_exception {doc}
Logs an exception.  This is called by :meth:`handle_exception`
        if debugging is disabled and right before the handler is called.
        The default implementation logs the exception as error on the
        :attr:`logger`.

        .. versionadded:: 0.8
        

## Flask.raise_routing_exception {doc}
Intercept routing exceptions and possibly do something else.

        In debug mode, intercept a routing redirect and replace it with
        an error if the body will be discarded.

        With modern Werkzeug this shouldn't occur, since it now uses a
        308 status which tells the browser to resend the method and
        body.

        .. versionchanged:: 2.1
            Don't intercept 307 and 308 redirects.

        :meta private:
        :internal:
        

## Flask.dispatch_request {doc}
Does the request dispatching.  Matches the URL and returns the
        return value of the view or error handler.  This does not have to
        be a response object.  In order to convert the return value to a
        proper response object, call :func:`make_response`.

        .. versionchanged:: 0.7
           This no longer does the exception handling, this code was
           moved to the new :meth:`full_dispatch_request`.
        

## Flask.dispatch_request#if:getattr(rule, "provide_automatic_options", False) and req.method == "OPTIONS" {lead}
if we provide automatic options for this URL and the
request came with the OPTIONS method, reply automatically

## Flask.dispatch_request#assign:view_args {lead}
otherwise dispatch to the handler for that endpoint

## Flask.full_dispatch_request {doc}
Dispatches the request and on top of that performs request
        pre and postprocessing as well as HTTP exception catching and
        error handling.

        .. versionadded:: 0.7
        

## Flask.finalize_request {doc}
Given the return value from a view function this finalizes
        the request by converting it into a response and invoking the
        postprocessing functions.  This is invoked for both normal
        request dispatching as well as error handlers.

        Because this means that it might be called as a result of a
        failure a special safe mode is available which can be enabled
        with the `from_error_handler` flag.  If enabled, failures in
        response processing will be logged and otherwise ignored.

        :internal:
        

## Flask.make_default_options_response {doc}
This method is called to create the default ``OPTIONS`` response.
        This can be changed through subclassing to change the default
        behavior of ``OPTIONS`` responses.

        .. versionadded:: 0.7
        

## Flask.should_ignore_error {doc}
This is called to figure out if an error should be ignored
        or not as far as the teardown system is concerned.  If this
        function returns ``True`` then the teardown handlers will not be
        passed the error.

        .. versionadded:: 0.10
        

## Flask.ensure_sync {doc}
Ensure that the function is synchronous for WSGI workers.
        Plain ``def`` functions are returned as-is. ``async def``
        functions are wrapped to run and wait for the response.

        Override this method to change how the app runs async views.

        .. versionadded:: 2.0
        

## Flask.async_to_sync {doc}
Return a sync function that will run the coroutine function.

        .. code-block:: python

            result = app.async_to_sync(func)(*args, **kwargs)

        Override this method to change how the app converts async code
        to be synchronously callable.

        .. versionadded:: 2.0
        

## Flask.url_for {doc}
Generate a URL to the given endpoint with the given values.

        This is called by :func:`flask.url_for`, and can be called
        directly as well.

        An *endpoint* is the name of a URL rule, usually added with
        :meth:`@app.route() <route>`, and usually the same name as the
        view function. A route defined in a :class:`~flask.Blueprint`
        will prepend the blueprint's name separated by a ``.`` to the
        endpoint.

        In some cases, such as email messages, you want URLs to include
        the scheme and domain, like ``https://example.com/hello``. When
        not in an active request, URLs will be external by default, but
        this requires setting :data:`SERVER_NAME` so Flask knows what
        domain to use. :data:`APPLICATION_ROOT` and
        :data:`PREFERRED_URL_SCHEME` should also be configured as
        needed. This config is only used when not in an active request.

        Functions can be decorated with :meth:`url_defaults` to modify
        keyword arguments before the URL is built.

        If building fails for some reason, such as an unknown endpoint
        or incorrect values, the app's :meth:`handle_url_build_error`
        method is called. If that returns a string, that is returned,
        otherwise a :exc:`~werkzeug.routing.BuildError` is raised.

        :param endpoint: The endpoint name associated with the URL to
            generate. If this starts with a ``.``, the current blueprint
            name (if any) will be used.
        :param _anchor: If given, append this as ``#anchor`` to the URL.
        :param _method: If given, generate the URL associated with this
            method for the endpoint.
        :param _scheme: If given, the URL will have this scheme if it
            is external.
        :param _external: If given, prefer the URL to be internal
            (False) or require it to be external (True). External URLs
            include the scheme and domain. When not in an active
            request, URLs are external by default.
        :param values: Values to use for the variable parts of the URL
            rule. Unknown keys are appended as query string arguments,
            like ``?a=b&c=d``.

        .. versionadded:: 2.2
            Moved from ``flask.url_for``, which calls this method.
        

## Flask.url_for#if:req_ctx is not None/if:endpoint[:1] == "." {lead}
If the endpoint starts with "." and the request matches a
blueprint, the endpoint is relative to the blueprint.

## Flask.url_for#if:req_ctx is not None/if:_external is None {lead}
When in a request, generate a URL without scheme and
domain by default, unless a scheme is given.

## Flask.url_for#if:req_ctx is not None/else/if:app_ctx is not None {lead}
If called by helpers.url_for, an app context is active,
use its url_adapter. Otherwise, app.url_for was called
directly, build an adapter.

## Flask.url_for#if:req_ctx is not None/else/if:_external is None {lead}
When outside a request, generate a URL with scheme and
domain by default.

## Flask.url_for#if:_scheme is not None and not _external {lead}
It is an error to set _scheme when _external=False, in order
to avoid accidental insecure URLs.

## Flask.redirect {doc}
Create a redirect response object.

        This is called by :func:`flask.redirect`, and can be called
        directly as well.

        :param location: The URL to redirect to.
        :param code: The status code for the redirect.

        .. versionadded:: 2.2
            Moved from ``flask.redirect``, which calls this method.
        

## Flask.make_response {doc}
Convert the return value from a view function to an instance of
        :attr:`response_class`.

        :param rv: the return value from the view function. The view function
            must return a response. Returning ``None``, or the view ending
            without returning, is not allowed. The following types are allowed
            for ``view_rv``:

            ``str``
                A response object is created with the string encoded to UTF-8
                as the body.

            ``bytes``
                A response object is created with the bytes as the body.

            ``dict``
                A dictionary that will be jsonify'd before being returned.

            ``list``
                A list that will be jsonify'd before being returned.

            ``generator`` or ``iterator``
                A generator that returns ``str`` or ``bytes`` to be
                streamed as the response.

            ``tuple``
                Either ``(body, status, headers)``, ``(body, status)``, or
                ``(body, headers)``, where ``body`` is any of the other types
                allowed here, ``status`` is a string or an integer, and
                ``headers`` is a dictionary or a list of ``(key, value)``
                tuples. If ``body`` is a :attr:`response_class` instance,
                ``status`` overwrites the exiting value and ``headers`` are
                extended.

            :attr:`response_class`
                The object is returned unchanged.

            other :class:`~werkzeug.wrappers.Response` class
                The object is coerced to :attr:`response_class`.

            :func:`callable`
                The function is called as a WSGI application. The result is
                used to create a response object.

        .. versionchanged:: 2.2
            A generator will be converted to a streaming response.
            A list will be converted to a JSON response.

        .. versionchanged:: 1.1
            A dict will be converted to a JSON response.

        .. versionchanged:: 0.9
           Previously a tuple was interpreted as the arguments for the
           response object.
        

## Flask.make_response#if:isinstance(rv, tuple) {lead}
unpack tuple returns

## Flask.make_response#if:isinstance(rv, tuple)/if:len_rv == 3 {lead}
a 3-tuple is unpacked directly

## Flask.make_response#if:isinstance(rv, tuple)/if:len_rv == 3/elif:len_rv == 2 {lead}
decide if a 2-tuple has status or headers

## Flask.make_response#if:isinstance(rv, tuple)/if:len_rv == 3/else {lead}
other sized tuples are not allowed

## Flask.make_response#if:rv is None {lead}
the body must not be None

## Flask.make_response#if:not isinstance(rv, self.response_class) {lead}
make sure the body is an instance of the response class

## Flask.make_response#if:not isinstance(rv, self.response_class)/if:isinstance(rv, (str, bytes, bytearray)) or isinstance(rv, _abc_Iterator)/assign:rv {lead}
let the response class set the status and headers instead of
waiting to do it manually, so that the class can handle any
special logic

## Flask.make_response#if:not isinstance(rv, self.response_class)/if:isinstance(rv, (str, bytes, bytearray)) or isinstance(rv, _abc_Iterator)/elif:isinstance(rv, BaseResponse) or callable(rv)/try {lead}
evaluate a WSGI callable, or coerce a different response
class to the correct type

## Flask.make_response#if:status is not None {lead}
prefer the status if it was provided

## Flask.make_response#if:headers {lead}
extend existing headers with provided headers

## Flask.create_url_adapter {doc}
Creates a URL adapter for the given request. The URL adapter
        is created at a point where the request context is not yet set
        up so the request is passed explicitly.

        .. versionadded:: 0.6

        .. versionchanged:: 0.9
           This can now also be called without a request object when the
           URL adapter is created for the application context.

        .. versionchanged:: 1.0
            :data:`SERVER_NAME` no longer implicitly enables subdomain
            matching. Use :attr:`subdomain_matching` instead.
        

## Flask.create_url_adapter#if:request is not None/if:not self.subdomain_matching {lead}
If subdomain matching is disabled (the default), use the
default subdomain in all cases. This should be the default
in Werkzeug but it currently does not have that feature.

## Flask.create_url_adapter#if:self.config["SERVER_NAME"] is not None {lead}
We need at the very least the server name to be set for this
to work.

## Flask.inject_url_defaults {doc}
Injects the URL defaults for the given endpoint directly into
        the values dictionary passed.  This is used internally and
        automatically called on URL building.

        .. versionadded:: 0.7
        

## Flask.inject_url_defaults#if:"." in endpoint {lead}
url_for may be called outside a request context, parse the
passed endpoint instead of using request.blueprints.

## Flask.handle_url_build_error {doc}
Called by :meth:`.url_for` if a
        :exc:`~werkzeug.routing.BuildError` was raised. If this returns
        a value, it will be returned by ``url_for``, otherwise the error
        will be re-raised.

        Each function in :attr:`url_build_error_handlers` is called with
        ``error``, ``endpoint`` and ``values``. If a function returns
        ``None`` or raises a ``BuildError``, it is skipped. Otherwise,
        its return value is returned by ``url_for``.

        :param error: The active ``BuildError`` being handled.
        :param endpoint: The endpoint being built.
        :param values: The keyword arguments passed to ``url_for``.
        

## Flask.handle_url_build_error#for:handler in self.url_build_error_handlers/try/except:BuildError/assign:error {lead}
make error available outside except block

## Flask.handle_url_build_error#if:error is sys.exc_info()[1] {lead}
Re-raise if called with an active exception, otherwise raise
the passed in exception.

## Flask.preprocess_request {doc}
Called before the request is dispatched. Calls
        :attr:`url_value_preprocessors` registered with the app and the
        current blueprint (if any). Then calls :attr:`before_request_funcs`
        registered with the app and the blueprint.

        If any :meth:`before_request` handler returns a non-None value, the
        value is handled as if it was the return value from the view, and
        further request handling is stopped.
        

## Flask.process_response {doc}
Can be overridden in order to modify the response object
        before it's sent to the WSGI server.  By default this will
        call all the :meth:`after_request` decorated functions.

        .. versionchanged:: 0.5
           As of Flask 0.5 the functions registered for after request
           execution are called in reverse order of registration.

        :param response: a :attr:`response_class` object.
        :return: a new response object or the same, has to be an
                 instance of :attr:`response_class`.
        

## Flask.do_teardown_request {doc}
Called after the request is dispatched and the response is
        returned, right before the request context is popped.

        This calls all functions decorated with
        :meth:`teardown_request`, and :meth:`Blueprint.teardown_request`
        if a blueprint handled the request. Finally, the
        :data:`request_tearing_down` signal is sent.

        This is called by
        :meth:`RequestContext.pop() <flask.ctx.RequestContext.pop>`,
        which may be delayed during testing to maintain access to
        resources.

        :param exc: An unhandled exception raised while dispatching the
            request. Detected from the current exception information if
            not passed. Passed to each teardown function.

        .. versionchanged:: 0.9
            Added the ``exc`` argument.
        

## Flask.do_teardown_appcontext {doc}
Called right before the application context is popped.

        When handling a request, the application context is popped
        after the request context. See :meth:`do_teardown_request`.

        This calls all functions decorated with
        :meth:`teardown_appcontext`. Then the
        :data:`appcontext_tearing_down` signal is sent.

        This is called by
        :meth:`AppContext.pop() <flask.ctx.AppContext.pop>`.

        .. versionadded:: 0.9
        

## Flask.app_context {doc}
Create an :class:`~flask.ctx.AppContext`. Use as a ``with``
        block to push the context, which will make :data:`current_app`
        point at this application.

        An application context is automatically pushed by
        :meth:`RequestContext.push() <flask.ctx.RequestContext.push>`
        when handling a request, and when running a CLI command. Use
        this to manually create a context outside of these situations.

        ::

            with app.app_context():
                init_db()

        See :doc:`/appcontext`.

        .. versionadded:: 0.9
        

## Flask.request_context {doc}
Create a :class:`~flask.ctx.RequestContext` representing a
        WSGI environment. Use a ``with`` block to push the context,
        which will make :data:`request` point at this request.

        See :doc:`/reqcontext`.

        Typically you should not call this from your own code. A request
        context is automatically pushed by the :meth:`wsgi_app` when
        handling a request. Use :meth:`test_request_context` to create
        an environment and context instead of this method.

        :param environ: a WSGI environment
        

## Flask.test_request_context {doc}
Create a :class:`~flask.ctx.RequestContext` for a WSGI
        environment created from the given values. This is mostly useful
        during testing, where you may want to run a function that uses
        request data without dispatching a full request.

        See :doc:`/reqcontext`.

        Use a ``with`` block to push the context, which will make
        :data:`request` point at the request for the created
        environment. ::

            with app.test_request_context(...):
                generate_report()

        When using the shell, it may be easier to push and pop the
        context manually to avoid indentation. ::

            ctx = app.test_request_context(...)
            ctx.push()
            ...
            ctx.pop()

        Takes the same arguments as Werkzeug's
        :class:`~werkzeug.test.EnvironBuilder`, with some defaults from
        the application. See the linked Werkzeug docs for most of the
        available arguments. Flask-specific behavior is listed here.

        :param path: URL path being requested.
        :param base_url: Base URL where the app is being served, which
            ``path`` is relative to. If not given, built from
            :data:`PREFERRED_URL_SCHEME`, ``subdomain``,
            :data:`SERVER_NAME`, and :data:`APPLICATION_ROOT`.
        :param subdomain: Subdomain name to append to
            :data:`SERVER_NAME`.
        :param url_scheme: Scheme to use instead of
            :data:`PREFERRED_URL_SCHEME`.
        :param data: The request body, either as a string or a dict of
            form keys and values.
        :param json: If given, this is serialized as JSON and passed as
            ``data``. Also defaults ``content_type`` to
            ``application/json``.
        :param args: other positional arguments passed to
            :class:`~werkzeug.test.EnvironBuilder`.
        :param kwargs: other keyword arguments passed to
            :class:`~werkzeug.test.EnvironBuilder`.
        

## Flask.wsgi_app {doc}
The actual WSGI application. This is not implemented in
        :meth:`__call__` so that middlewares can be applied without
        losing a reference to the app object. Instead of doing this::

            app = MyMiddleware(app)

        It's a better idea to do this instead::

            app.wsgi_app = MyMiddleware(app.wsgi_app)

        Then you still have the original application object around and
        can continue to call methods on it.

        .. versionchanged:: 0.7
            Teardown events for the request and app contexts are called
            even if an unhandled error occurs. Other events may not be
            called depending on when an error occurs during dispatch.
            See :ref:`callbacks-and-errors`.

        :param environ: A WSGI environment.
        :param start_response: A callable accepting a status code,
            a list of headers, and an optional exception context to
            start the response.
        

## Flask.__call__ {doc}
The WSGI server calls the Flask application object as the
        WSGI application. This calls :meth:`wsgi_app`, which can be
        wrapped to apply middleware.
        
