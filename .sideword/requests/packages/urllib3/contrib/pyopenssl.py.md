---
style: plain
---

## <module> {doc}
SSL with SNI_-support for Python 2. Follow these instructions if you would
like to verify SSL certificates in Python 2. Note, the default libraries do
*not* do certificate checking; you need to do additional work to validate
certificates yourself.

This needs the following packages installed:

* pyOpenSSL (tested with 0.13)
* ndg-httpsclient (tested with 0.3.2)
* pyasn1 (tested with 0.1.6)

You can install them with the following command:

    pip install pyopenssl ndg-httpsclient pyasn1

To activate certificate checking, call
:func:`~urllib3.contrib.pyopenssl.inject_into_urllib3` from your Python code
before you begin making HTTP requests. This can be done in a ``sitecustomize``
module, or at any other time before your application begins using ``urllib3``,
like this::

    try:
        import urllib3.contrib.pyopenssl
        urllib3.contrib.pyopenssl.inject_into_urllib3()
    except ImportError:
        pass

Now you can use :mod:`urllib3` as you normally would, and it will support SNI
when the required modules are installed.

Activating this module also has the positive side effect of disabling SSL/TLS
compression in Python 2 (see `CRIME attack`_).

If you want to configure the default list of supported cipher suites, you can
set the ``urllib3.contrib.pyopenssl.DEFAULT_SSL_CIPHER_LIST`` variable.

Module Variables
----------------

:var DEFAULT_SSL_CIPHER_LIST: The list of supported SSL/TLS cipher suites.

.. _sni: https://en.wikipedia.org/wiki/Server_Name_Indication
.. _crime attack: https://en.wikipedia.org/wiki/CRIME_(security_exploit)



## HAS_SNI {lead}
SNI only *really* works if we can read the subjectAltName of certificates.

## _openssl_versions {lead}
Map from urllib3 to PyOpenSSL compatible parameter-values.

## SSL_WRITE_BLOCKSIZE {lead}
OpenSSL will only write 16K at a time

## inject_into_urllib3 {doc}
Monkey-patch urllib3 with PyOpenSSL-backed SSL-support.

## extract_from_urllib3 {doc}
Undo monkey-patching by :func:`inject_into_urllib3`.

## SubjectAltName {lead}
Note: This is a slightly bug-fixed version of same from ndg-httpsclient.

## SubjectAltName {doc}
ASN.1 implementation for subjectAltNames support

## SubjectAltName.sizeSpec {lead}
There is no limit to how many SAN certificates a certificate may have,
  however this needs to have some limit so we'll set an arbitrarily high
  limit.

## get_subj_alt_name {lead}
Note: This is a slightly bug-fixed version of same from ndg-httpsclient.

## get_subj_alt_name#assign:dns_name {lead}
Search through extensions

## get_subj_alt_name#for:i in range(peer_cert.get_extension_count())/assign:ext_dat {lead}
PyOpenSSL returns extension data in ASN.1 encoded form

## WrappedSocket {doc}
API-compatibility wrapper for Python OpenSSL's Connection-class.

    Note: _makefile_refs, _drop() and _reuse() are needed for the garbage
    collector of pypy.
    

## WrappedSocket.shutdown#call:self.connection.shutdown {lead}
FIXME rethrow compatible exceptions should we ever use this

## ssl_wrap_socket#if:certfile/assign:keyfile {trail}
Match behaviour of the normal python ssl library

## ssl_wrap_socket#assign:OP_NO_COMPRESSION {lead}
Disable TLS compression to migitate CRIME attack (issue #309)

## ssl_wrap_socket#call:ctx.set_cipher_list {lead}
Set list of supported ciphersuites.
