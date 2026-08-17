---
style: plain
---

## <module> {doc}

    sphinx.events
    ~~~~~~~~~~~~~

    Sphinx core events.

    Gracefully adapted from the TextPress system by Armin.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## <module>#if:False/import:typing {lead}
For type annotation

## <module>#if:False/import:typing/item:Type {trail}
for python3.5.1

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

## EventManager.emit#for:listener in listeners/try/if:self.app is None/call:results.append {lead}
for compatibility; RemovedInSphinx40Warning

## EventManager.emit#for:listener in listeners/try/except:allowed_exceptions/raise {lead}
pass through the errors specified as *allowed_exceptions*

## EventManager.emit_firstresult {doc}
Emit a Sphinx event and returns first result.

        This returns the result of the first handler that doesn't return ``None``.
        
