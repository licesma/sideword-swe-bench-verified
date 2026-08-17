---
style: plain
---

## <module> {doc}

Email message and email sending related helper functions.


## CachedDnsName {lead}
Cache the hostname, but do it lazily: socket.getfqdn() can take a couple of
seconds, which slows down the restart of the server.
