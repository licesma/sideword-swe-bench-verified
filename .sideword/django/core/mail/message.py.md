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

## ADDRESS_HEADERS {lead}
Header names that contain structured address data (RFC #5322)

## forbid_multi_line_headers {doc}
Forbid multi-line headers to prevent header injection.

## forbid_multi_line_headers#assign:val/arg:val {trail}
val may be lazy

## sanitize_address {doc}

    Format a pair of (name, address) or an email address string.
    

## sanitize_address#if:not isinstance(addr, tuple)/try/else/if:rest/raise:ValueError {lead}
The entire email address must be parsed.

## sanitize_address#try~1 {lead}
Avoid UTF-8 encode, if it's possible.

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

## SafeMIMEText.set_payload#if:charset == 'utf-8' and not isinstance(charset, Charset.Charset)/assign:charset {lead}
Quoted-Printable encoding has the side effect of shortening long
lines, if any (#22561).

## EmailMessage {doc}
A container for email information.

## EmailMessage.encoding {trail}
None => use settings default

## EmailMessage.__init__ {doc}

        Initialize a single email message (which can be sent to multiple
        recipients).
        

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

## EmailMessage.message#for:name, value in self.extra_headers.items()/if:name.lower() != 'from' {trail}
From is already handled

## EmailMessage.recipients {doc}

        Return a list of all recipients of the email (includes direct
        addressees as well as Cc and Bcc entries).
        

## EmailMessage.send {doc}
Send the email message.

## EmailMessage.send#if:not self.recipients()/return {lead}
Don't bother creating the network connection if there's nobody to
send to.

## EmailMessage.attach {doc}

        Attach a file with the given filename and content. The filename can
        be omitted and the mimetype is guessed, if not provided.

        If the first parameter is a MIMEBase subclass, insert it directly
        into the resulting message attachments.

        For a text/* mimetype (guessed or specified), when a bytes object is
        specified as content, decode it as UTF-8. If that fails, set the
        mimetype to DEFAULT_ATTACHMENT_MIME_TYPE and don't decode the content.
        

## EmailMessage.attach#if:isinstance(filename, MIMEBase)/else/if:basetype == 'text'/if:isinstance(content, bytes)/try/except:UnicodeDecodeError/assign:mimetype {lead}
If mimetype suggests the file is text but it's
actually binary, read() raises a UnicodeDecodeError.

## EmailMessage.attach_file {doc}

        Attach a file from the filesystem.

        Set the mimetype to DEFAULT_ATTACHMENT_MIME_TYPE if it isn't specified
        and cannot be guessed.

        For a text/* mimetype (guessed or specified), decode the file's content
        as UTF-8. If that fails, set the mimetype to
        DEFAULT_ATTACHMENT_MIME_TYPE and don't decode the content.
        

## EmailMessage._create_mime_attachment {doc}

        Convert the content, mimetype pair into a MIME attachment object.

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

        Convert the filename, content, mimetype triple into a MIME attachment
        object.
        

## EmailMessage._set_list_header_if_not_empty {doc}

        Set msg's header, either from self.extra_headers, if present, or from
        the values argument.
        

## EmailMultiAlternatives {doc}

    A version of EmailMessage that makes it easy to send multipart/alternative
    messages. For example, including text and HTML versions of the text is
    made easier.
    

## EmailMultiAlternatives.__init__ {doc}

        Initialize a single email message (which can be sent to multiple
        recipients).
        

## EmailMultiAlternatives.attach_alternative {doc}
Attach an alternative content representation.
