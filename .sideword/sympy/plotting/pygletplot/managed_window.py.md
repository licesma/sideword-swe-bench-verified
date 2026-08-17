---
style: plain
---

## ManagedWindow {doc}

    A pyglet window with an event loop which executes automatically
    in a separate thread. Behavior is added by creating a subclass
    which overrides setup, update, and/or draw.
    

## ManagedWindow.__init__ {doc}

        It is best not to override this function in the child
        class, unless you need to take additional arguments.
        Do any OpenGL initialization calls in setup().
        

## ManagedWindow.__init__#if:win_args.get('runfromdoctester', False) {lead}
check if this is run from the doctester

## ManagedWindow.__event_loop__ {doc}

        The event loop thread function. Do not override or call
        directly (it is called by __init__).
        

## ManagedWindow.close {doc}

        Closes the window.
        

## ManagedWindow.setup {doc}

        Called once before the event loop begins.
        Override this method in a child class. This
        is the best place to put things like OpenGL
        initialization calls.
        

## ManagedWindow.update {doc}

        Called before draw during each iteration of
        the event loop. dt is the elapsed time in
        seconds since the last update. OpenGL rendering
        calls are best put in draw() rather than here.
        

## ManagedWindow.draw {doc}

        Called after update during each iteration of
        the event loop. Put OpenGL rendering calls
        here.
        
