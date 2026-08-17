---
style: sphinx
---

## EnvironBuilder {doc}
An :class:`~werkzeug.test.EnvironBuilder`, that takes defaults from the
    application.

    :param app: The Flask application to configure the environment from.
    :param path: URL path being requested.
    :param base_url: Base URL where the app is being served, which
        ``path`` is relative to. If not given, built from
        :data:`PREFERRED_URL_SCHEME`, ``subdomain``,
        :data:`SERVER_NAME`, and :data:`APPLICATION_ROOT`.
    :param subdomain: Subdomain name to append to :data:`SERVER_NAME`.
    :param url_scheme: Scheme to use instead of
        :data:`PREFERRED_URL_SCHEME`.
    :param json: If given, this is serialized as JSON and passed as
        ``data``. Also defaults ``content_type`` to
        ``application/json``.
    :param args: other positional arguments passed to
        :class:`~werkzeug.test.EnvironBuilder`.
    :param kwargs: other keyword arguments passed to
        :class:`~werkzeug.test.EnvironBuilder`.
    

## EnvironBuilder.json_dumps {doc}
Serialize ``obj`` to a JSON-formatted string.

        The serialization will be configured according to the config associated
        with this EnvironBuilder's ``app``.
        

## FlaskClient {doc}
Works like a regular Werkzeug test client but has knowledge about
    Flask's contexts to defer the cleanup of the request context until
    the end of a ``with`` block. For general information about how to
    use this class refer to :class:`werkzeug.test.Client`.

    .. versionchanged:: 0.12
       `app.test_client()` includes preset default environment, which can be
       set after instantiation of the `app.test_client()` object in
       `client.environ_base`.

    Basic usage is outlined in the :doc:`/testing` chapter.
    

## FlaskClient.session_transaction {doc}
When used in combination with a ``with`` statement this opens a
        session transaction.  This can be used to modify the session that
        the test client uses.  Once the ``with`` block is left the session is
        stored back.

        ::

            with client.session_transaction() as session:
                session['value'] = 42

        Internally this is implemented by going through a temporary test
        request context and since session handling could depend on
        request variables this function accepts the same arguments as
        :meth:`~flask.Flask.test_request_context` which are directly
        passed through.
        

## FlaskClient.session_transaction#with:app.test_request_context(*args, **kwargs)/assign:token {lead}
Since we have to open a new request context for the session
handling we want to make sure that we hide out own context
from the caller.  By pushing the original request context
(or None) on top of this and popping it we get exactly that
behavior.  It's important to not use the push and pop
methods of the actual request context object since that would
mean that cleanup handlers are called

## FlaskClient.open#if:args and isinstance( args[0], (werkzeug.test.EnvironBuilder, dict, BaseRequest) )/if:isinstance(args[0], werkzeug.test.EnvironBuilder)/else/assign:request {lead}
isinstance(args[0], BaseRequest)

## FlaskClient.open#if:args and isinstance( args[0], (werkzeug.test.EnvironBuilder, dict, BaseRequest) )/else/assign:request {lead}
request is None

## FlaskClient.open#call:self._context_stack.close {lead}
Pop any previously preserved contexts. This prevents contexts
from being preserved across redirects or multiple requests
within a single block.

## FlaskClient.open#while:self._new_contexts {lead}
Re-push contexts that were preserved during the request.

## FlaskCliRunner {doc}
A :class:`~click.testing.CliRunner` for testing a Flask app's
    CLI commands. Typically created using
    :meth:`~flask.Flask.test_cli_runner`. See :ref:`testing-cli`.
    

## FlaskCliRunner.invoke {doc}
Invokes a CLI command in an isolated environment. See
        :meth:`CliRunner.invoke <click.testing.CliRunner.invoke>` for
        full method documentation. See :ref:`testing-cli` for examples.

        If the ``obj`` argument is not given, passes an instance of
        :class:`~flask.cli.ScriptInfo` that knows how to load the Flask
        app being tested.

        :param cli: Command object to invoke. Default is the app's
            :attr:`~flask.app.Flask.cli` group.
        :param args: List of strings to invoke the command with.

        :return: a :class:`~click.testing.Result` object.
        
