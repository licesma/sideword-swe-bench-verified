---
style: plain
---

## utf8_charset {lead}
Don't BASE64-encode UTF-8 messages so that we avoid unwanted attention from
some spam filters.

## <module>#assign:utf8_charset.body_encoding {trail}
Python defaults to BASE64

## DEFAULT_ATTACHMENT_MIME_TYPE {lead}
Default MIME type to use on attachments (if it is not explicitly given
and cannot be guessed).

## make_msgid {lead}
Copied from Python 3.2+ standard library, with the following modifications:
* Used cached hostname for performance.
TODO: replace with email.utils.make_msgid(.., domain=DNS_NAME) when dropping
Python 2 (Python 2's version doesn't have domain parameter) (#23905).

## make_msgid {doc}
Returns a string suitable for RFC 5322 compliant Message-ID, e.g:

    <20020201195627.33539.96671@nightshade.la.mastaler.com>

    Optional idstring if given is a string used to strengthen the
    uniqueness of the message id.  Optional domain if given provides the
    portion of the message id after the '@'.  It defaults to the locally
    defined hostname.
    

## make_msgid#if:domain is None/assign:domain {lead}
stdlib uses socket.getfqdn() here instead

## ADDRESS_HEADERS {lead}
Header names that contain structured address data (RFC #5322)

## forbid_multi_line_headers {doc}
Forbids multi-line headers, to prevent header injection.

## split_addr {doc}

    Split the address into local part and domain, properly encoded.

    When non-ascii characters are present in the local part, it must be
    MIME-word encoded. The domain name must be idna-encoded if it contains
    non-ascii characters.
    

## split_addr#if:'@' in addr/try {lead}
Try to get the simplest encoding - ascii if possible so that
to@example.com doesn't become =?utf-8?q?to?=@example.com. This
makes unit testing a bit easier and more readable.

## sanitize_address {doc}

    Format a pair of (name, address) or an email address string.
    

## sanitize_address#try~1/except:UnicodeEncodeError {trail}
IDN or non-ascii in the local part

## sanitize_address#if:six.PY2/import:email.utils {lead}
On Python 2, use the stdlib since `email.headerregistry` doesn't exist.

## sanitize_address#import:email.headerregistry {lead}
On Python 3, an `email.headerregistry.Address` object is used since
email.utils.formataddr() naively encodes the name as ascii (see #25986).

## MIMEMixin.as_string {doc}
Return the entire formatted message as a string.
        Optional `unixfrom' when True, means include the Unix From_ envelope
        header.

        This overrides the default as_string() implementation to not mangle
        lines that begin with 'From '. See bug #13433 for details.
        

## MIMEMixin.as_bytes {doc}
Return the entire formatted message as bytes.
            Optional `unixfrom' when True, means include the Unix From_ envelope
            header.

            This overrides the default as_bytes() implementation to not mangle
            lines that begin with 'From '. See bug #13433 for details.
            

## SafeMIMEMessage.__setitem__#assign:name, val {lead}
message/rfc822 attachments must be ASCII

## SafeMIMEText.set_payload#if:charset == 'utf-8'/assign:charset {lead}
Quoted-Printable encoding has the side effect of shortening long
lines, if any (#22561).

## EmailMessage {doc}

    A container for email information.
    

## EmailMessage.encoding {trail}
None => use settings default

## EmailMessage.__init__ {doc}

        Initialize a single email message (which can be sent to multiple
        recipients).

        All strings used to create the message can be unicode strings
        (or UTF-8 bytestrings). The SafeMIMEText class will handle any
        necessary encoding conversions.
        

## EmailMessage.message#assign:header_names {lead}
Email header names are case-insensitive (RFC 2045), so we have to
accommodate that when doing comparisons.

## EmailMessage.message#if:'date' not in header_names/assign:msg['Date'] {lead}
formatdate() uses stdlib methods to format the date, which use
the stdlib/OS concept of a timezone, however, Django sets the
TZ environment variable based on the TIME_ZONE setting which
will get picked up by formatdate().

## EmailMessage.message#if:'message-id' not in header_names/assign:msg['Message-ID'] {lead}
Use cached DNS_NAME for performance

## EmailMessage.message#for:name, value in self.extra_headers.items()/if:name.lower() in ('from', 'to') {trail}
From and To are already handled

## EmailMessage.recipients {doc}

        Returns a list of all recipients of the email (includes direct
        addressees as well as Cc and Bcc entries).
        

## EmailMessage.send {doc}
Sends the email message.

## EmailMessage.send#if:not self.recipients()/return {lead}
Don't bother creating the network connection if there's nobody to
send to.

## EmailMessage.attach {doc}

        Attaches a file with the given filename and content. The filename can
        be omitted and the mimetype is guessed, if not provided.

        If the first parameter is a MIMEBase subclass it is inserted directly
        into the resulting message attachments.

        For a text/* mimetype (guessed or specified), when a bytes object is
        specified as content, it will be decoded as UTF-8. If that fails,
        the mimetype will be set to DEFAULT_ATTACHMENT_MIME_TYPE and the
        content is not decoded.
        

## EmailMessage.attach#if:isinstance(filename, MIMEBase)/else/if:basetype == 'text'/if:isinstance(content, six.binary_type)/try/except:UnicodeDecodeError/assign:mimetype {lead}
If mimetype suggests the file is text but it's actually
binary, read() will raise a UnicodeDecodeError on Python 3.

## EmailMessage.attach_file {doc}

        Attaches a file from the filesystem.

        The mimetype will be set to the DEFAULT_ATTACHMENT_MIME_TYPE if it is
        not specified and cannot be guessed.

        For a text/* mimetype (guessed or specified), the file's content
        will be decoded as UTF-8. If that fails, the mimetype will be set to
        DEFAULT_ATTACHMENT_MIME_TYPE and the content is not decoded.
        

## EmailMessage._create_mime_attachment {doc}

        Converts the content, mimetype pair into a MIME attachment object.

        If the mimetype is message/rfc822, content may be an
        email.Message or EmailMessage object, as well as a str.
        

## EmailMessage._create_mime_attachment#if:basetype == 'text'/elif:basetype == 'message' and subtype == 'rfc822'/if:isinstance(content, EmailMessage) {lead}
Bug #18967: per RFC2046 s5.2.1, message/rfc822 attachments
must not be base64 encoded.

## EmailMessage._create_mime_attachment#if:basetype == 'text'/elif:basetype == 'message' and subtype == 'rfc822'/if:isinstance(content, EmailMessage)/assign:content {lead}
convert content into an email.Message first

## EmailMessage._create_mime_attachment#if:basetype == 'text'/elif:basetype == 'message' and subtype == 'rfc822'/if:isinstance(content, EmailMessage)/elif:not isinstance(content, Message)/assign:content {lead}
For compatibility with existing code, parse the message
into an email.Message object if it is not one already.

## EmailMessage._create_mime_attachment#if:basetype == 'text'/else/assign:attachment {lead}
Encode non-text attachments with base64.

## EmailMessage._create_attachment {doc}

        Converts the filename, content, mimetype triple into a MIME attachment
        object.
        

## EmailMultiAlternatives {doc}

    A version of EmailMessage that makes it easy to send multipart/alternative
    messages. For example, including text and HTML versions of the text is
    made easier.
    

## EmailMultiAlternatives.__init__ {doc}

        Initialize a single email message (which can be sent to multiple
        recipients).

        All strings used to create the message can be unicode strings (or UTF-8
        bytestrings). The SafeMIMEText class will handle any necessary encoding
        conversions.
        

## EmailMultiAlternatives.attach_alternative {doc}
Attach an alternative content representation.
