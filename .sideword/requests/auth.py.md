---
style: plain
---

## <module> {doc}

requests.auth
~~~~~~~~~~~~~

This module contains the authentication handlers for Requests.


## _basic_auth_str {doc}
Returns a Basic Auth string.

## AuthBase {doc}
Base class that all auth implementations derive from

## HTTPBasicAuth {doc}
Attaches HTTP Basic Authentication to the given Request object.

## HTTPProxyAuth {doc}
Attaches HTTP Proxy Authentication to a given Request object.

## HTTPDigestAuth {doc}
Attaches HTTP Digest Authentication to the given Request object.

## HTTPDigestAuth._thread_local {lead}
Keep state in per-thread local storage

## HTTPDigestAuth.init_per_thread_state#if:not hasattr(self._thread_local, 'init') {lead}
Ensure state is initialized just once per-thread

## HTTPDigestAuth.build_digest_header#if:_algorithm == 'MD5' or _algorithm == 'MD5-SESS' {lead}
lambdas assume digest modules are imported at the top level

## HTTPDigestAuth.build_digest_header#assign:entdig {lead}
XXX not implemented yet

## HTTPDigestAuth.build_digest_header#assign:path {lead}
: path is request-uri defined in RFC 2616 which should not be empty

## HTTPDigestAuth.build_digest_header#if:not qop/else/return {lead}
XXX handle auth-int.

## HTTPDigestAuth.build_digest_header#assign:base {lead}
XXX should the partial digests be encoded too?

## HTTPDigestAuth.handle_redirect {doc}
Reset num_401_calls counter on redirects.

## HTTPDigestAuth.handle_401 {doc}
Takes the given response and tries digest-auth, if needed.

## HTTPDigestAuth.handle_401#if:self._thread_local.pos is not None/call:r.request.body.seek {lead}
Rewind the file position indicator of the body to where
it was to resend the request.

## HTTPDigestAuth.handle_401#if:'digest' in s_auth.lower() and self._thread_local.num_401_calls < 2/expr:r.content {lead}
Consume content and release the original connection
to allow our new request to reuse the same one.

## HTTPDigestAuth.__call__#call:self.init_per_thread_state {lead}
Initialize per-thread state, if needed

## HTTPDigestAuth.__call__#if:self._thread_local.last_nonce {lead}
If we have a saved nonce, skip the 401

## HTTPDigestAuth.__call__#try/except:AttributeError/assign:self._thread_local.pos {lead}
In the case of HTTPDigestAuth being reused and the body of
the previous request was a file-like object, pos has the
file position of the previous body. Ensure it's set to
None.
