---
style: plain
---

## BadSignature {doc}

    Signature does not match
    

## SignatureExpired {doc}

    Signature timestamp is older than required max_age
    

## JSONSerializer {doc}

    Simple wrapper around json to be used in signing.dumps and
    signing.loads.
    

## dumps {doc}

    Returns URL-safe, sha1 signed base64 compressed JSON string. If key is
    None, settings.SECRET_KEY is used instead.

    If compress is True (not the default) checks if compressing using zlib can
    save some space. Prepends a '.' to signify compression. This is included
    in the signature, to protect against zip bombs.

    Salt can be used to namespace the hash, so that a signed string is
    only valid for a given namespace. Leaving this at the default
    value or re-using a salt value across different parts of your
    application without good cause is a security risk.

    The serializer is expected to return a bytestring.
    

## dumps#assign:is_compressed {lead}
Flag for if it's been compressed or not

## dumps#if:compress/assign:compressed {lead}
Avoid zlib dependency unless compress is being used

## loads {doc}

    Reverse of dumps(), raises BadSignature if signature fails.

    The serializer is expected to accept a bytestring.
    

## loads#assign:base64d {lead}
TimestampSigner.unsign always returns unicode but base64 and zlib
compression operate on bytes.

## loads#if:base64d[:1] == b'.'/assign:base64d {lead}
It's compressed; uncompress it first

## Signer.key {lead}
Use of native strings in all versions of Python

## Signer.signature#return {lead}
Convert the signature from bytes to str only on Python 3

## TimestampSigner.unsign {doc}

        Retrieve original value and check it wasn't signed more
        than max_age seconds ago.
        

## TimestampSigner.unsign#if:max_age is not None/assign:age {lead}
Check timestamp is not older than max_age
