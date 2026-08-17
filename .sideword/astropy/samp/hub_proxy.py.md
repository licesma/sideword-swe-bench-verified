---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## SAMPHubProxy {doc}

    Proxy class to simplify the client interaction with a SAMP hub (via the
    standard profile).
    

## SAMPHubProxy.is_connected {doc}

        Whether the hub proxy is currently connected to a hub.
        

## SAMPHubProxy.connect {doc}

        Connect to the current SAMP Hub.

        Parameters
        ----------
        hub : `~astropy.samp.SAMPHubServer`, optional
            The hub to connect to.

        hub_params : dict, optional
            Optional dictionary containing the lock-file content of the Hub
            with which to connect. This dictionary has the form
            ``{<token-name>: <token-string>, ...}``.

        pool_size : int, optional
            The number of socket connections opened to communicate with the
            Hub.
        

## SAMPHubProxy.connect#try/except:xmlrpc.ProtocolError/if:p.errcode == 401 {lead}
401 Unauthorized

## SAMPHubProxy.disconnect {doc}

        Disconnect from the current SAMP Hub.
        

## SAMPHubProxy._samp_hub {doc}

        Property to abstract away the path to the hub, which allows this class
        to be used for other profiles.
        

## SAMPHubProxy.ping {doc}

        Proxy to ``ping`` SAMP Hub method (Standard Profile only).
        

## SAMPHubProxy.set_xmlrpc_callback {doc}

        Proxy to ``setXmlrpcCallback`` SAMP Hub method (Standard Profile only).
        

## SAMPHubProxy.register {doc}

        Proxy to ``register`` SAMP Hub method.
        

## SAMPHubProxy.unregister {doc}

        Proxy to ``unregister`` SAMP Hub method.
        

## SAMPHubProxy.declare_metadata {doc}

        Proxy to ``declareMetadata`` SAMP Hub method.
        

## SAMPHubProxy.get_metadata {doc}

        Proxy to ``getMetadata`` SAMP Hub method.
        

## SAMPHubProxy.declare_subscriptions {doc}

        Proxy to ``declareSubscriptions`` SAMP Hub method.
        

## SAMPHubProxy.get_subscriptions {doc}

        Proxy to ``getSubscriptions`` SAMP Hub method.
        

## SAMPHubProxy.get_registered_clients {doc}

        Proxy to ``getRegisteredClients`` SAMP Hub method.
        

## SAMPHubProxy.get_subscribed_clients {doc}

        Proxy to ``getSubscribedClients`` SAMP Hub method.
        

## SAMPHubProxy.notify {doc}

        Proxy to ``notify`` SAMP Hub method.
        

## SAMPHubProxy.notify_all {doc}

        Proxy to ``notifyAll`` SAMP Hub method.
        

## SAMPHubProxy.call {doc}

        Proxy to ``call`` SAMP Hub method.
        

## SAMPHubProxy.call_all {doc}

        Proxy to ``callAll`` SAMP Hub method.
        

## SAMPHubProxy.call_and_wait {doc}

        Proxy to ``callAndWait`` SAMP Hub method.
        

## SAMPHubProxy.reply {doc}

        Proxy to ``reply`` SAMP Hub method.
        
