---
style: plain
---

## <module> {doc}
The match_hostname() function from Python 3.3.3, essential when using SSL.

## <module>#import:re {lead}
Note: This file is under the PSF license as the code comes from the python
stdlib.   http://docs.python.org/3/license.html

## _dnsname_match {doc}
Matching according to RFC 6125, section 6.4.3

    http://tools.ietf.org/html/rfc6125#section-6.4.3
    

## _dnsname_match#assign:parts {lead}
Ported from python3-syntax:
leftmost, *remainder = dn.split(r'.')

## _dnsname_match#if:wildcards > max_wildcards/raise:CertificateError {lead}
Issue #17980: avoid denials of service by refusing more
than one wildcard per fragment.  A survey of established
policy among SSL implementations showed it to be a
reasonable choice.

## _dnsname_match#if:not wildcards {lead}
speed up common case w/o wildcards

## _dnsname_match#if:leftmost == '*' {lead}
RFC 6125, section 6.4.3, subitem 1.
The client SHOULD NOT attempt to match a presented identifier in which
the wildcard character comprises a label other than the left-most label.

## _dnsname_match#if:leftmost == '*'/call:pats.append {lead}
When '*' is a fragment by itself, it matches a non-empty dotless
fragment.

## _dnsname_match#if:leftmost == '*'/elif:leftmost.startswith('xn--') or hostname.startswith('xn--')/call:pats.append {lead}
RFC 6125, section 6.4.3, subitem 3.
The client SHOULD NOT attempt to match a presented identifier
where the wildcard character is embedded within an A-label or
U-label of an internationalized domain name.

## _dnsname_match#if:leftmost == '*'/else/call:pats.append {lead}
Otherwise, '*' matches any dotless string, e.g. www*

## _dnsname_match#for:frag in remainder {lead}
add the remaining fragments, ignore any wildcards

## match_hostname {doc}
Verify that *cert* (in decoded format as returned by
    SSLSocket.getpeercert()) matches the *hostname*.  RFC 2818 and RFC 6125
    rules are followed, but IP addresses are not accepted for *hostname*.

    CertificateError is raised on failure. On success, the function
    returns nothing.
    

## match_hostname#if:not dnsnames/for:sub in cert.get('subject', ()) {lead}
The subject is only checked when there is no dNSName entry
in subjectAltName

## match_hostname#if:not dnsnames/for:sub in cert.get('subject', ())/for:key, value in sub/if:key == 'commonName' {lead}
XXX according to RFC 2818, the most specific Common Name
must be used.
