---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

Utility functions and classes.


## getattr_recursive {doc}

    Get attributes recursively.
    

## _ServerProxyPoolMethod.__init__ {lead}
some magic to bind an XML-RPC method to an RPC server.
supports "nested" methods (e.g. examples.getStateName)

## ServerProxyPool {doc}

    A thread-safe pool of `xmlrpc.ServerProxy` objects.
    

## ServerProxyPool.__getattr__#return {lead}
magic method dispatcher

## ServerProxyPool.shutdown {doc}
Shut down the proxy pool by closing all active connections.

## ServerProxyPool.shutdown#while:True/call:proxy {lead}
An undocumented but apparently supported way to call methods on
an ServerProxy that are not dispatched to the remote server

## SAMPMsgReplierWrapper {doc}

    Function decorator that allows to automatically grab errors and returned
    maps (if any) from a function bound to a SAMP call (or notify).

    Parameters
    ----------
    cli : :class:`~astropy.samp.SAMPIntegratedClient` or :class:`~astropy.samp.SAMPClient`
        SAMP client instance. Decorator initialization, accepting the instance
        of the client that receives the call or notification.
    

## SAMPMsgReplierWrapper.__call__.wrapped_f#if:get_num_args(f) == 5 or args[2] is None {trail}
notification

## SAMPMsgReplierWrapper.__call__.wrapped_f#if:get_num_args(f) == 5 or args[2] is None/else {trail}
call

## _HubAsClient.__getattr__#return {lead}
magic method dispatcher

## get_num_args {doc}

    Find the number of arguments a function or method takes (excluding ``self``).
    
