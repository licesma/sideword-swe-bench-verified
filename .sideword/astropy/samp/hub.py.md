---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## SAMPHubServer {doc}

    SAMP Hub Server.

    Parameters
    ----------
    secret : str, optional
        The secret code to use for the SAMP lockfile. If none is is specified,
        the :func:`uuid.uuid1` function is used to generate one.

    addr : str, optional
        Listening address (or IP). This defaults to 127.0.0.1 if the internet
        is not reachable, otherwise it defaults to the host name.

    port : int, optional
        Listening XML-RPC server socket port. If left set to 0 (the default),
        the operating system will select a free port.

    lockfile : str, optional
        Custom lockfile name.

    timeout : int, optional
        Hub inactivity timeout. If ``timeout > 0`` then the Hub automatically
        stops after an inactivity period longer than ``timeout`` seconds. By
        default ``timeout`` is set to 0 (Hub never expires).

    client_timeout : int, optional
        Client inactivity timeout. If ``client_timeout > 0`` then the Hub
        automatically unregisters the clients which result inactive for a
        period longer than ``client_timeout`` seconds. By default
        ``client_timeout`` is set to 0 (clients never expire).

    mode : str, optional
        Defines the Hub running mode. If ``mode`` is ``'single'`` then the Hub
        runs using the standard ``.samp`` lock-file, having a single instance
        for user desktop session. Otherwise, if ``mode`` is ``'multiple'``,
        then the Hub runs using a non-standard lock-file, placed in
        ``.samp-1`` directory, of the form ``samp-hub-<UUID>``, where
        ``<UUID>`` is a unique UUID assigned to the hub.

    label : str, optional
        A string used to label the Hub with a human readable name. This string
        is written in the lock-file assigned to the ``hub.label`` token.

    web_profile : bool, optional
        Enables or disables the Web Profile support.

    web_profile_dialog : class, optional
        Allows a class instance to be specified using ``web_profile_dialog``
        to replace the terminal-based message with e.g. a GUI pop-up. Two
        `queue.Queue` instances will be added to the instance as attributes
        ``queue_request`` and ``queue_result``. When a request is received via
        the ``queue_request`` queue, the pop-up should be displayed, and a
        value of `True` or `False` should be added to ``queue_result``
        depending on whether the user accepted or refused the connection.

    web_port : int, optional
        The port to use for web SAMP. This should not be changed except for
        testing purposes, since web SAMP should always use port 21012.

    pool_size : int, optional
        The number of socket connections opened to communicate with the
        clients.
    

## SAMPHubServer._id {lead}
Generate random ID for the hub

## SAMPHubServer._is_running {lead}
General settings

## SAMPHubServer._web_profile {lead}
Web profile specific attributes

## SAMPHubServer._thread_lock {lead}
Threading stuff

## SAMPHubServer._last_activity_time {lead}
Variables for timeout testing:

## SAMPHubServer._hub_msg_id_counter {lead}
Hub message id counter, used to create hub msg ids

## SAMPHubServer._hub_secret_code_customized {lead}
Hub secret code

## SAMPHubServer._hub_public_id {lead}
Hub public id (as SAMP client)

## SAMPHubServer._private_keys {lead}
Client ids
{private_key: (public_id, timestamp)}

## SAMPHubServer._metadata {lead}
Metadata per client
{private_key: metadata}

## SAMPHubServer._mtype2ids {lead}
List of subscribed clients per MType
{mtype: private_key list}

## SAMPHubServer._id2mtypes {lead}
List of subscribed MTypes per client
{private_key: mtype list}

## SAMPHubServer._xmlrpc_endpoints {lead}
List of XML-RPC addresses per client
{public_id: (XML-RPC address, ServerProxyPool instance)}

## SAMPHubServer._sync_msg_ids_heap {lead}
Synchronous message id heap

## SAMPHubServer._client_id_counter {lead}
Public ids counter

## SAMPHubServer.id {doc}

        The unique hub ID.
        

## SAMPHubServer._register_standard_api#call:server.register_function~1 {lead}
Standard Profile only operations

## SAMPHubServer._register_standard_api#call:server.register_function~3 {lead}
Standard API operations

## SAMPHubServer._register_web_profile_api#call:server.register_function~1 {lead}
Web Profile methods like Standard Profile

## SAMPHubServer._register_web_profile_api#call:server.register_function~15 {lead}
Methods particularly for Web Profile

## SAMPHubServer._start_web_profile_server#if:self._web_profile_dialog is not None/assign:self._web_profile_dialog.queue_request {lead}
TODO: Some sort of duck-typing on the web_profile_dialog object

## SAMPHubServer._start_web_profile_server#try/except:socket.error/assign:self._web_profile_requests_queue {lead}
Cleanup

## SAMPHubServer._launch_thread#assign:remove {lead}
Remove inactive threads

## SAMPHubServer._launch_thread#assign:t {lead}
Start new thread

## SAMPHubServer._launch_thread#call:self._launched_threads.append {lead}
Add to list of launched threads

## SAMPHubServer._timeout_test_hub#while:self._is_running/call:time.sleep/arg:0.05 {trail}
keep this small to check _is_running often

## SAMPHubServer._timeout_test_client#while:self._is_running/call:time.sleep/arg:0.05 {trail}
keep this small to check _is_running often

## SAMPHubServer.start {doc}

        Start the current SAMP Hub instance and create the lock file. Hub
        start-up can be blocking or non blocking depending on the ``wait``
        parameter.

        Parameters
        ----------
        wait : bool
            If `True` then the Hub process is joined with the caller, blocking
            the code flow. Usually `True` option is used to run a stand-alone
            Hub in an executable script. If `False` (default), then the Hub
            process runs in a separated thread. `False` is usually used in a
            Python shell.
        

## SAMPHubServer.params {doc}

        The hub parameters (which are written to the logfile)
        

## SAMPHubServer.params#assign:params['samp.secret'] {lead}
Keys required by standard profile

## SAMPHubServer.params#assign:params['hub.id'] {lead}
Custom keys

## SAMPHubServer.stop {doc}

        Stop the current SAMP Hub instance and delete the lock file.
        

## SAMPHubServer.stop#call:self._join_all_threads {lead}
Reset variables
TODO: What happens if not all threads are stopped after timeout?

## SAMPHubServer._join_all_threads#assign:current_thread {lead}
In some cases, ``stop`` may be called from some of the sub-threads,
so we just need to make sure that we don't try and shut down the
calling thread.

## SAMPHubServer.is_running {doc}
Return an information concerning the Hub running status.

        Returns
        -------
        running : bool
            Is the hub running?
        

## SAMPHubServer._serve_forever#while:self._is_running/if:self._web_profile/if:self._web_profile_dialog is None {lead}
We now check if there are any connection requests from the
web profile, and if so, we initialize the pop-up.

## SAMPHubServer._serve_forever#while:self._is_running/if:self._web_profile/try {lead}
We now check for requests over the web profile socket, and we
also update the pop-up in case there are any changes.

## SAMPHubServer._notify_register#for:mtype in msubs/if:mtype in self._mtype2ids/for:key in self._mtype2ids[mtype]/call:self._notify {lead}
if key != private_key:

## SAMPHubServer._notify_metadata#for:mtype in msubs/if:mtype in self._mtype2ids/for:key in self._mtype2ids[mtype]/call:self._notify {lead}
if key != private_key:

## SAMPHubServer._set_xmlrpc_callback#if:private_key in self._private_keys/call:log.debug {lead}
Dictionary stored with the public id

## SAMPHubServer._register#if:secret == self._hub_secret/else/raise:SAMPProxyError {lead}
return {"samp.self-id": "", "samp.private-key": "", "samp.hub-id": ""}

## SAMPHubServer._declare_subscriptions#if:private_key in self._private_keys/if:private_key in self._id2mtypes {lead}
remove subscription to previous mtypes

## SAMPHubServer._declare_subscriptions#if:private_key in self._private_keys/if:private_key in self._id2mtypes/for:mtype in prev_mtypes/try/except:ValueError {trail}
private_key is not in list

## SAMPHubServer._declare_subscriptions#if:private_key in self._private_keys/assign:original_mtypes {lead}
remove duplicated MType for wildcard overwriting

## SAMPHubServer._reply {doc}

        The main method that gets called for replying. This starts up an
        asynchronous reply thread and returns.
        

## SAMPHubServer._retry_method {doc}

        This method is used to retry a SAMP call several times.

        Parameters
        ----------
        recipient_private_key
            The private key of the receiver of the call
        recipient_public_key
            The public key of the receiver of the call
        samp_method_name : str
            The name of the SAMP method to call
        arg_params : tuple
            Any additional arguments to be passed to the SAMP method
        

## SAMPHubServer._retry_method#for:attempt in range(conf.n_retries)/try/if:self._web_profile and recipient_private_key in self._web_profile_callbacks/assign:callback {lead}
Web Profile

## SAMPHubServer._retry_method#for:attempt in range(conf.n_retries)/try/if:self._web_profile and recipient_private_key in self._web_profile_callbacks/else/assign:hub {lead}
Standard Profile

## SAMPHubServer._retry_method#assign:error_message {lead}
If we are here, then the above attempts failed

## SAMPHubServer._web_profile_register#if:isinstance(identity_info, dict)/if:"samp.name" not in identity_info {lead}
an old version of the protocol provided just a string with the app name

## SAMPHubServer._web_profile_register#call:self._web_profile_requests_semaphore.put {lead}
Red semaphore for the other threads

## SAMPHubServer._web_profile_register#call:self._web_profile_requests_queue.put {lead}
Set the request to be displayed for the current thread

## SAMPHubServer._web_profile_register#assign:response {lead}
Get the popup dialogue response

## SAMPHubServer._web_profile_register#call:self._web_profile_requests_semaphore.get {lead}
OK, semaphore green

## WebProfileDialog {doc}

    A base class to make writing Web Profile GUI consent dialogs
    easier.

    The concrete class must:

        1) Poll ``handle_queue`` periodically, using the timer services
           of the GUI's event loop.  This function will call
           ``self.show_dialog`` when a request requires authorization.
           ``self.show_dialog`` will be given the arguments:

              - ``samp_name``: The name of the application making the request.

              - ``details``: A dictionary of details about the client
                making the request.

              - ``client``: A hostname, port pair containing the client
                address.

              - ``origin``: A string containing the origin of the
                request.

        2) Call ``consent`` or ``reject`` based on the user's response to
           the dialog.
    

## WebProfileDialog.handle_queue#try/except:queue.Empty {trail}
queue is set but empty

## WebProfileDialog.handle_queue#try/except:AttributeError {trail}
queue has not been set yet

## WebProfileDialog.handle_queue#try/else/if:isinstance(request[0], str) {trail}
To support the old protocol version
