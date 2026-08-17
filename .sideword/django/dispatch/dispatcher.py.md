---
style: plain
---

## NO_RECEIVERS {lead}
A marker for caching

## Signal {doc}

    Base class for all signals

    Internal attributes:

        receivers
            { receiverkey (id) : weakref(receiver) }
    

## Signal.__init__ {doc}

        Create a new signal.

        providing_args
            A list of the arguments this signal can pass along in a send() call.
        

## Signal.sender_receivers_cache {lead}
For convenience we create empty caches even if they are not used.
A note about caching: if use_caching is defined, then for each
distinct sender we cache the receivers that sender has in
'sender_receivers_cache'. The cache is cleaned when .connect() or
.disconnect() is called and populated on send().

## Signal.connect {doc}

        Connect receiver to sender for signal.

        Arguments:

            receiver
                A function or an instance method which is to receive signals.
                Receivers must be hashable objects.

                If weak is True, then receiver must be weak referenceable.

                Receivers must be able to accept keyword arguments.

                If a receiver is connected with a dispatch_uid argument, it
                will not be added if another receiver was already connected
                with that dispatch_uid.

            sender
                The sender to which the receiver should respond. Must either be
                a Python object, or None to receive events from any sender.

            weak
                Whether to use weak references to the receiver. By default, the
                module will attempt to use weak references to the receiver
                objects. If this parameter is false, then strong references will
                be used.

            dispatch_uid
                An identifier used to uniquely identify a particular instance of
                a receiver. This will usually be a string, though it may be
                anything hashable.
        

## Signal.connect#if:settings.configured and settings.DEBUG {lead}
If DEBUG is on, check that we got a good receiver

## Signal.connect#if:settings.configured and settings.DEBUG/if:not func_accepts_kwargs(receiver) {lead}
Check for **kwargs

## Signal.connect#if:weak/if:hasattr(receiver, '__self__') and hasattr(receiver, '__func__') {lead}
Check for bound methods

## Signal.disconnect {doc}

        Disconnect receiver from sender for signal.

        If weak references are used, disconnect need not be called. The receiver
        will be remove from dispatch automatically.

        Arguments:

            receiver
                The registered receiver to disconnect. May be none if
                dispatch_uid is specified.

            sender
                The registered sender to disconnect

            dispatch_uid
                the unique identifier of the receiver to disconnect
        

## Signal.send {doc}

        Send signal from sender to all connected receivers.

        If any receiver raises an error, the error propagates back through send,
        terminating the dispatch loop. So it's possible that all receivers
        won't be called if an error is raised.

        Arguments:

            sender
                The sender of the signal. Either a specific object or None.

            named
                Named arguments which will be passed to receivers.

        Returns a list of tuple pairs [(receiver, response), ... ].
        

## Signal.send_robust {doc}

        Send signal from sender to all connected receivers catching errors.

        Arguments:

            sender
                The sender of the signal. Can be any python object (normally one
                registered with a connect if you actually want something to
                occur).

            named
                Named arguments which will be passed to receivers. These
                arguments must be a subset of the argument names defined in
                providing_args.

        Return a list of tuple pairs [(receiver, response), ... ]. May raise
        DispatcherKeyError.

        If any receiver raises an error (specifically any subclass of
        Exception), the error instance is returned as the result for that
        receiver. The traceback is always attached to the error at
        ``__traceback__``.
        

## Signal.send_robust#for:receiver in self._live_receivers(sender) {lead}
Call each receiver with whatever arguments it can accept.
Return a list of tuple pairs [(receiver, response), ... ].

## Signal._clear_dead_receivers#if:self._dead_receivers {lead}
Note: caller is assumed to hold self.lock.

## Signal._live_receivers {doc}

        Filter sequence of receivers to get resolved, live receivers.

        This checks for weak references and resolves them, then returning only
        live receivers.
        

## Signal._live_receivers#if:self.use_caching and not self._dead_receivers/if:receivers is NO_RECEIVERS {lead}
We could end up here with NO_RECEIVERS even if we do check this case in
.send() prior to calling _live_receivers() due to concurrent .send() call.

## Signal._live_receivers#if:receivers is None/with:self.lock/if:self.use_caching/if:not receivers/else/assign:self.sender_receivers_cache[sender] {lead}
Note, we must cache the weakref versions.

## Signal._live_receivers#for:receiver in receivers/if:isinstance(receiver, weakref.ReferenceType)/assign:receiver {lead}
Dereference the weak reference.

## Signal._remove_receiver#assign:self._dead_receivers {lead}
Mark that the self.receivers list has dead weakrefs. If so, we will
clean those up in connect, disconnect and _live_receivers while
holding self.lock. Note that doing the cleanup here isn't a good
idea, _remove_receiver() will be called as side effect of garbage
collection, and so the call can happen while we are already holding
self.lock.

## receiver {doc}

    A decorator for connecting receivers to signals. Used by passing in the
    signal (or list of signals) and keyword arguments to connect::

        @receiver(post_save, sender=MyModel)
        def signal_receiver(sender, **kwargs):
            ...

        @receiver([post_save, post_delete], sender=MyModel)
        def signals_receiver(sender, **kwargs):
            ...
    
