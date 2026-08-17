---
style: google
---

## <module>#import:re {lead}
This code was mostly based on ipaddr-py
Copyright 2007 Google Inc. https://github.com/google/ipaddr-py
Licensed under the Apache License, Version 2.0 (the "License").

## clean_ipv6_address {doc}

    Cleans an IPv6 address string.

    Validity is checked by calling is_valid_ipv6_address() - if an
    invalid address is passed, ValidationError is raised.

    Replaces the longest continuous zero-sequence with "::" and
    removes leading zeroes and makes sure all hextets are lowercase.

    Args:
        ip_str: A valid IPv6 address.
        unpack_ipv4: if an IPv4-mapped address is found,
        return the plain IPv4 address (default=False).
        error_message: An error message used in the ValidationError.

    Returns:
        A compressed IPv6 address, or the same value
    

## clean_ipv6_address#assign:ip_str~1 {lead}
This algorithm can only handle fully exploded
IP strings

## clean_ipv6_address#if:unpack_ipv4 {lead}
If needed, unpack the IPv4 and return straight away
- no need in running the rest of the algorithm

## clean_ipv6_address#for:index in range(len(hextets))/if:'.' not in hextets[index] {lead}
Remove leading zeroes

## clean_ipv6_address#for:index in range(len(hextets))/if:hextets[index] == '0' {lead}
Determine best hextet to compress

## clean_ipv6_address#for:index in range(len(hextets))/if:hextets[index] == '0'/if:doublecolon_start == -1/assign:doublecolon_start {lead}
Start of a sequence of zeros.

## clean_ipv6_address#for:index in range(len(hextets))/if:hextets[index] == '0'/if:doublecolon_len > best_doublecolon_len/assign:best_doublecolon_len {lead}
This is the longest sequence of zeros so far.

## clean_ipv6_address#if:best_doublecolon_len > 1 {lead}
Compress the most suitable hextet

## clean_ipv6_address#if:best_doublecolon_len > 1/if:best_doublecolon_end == len(hextets) {lead}
For zeros at the end of the address.

## clean_ipv6_address#if:best_doublecolon_len > 1/if:best_doublecolon_start == 0 {lead}
For zeros at the beginning of the address.

## _sanitize_ipv4_mapping {doc}

    Sanitize IPv4 mapping in an expanded IPv6 address.

    This converts ::ffff:0a0a:0a0a to ::ffff:10.10.10.10.
    If there is nothing to sanitize, returns an unchanged
    string.

    Args:
        ip_str: A string, the expanded IPv6 address.

    Returns:
        The sanitized output string, if applicable.
    

## _sanitize_ipv4_mapping#if:not ip_str.lower().startswith('0000:0000:0000:0000:0000:ffff:')/return {lead}
not an ipv4 mapping

## _sanitize_ipv4_mapping#if:'.' in hextets[-1]/return {lead}
already sanitized

## _unpack_ipv4 {doc}

    Unpack an IPv4 address that was mapped in a compressed IPv6 address.

    This converts 0000:0000:0000:0000:0000:ffff:10.10.10.10 to 10.10.10.10.
    If there is nothing to sanitize, returns None.

    Args:
        ip_str: A string, the expanded IPv6 address.

    Returns:
        The unpacked IPv4 address, or None if there was nothing to unpack.
    

## is_valid_ipv6_address {doc}

    Ensure we have a valid IPv6 address.

    Args:
        ip_str: A string, the IPv6 address.

    Returns:
        A boolean, True if this is a valid IPv6 address.
    

## is_valid_ipv6_address#if:':' not in ip_str {lead}
We need to have at least one ':'.

## is_valid_ipv6_address#if:ip_str.count('::') > 1 {lead}
We can only have one '::' shortener.

## is_valid_ipv6_address#if:':::' in ip_str {lead}
'::' should be encompassed by start, digits or end.

## is_valid_ipv6_address#if:(ip_str.startswith(':') and not ip_str.startswith('::')) or (ip_str.endswith(':') and not ip_str.endswith('::')) {lead}
A single colon can neither start nor end an address.

## is_valid_ipv6_address#if:ip_str.count(':') > 7 {lead}
We can never have more than 7 ':' (1::2:3:4:5:6:7:8 is invalid)

## is_valid_ipv6_address#if:'::' not in ip_str and ip_str.count(':') != 7 {lead}
If we have no concatenation, we need to have 8 fields with 7 ':'.

## is_valid_ipv6_address#if:'::' not in ip_str and ip_str.count(':') != 7/if:ip_str.count('.') != 3 {lead}
We might have an IPv4 mapped address.

## is_valid_ipv6_address#for:hextet in ip_str.split(':') {lead}
Now that we have that all squared away, let's check that each of the
hextets are between 0x0 and 0xFFFF.

## is_valid_ipv6_address#for:hextet in ip_str.split(':')/if:hextet.count('.') == 3/if:not ip_str.split(':')[-1] == hextet {lead}
If we have an IPv4 mapped address, the IPv4 portion has to
be at the end of the IPv6 portion.

## is_valid_ipv6_address#for:hextet in ip_str.split(':')/if:hextet.count('.') == 3/else/try/if:int(hextet, 16) < 0x0 or int(hextet, 16) > 0xFFFF {lead}
a value error here means that we got a bad hextet,
something like 0xzzzz

## _explode_shorthand_ip_string {doc}

    Expand a shortened IPv6 address.

    Args:
        ip_str: A string, the IPv6 address.

    Returns:
        A string, the expanded IPv6 address.
    

## _explode_shorthand_ip_string#if:not _is_shorthand_ip(ip_str)/return {lead}
We've already got a longhand ip_str.

## _explode_shorthand_ip_string#if:'.' in ip_str.split(':')[-1] {lead}
If there is a ::, we need to expand it with zeroes
to get to 8 hextets - unless there is a dot in the last hextet,
meaning we're doing v4-mapping

## _explode_shorthand_ip_string#assign:ret_ip {lead}
Now need to make sure every hextet is 4 lower case characters.
If a hextet is < 4 characters, we've got missing leading 0's.

## _is_shorthand_ip {doc}
Determine if the address is shortened.

    Args:
        ip_str: A string, the IPv6 address.

    Returns:
        A boolean, True if the address is shortened.
    
