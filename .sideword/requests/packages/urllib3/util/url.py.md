---
style: plain
---

## Url {doc}

    Datastructure for representing an HTTP URL. Used as a return value for
    :func:`parse_url`.
    

## Url.hostname {doc}
For backwards-compatibility with urlparse. We're nice like that.

## Url.request_uri {doc}
Absolute path including the query string.

## Url.netloc {doc}
Network location including host and port

## Url.url#if:scheme is not None {lead}
We use "is not None" we want things to happen with empty strings (or 0 port)

## parse_url#if:not url {lead}
While this code has overlap with stdlib's urlparse, it is much
simplified for our needs and less annoying.
Additionally, this implementations does silly things to be optimal
on CPython.

## parse_url#if:not url/return {lead}
Empty

## parse_url#if:'://' in url {lead}
Scheme

## parse_url#assign:url, path_, delim {lead}
Find the earliest Authority Terminator
(http://tools.ietf.org/html/rfc3986#section-3.2)

## parse_url#if:delim/assign:path {lead}
Reassemble the path

## parse_url#if:'@' in url {lead}
Auth

## parse_url#if:'@' in url/assign:auth, url {lead}
Last '@' denotes end of auth part

## parse_url#if:url and url[0] == '[' {lead}
IPv6

## parse_url#if:':' in url {lead}
Port

## parse_url#if:':' in url/if:port/if:not port.isdigit() {lead}
If given, ports must be integers.

## parse_url#if:':' in url/if:port/else/assign:port {lead}
Blank ports are cool, too. (rfc3986#section-3.2.3)

## parse_url#if:'#' in path {lead}
Fragment

## parse_url#if:'?' in path {lead}
Query

## get_host {doc}

    Deprecated. Use :func:`.parse_url` instead.
    
