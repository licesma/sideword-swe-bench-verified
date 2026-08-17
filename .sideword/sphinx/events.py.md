---
style: plain
---

## <module> {doc}
Sphinx core events.

Gracefully adapted from the TextPress system by Armin.


## core_events {lead}
List of all known core events. Maps name to arguments description.

## EventManager {doc}
Event manager for Sphinx.

## EventManager.add {doc}
Register a custom Sphinx event.

## EventManager.connect {doc}
Connect a handler to specific event.

## EventManager.disconnect {doc}
Disconnect a handler.

## EventManager.emit {doc}
Emit a Sphinx event.

## EventManager.emit#try/except:Exception/pass {lead}
not every object likes to be repr()'d (think
random stuff coming via autodoc)

## EventManager.emit#for:listener in listeners/try/except:allowed_exceptions/raise {lead}
pass through the errors specified as *allowed_exceptions*

## EventManager.emit#for:listener in listeners/try/except:Exception/if:self.app.pdb/raise {lead}
Just pass through the error, so that it can be debugged.

## EventManager.emit_firstresult {doc}
Emit a Sphinx event and returns first result.

        This returns the result of the first handler that doesn't return ``None``.
        
