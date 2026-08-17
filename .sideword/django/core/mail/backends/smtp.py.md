---
style: plain
---

## <module> {doc}
SMTP email backend class.

## EmailBackend {doc}

    A wrapper that manages the SMTP network connection.
    

## EmailBackend.open {doc}

        Ensure an open connection to the email server. Return whether or not a
        new connection was required (True or False) or None if an exception
        passed silently.
        

## EmailBackend.open#if:self.connection/return {lead}
Nothing to do if the connection is already open.

## EmailBackend.open#assign:connection_params {lead}
If local_hostname is not specified, socket.getfqdn() gets used.
For performance, we use the cached FQDN for local_hostname.

## EmailBackend.open#try/if:not self.use_ssl and self.use_tls {lead}
TLS/SSL are mutually exclusive, so only attempt TLS over
non-secure connections.

## EmailBackend.close {doc}
Closes the connection to the email server.

## EmailBackend.close#try/try/except:(ssl.SSLError, smtplib.SMTPServerDisconnected)/call:self.connection.close {lead}
This happens when calling quit() on a TLS connection
sometimes, or when the connection was already disconnected
by the server.

## EmailBackend.send_messages {doc}

        Sends one or more EmailMessage objects and returns the number of email
        messages sent.
        

## EmailBackend.send_messages#with:self._lock/if:not self.connection or new_conn_created is None/return {lead}
We failed silently on open().
Trying to send would be pointless.

## EmailBackend._send {doc}
A helper method that does the actual sending.
