---
style: sphinx
---

## Retry {doc}
 Retry configuration.

    Each retry attempt will create a new Retry object with updated values, so
    they can be safely reused.

    Retries can be defined as a default for a pool::

        retries = Retry(connect=5, read=2, redirect=5)
        http = PoolManager(retries=retries)
        response = http.request('GET', 'http://example.com/')

    Or per-request (which overrides the default for the pool)::

        response = http.request('GET', 'http://example.com/', retries=Retry(10))

    Retries can be disabled by passing ``False``::

        response = http.request('GET', 'http://example.com/', retries=False)

    Errors will be wrapped in :class:`~urllib3.exceptions.MaxRetryError` unless
    retries are disabled, in which case the causing exception will be raised.

    :param int total:
        Total number of retries to allow. Takes precedence over other counts.

        Set to ``None`` to remove this constraint and fall back on other
        counts. It's a good idea to set this to some sensibly-high value to
        account for unexpected edge cases and avoid infinite retry loops.

        Set to ``0`` to fail on the first retry.

        Set to ``False`` to disable and imply ``raise_on_redirect=False``.

    :param int connect:
        How many connection-related errors to retry on.

        These are errors raised before the request is sent to the remote server,
        which we assume has not triggered the server to process the request.

        Set to ``0`` to fail on the first retry of this type.

    :param int read:
        How many times to retry on read errors.

        These errors are raised after the request was sent to the server, so the
        request may have side-effects.

        Set to ``0`` to fail on the first retry of this type.

    :param int redirect:
        How many redirects to perform. Limit this to avoid infinite redirect
        loops.

        A redirect is a HTTP response with a status code 301, 302, 303, 307 or
        308.

        Set to ``0`` to fail on the first retry of this type.

        Set to ``False`` to disable and imply ``raise_on_redirect=False``.

    :param iterable method_whitelist:
        Set of uppercased HTTP method verbs that we should retry on.

        By default, we only retry on methods which are considered to be
        indempotent (multiple requests with the same parameters end with the
        same state). See :attr:`Retry.DEFAULT_METHOD_WHITELIST`.

    :param iterable status_forcelist:
        A set of HTTP status codes that we should force a retry on.

        By default, this is disabled with ``None``.

    :param float backoff_factor:
        A backoff factor to apply between attempts. urllib3 will sleep for::

            {backoff factor} * (2 ^ ({number of total retries} - 1))

        seconds. If the backoff_factor is 0.1, then :func:`.sleep` will sleep
        for [0.1s, 0.2s, 0.4s, ...] between retries. It will never be longer
        than :attr:`Retry.BACKOFF_MAX`.

        By default, backoff is disabled (set to 0).

    :param bool raise_on_redirect: Whether, if the number of redirects is
        exhausted, to raise a MaxRetryError, or to return a response with a
        response code in the 3xx range.
    

## Retry.BACKOFF_MAX {lead}
: Maximum backoff time.

## Retry._observed_errors {trail}
TODO: use .history instead?

## Retry.from_int {doc}
 Backwards-compatibility for the old retries format.

## Retry.get_backoff_time {doc}
 Formula for computing the current backoff

        :rtype: float
        

## Retry.sleep {doc}
 Sleep between retry attempts using an exponential backoff.

        By default, the backoff factor is 0 and this method will return
        immediately.
        

## Retry._is_connection_error {doc}
 Errors when we're fairly sure that the server did not receive the
        request, so it should be safe to retry.
        

## Retry._is_read_error {doc}
 Errors that occur after the request has been started, so we should
        assume that the server began processing it.
        

## Retry.is_forced_retry {doc}
 Is this method/status code retryable? (Based on method/codes whitelists)
        

## Retry.is_exhausted {doc}
 Are we out of retries? 

## Retry.increment {doc}
 Return a new Retry object with incremented retry counters.

        :param response: A response object, or None, if the server did not
            return a response.
        :type response: :class:`~urllib3.response.HTTPResponse`
        :param Exception error: An error encountered during the request, or
            None if the response was received successfully.

        :return: A new ``Retry`` object.
        

## Retry.increment#if:self.total is False and error/raise:six.reraise {lead}
Disabled, indicate to re-raise the error.

## Retry.increment#if:error and self._is_connection_error(error)/if:connect is False {lead}
Connect retry?

## Retry.increment#if:error and self._is_connection_error(error)/elif:error and self._is_read_error(error)/if:read is False {lead}
Read retry?

## Retry.increment#if:error and self._is_connection_error(error)/elif:response and response.get_redirect_location()/if:redirect is not None {lead}
Redirect retry?

## Retry.increment#if:error and self._is_connection_error(error)/else/assign:_observed_errors {lead}
Incrementing because of a server error like a 500 in
status_forcelist and a the given method is in the whitelist

## <module>#assign:Retry.DEFAULT {lead}
For backwards compatibility (equivalent to pre-v1.9):
