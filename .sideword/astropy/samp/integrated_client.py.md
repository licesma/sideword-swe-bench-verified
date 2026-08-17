---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## SAMPIntegratedClient {doc}

    A Simple SAMP client.

    This class is meant to simplify the client usage providing a proxy class
    that merges the :class:`~astropy.samp.SAMPClient` and
    :class:`~astropy.samp.SAMPHubProxy` functionalities in a
    simplified API.

    Parameters
    ----------
    name : str, optional
        Client name (corresponding to ``samp.name`` metadata keyword).

    description : str, optional
        Client description (corresponding to ``samp.description.text`` metadata
        keyword).

    metadata : dict, optional
        Client application metadata in the standard SAMP format.

    addr : str, optional
        Listening address (or IP). This defaults to 127.0.0.1 if the internet
        is not reachable, otherwise it defaults to the host name.

    port : int, optional
        Listening XML-RPC server socket port. If left set to 0 (the default),
        the operating system will select a free port.

    callable : bool, optional
        Whether the client can receive calls and notifications. If set to
        `False`, then the client can send notifications and calls, but can not
        receive any.
    

## SAMPIntegratedClient.is_connected#decorator:property {lead}
GENERAL

## SAMPIntegratedClient.is_connected {doc}

        Testing method to verify the client connection with a running Hub.

        Returns
        -------
        is_connected : bool
            True if the client is connected to a Hub, False otherwise.
        

## SAMPIntegratedClient.connect {doc}

        Connect with the current or specified SAMP Hub, start and register the
        client.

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
        

## SAMPIntegratedClient.connect#assign:self.client {lead}
The client has to be instantiated here and not in __init__() because
this allows disconnecting and reconnecting to the HUB. Nonetheless,
the client_arguments are set in __init__() because the
instantiation of the client used to happen there and this retains
backwards compatibility.

## SAMPIntegratedClient.disconnect {doc}

        Unregister the client from the current SAMP Hub, stop the client and
        disconnect from the Hub.
        

## SAMPIntegratedClient.ping {lead}
HUB

## SAMPIntegratedClient.ping {doc}

        Proxy to ``ping`` SAMP Hub method (Standard Profile only).
        

## SAMPIntegratedClient.declare_metadata {doc}

        Proxy to ``declareMetadata`` SAMP Hub method.
        

## SAMPIntegratedClient.get_metadata {doc}

        Proxy to ``getMetadata`` SAMP Hub method.
        

## SAMPIntegratedClient.get_subscriptions {doc}

        Proxy to ``getSubscriptions`` SAMP Hub method.
        

## SAMPIntegratedClient.get_registered_clients {doc}

        Proxy to ``getRegisteredClients`` SAMP Hub method.

        This returns all the registered clients, excluding the current client.
        

## SAMPIntegratedClient.get_subscribed_clients {doc}

        Proxy to ``getSubscribedClients`` SAMP Hub method.
        

## SAMPIntegratedClient.notify {doc}

        Proxy to ``notify`` SAMP Hub method.
        

## SAMPIntegratedClient.notify_all {doc}

        Proxy to ``notifyAll`` SAMP Hub method.
        

## SAMPIntegratedClient.call {doc}

        Proxy to ``call`` SAMP Hub method.
        

## SAMPIntegratedClient.call_all {doc}

        Proxy to ``callAll`` SAMP Hub method.
        

## SAMPIntegratedClient.call_and_wait {doc}

        Proxy to ``callAndWait`` SAMP Hub method.
        

## SAMPIntegratedClient.reply {doc}

        Proxy to ``reply`` SAMP Hub method.
        

## SAMPIntegratedClient.receive_notification {lead}
CLIENT
