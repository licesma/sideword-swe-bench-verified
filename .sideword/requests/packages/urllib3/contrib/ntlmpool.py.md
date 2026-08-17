---
style: plain
---

## <module> {doc}

NTLM authenticating pool, contributed by erikcederstran

Issue #10, see: http://code.google.com/p/urllib3/issues/detail?id=10


## NTLMConnectionPool {doc}

    Implements an NTLM authentication version of an urllib3 connection pool
    

## NTLMConnectionPool.__init__ {doc}

        authurl is a random URL on the server that is protected by NTLM.
        user is the Windows user, probably in the DOMAIN\\username format.
        pw is the password for the user.
        

## NTLMConnectionPool._new_conn#assign:self.num_connections {lead}
Performs the NTLM handshake that secures the connection. The socket
must be kept open while requests are performed.

## NTLMConnectionPool._new_conn#assign:headers[req_header]~1 {lead}
Send negotiation message

## NTLMConnectionPool._new_conn#assign:res.fp~1 {lead}
Remove the reference to the socket, so that it can not be closed by
the response object (we want to keep the socket open)

## NTLMConnectionPool._new_conn#assign:auth_header_values {lead}
Server should respond with a challenge message

## NTLMConnectionPool._new_conn#assign:ServerChallenge, NegotiateFlags {lead}
Send authentication message
