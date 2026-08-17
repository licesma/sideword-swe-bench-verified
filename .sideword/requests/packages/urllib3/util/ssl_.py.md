---
style: sphinx
---

## HASHFUNC_MAP {lead}
Maps the length of a digest to a possible hash function producing this digest

## _const_compare_digest_backport {doc}

    Compare two digests of equal length in constant time.

    The digests must be of type str/bytes.
    Returns True if the digests match, and False otherwise.
    

## <module>#try~1 {trail}
Test for SSL features

## <module>#try~1/import:ssl~3/item:HAS_SNI {trail}
Has SNI?

## DEFAULT_CIPHERS {lead}
A secure default.
Sources for more information on TLS ciphers:

- https://wiki.mozilla.org/Security/Server_Side_TLS
- https://www.ssllabs.com/projects/best-practices/index.html
- https://hynek.me/articles/hardening-your-web-servers-ssl-ciphers/

The general intent is:
- Prefer cipher suites that offer perfect forward secrecy (DHE/ECDHE),
- prefer ECDHE over DHE for better performance,
- prefer any AES-GCM over any AES-CBC for better performance and security,
- use 3DES as fallback which is secure but slow,
- disable NULL authentication, MD5 MACs and DSS for security reasons.

## <module>#try~3/import:ssl/item:SSLContext {trail}
Modern SSL?

## SSLContext {trail}
Platform-specific: Python 2 & 3.1

## SSLContext.check_hostname {lead}
Use default values from a real SSLContext

## SSLContext.wrap_socket#if:self.supports_set_ciphers {trail}
Platform-specific: Python 2.7+

## SSLContext.wrap_socket#if:self.supports_set_ciphers/else {trail}
Platform-specific: Python 2.6

## assert_fingerprint {doc}

    Checks if given fingerprint matches the supplied certificate.

    :param cert:
        Certificate as bytes object.
    :param fingerprint:
        Fingerprint as string of hexdigits, can be interspersed by colons.
    

## assert_fingerprint#assign:fingerprint_bytes {lead}
We need encode() here for py32; works on py2 and p33.

## resolve_cert_reqs {doc}

    Resolves the argument to a numeric constant, which can be passed to
    the wrap_socket function/method from the ssl module.
    Defaults to :data:`ssl.CERT_NONE`.
    If given a string it is assumed to be the name of the constant in the
    :mod:`ssl` module or its abbrevation.
    (So you can specify `REQUIRED` instead of `CERT_REQUIRED`.
    If it's neither `None` nor a string we assume it is already the numeric
    constant which can directly be passed to wrap_socket.
    

## resolve_ssl_version {doc}

    like resolve_cert_reqs
    

## create_urllib3_context {doc}
All arguments have the same meaning as ``ssl_wrap_socket``.

    By default, this function does a lot of the same work that
    ``ssl.create_default_context`` does on Python 3.4+. It:

    - Disables SSLv2, SSLv3, and compression
    - Sets a restricted set of server ciphers

    If you wish to enable SSLv3, you can do::

        from urllib3.util import ssl_
        context = ssl_.create_urllib3_context()
        context.options &= ~ssl_.OP_NO_SSLv3

    You can do the same to enable compression (substituting ``COMPRESSION``
    for ``SSLv3`` in the last line above).

    :param ssl_version:
        The desired protocol version to use. This will default to
        PROTOCOL_SSLv23 which will negotiate the highest protocol that both
        the server and your installation of OpenSSL support.
    :param cert_reqs:
        Whether to require the certificate verification. This defaults to
        ``ssl.CERT_REQUIRED``.
    :param options:
        Specific OpenSSL options. These default to ``ssl.OP_NO_SSLv2``,
        ``ssl.OP_NO_SSLv3``, ``ssl.OP_NO_COMPRESSION``.
    :param ciphers:
        Which cipher suites to allow the server to select.
    :returns:
        Constructed SSLContext object with specified options
    :rtype: SSLContext
    

## create_urllib3_context#assign:cert_reqs {lead}
Setting the default here, as we may have no ssl module on import

## create_urllib3_context#if:options is None/assign:options~2 {lead}
SSLv2 is easily broken and is considered harmful and dangerous

## create_urllib3_context#if:options is None/assign:options~3 {lead}
SSLv3 has several problems and is now dangerous

## create_urllib3_context#if:options is None/assign:options~4 {lead}
Disable compression to prevent CRIME attacks for OpenSSL 1.0+
(issue #309)

## create_urllib3_context#if:getattr(context, 'supports_set_ciphers', True) {trail}
Platform-specific: Python 2.6

## create_urllib3_context#if:getattr(context, 'check_hostname', None) is not None {trail}
Platform-specific: Python 3.2

## create_urllib3_context#if:getattr(context, 'check_hostname', None) is not None/assign:context.check_hostname {lead}
We do our own verification, including fingerprints and alternative
hostnames. So disable it here

## ssl_wrap_socket {doc}

    All arguments except for server_hostname, ssl_context, and ca_cert_dir have
    the same meaning as they do when using :func:`ssl.wrap_socket`.

    :param server_hostname:
        When SNI is supported, the expected hostname of the certificate
    :param ssl_context:
        A pre-made :class:`SSLContext` object. If none is provided, one will
        be created using :func:`create_urllib3_context`.
    :param ciphers:
        A string of ciphers we wish the client to support. This is not
        supported on Python 2.6 as the ssl module does not support it.
    :param ca_cert_dir:
        A directory containing CA certificates in multiple separate files, as
        supported by OpenSSL's -CApath flag or the capath argument to
        SSLContext.load_verify_locations().
    

## ssl_wrap_socket#if:ca_certs or ca_cert_dir/try/except:IOError {trail}
Platform-specific: Python 2.6, 2.7, 3.2

## ssl_wrap_socket#if:ca_certs or ca_cert_dir/try/except:OSError {lead}
Py33 raises FileNotFoundError which subclasses OSError
These are not equivalent unless we check the errno attribute

## ssl_wrap_socket#if:ca_certs or ca_cert_dir/try/except:OSError {trail}
Platform-specific: Python 3.3 and beyond

## ssl_wrap_socket#if:HAS_SNI {trail}
Platform-specific: OpenSSL with enabled SNI
