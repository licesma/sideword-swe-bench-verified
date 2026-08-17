---
style: plain
---

## <module>#import:io {lead}
\##############################################################################
Customizable Pickler with some basic reducers

author: Thomas Moreau

adapted from multiprocessing/reduction.py (17/02/2017)
 * Replace the ForkingPickler with a similar _LokyPickler,
 * Add CustomizableLokyPickler to allow customizing pickling process
   on the fly.


## <module>#try~1/import:cPickle {lead}
Python 2 compat

## _ReducerRegistry {lead}
\##############################################################################
Enable custom pickling in Loky.
To allow instance customization of the pickling process, we use 2 classes.
_ReducerRegistry gives module level customization and CustomizablePickler
permits to use instance base custom reducers. Only CustomizablePickler
should be used.

## _ReducerRegistry {doc}
Registry for custom reducers.

    HIGHEST_PROTOCOL is selected by default as this pickler is used
    to pickle ephemeral datastructures for interprocess communication
    hence no backward compatibility is required.

    

## _ReducerRegistry.dispatch_table {lead}
We override the pure Python pickler as its the only way to be able to
customize the dispatch table without side effects in Python 2.6
to 3.2. For Python 3.3+ leverage the new dispatch_table
feature from http://bugs.python.org/issue14166 that makes it possible
to use the C implementation of the Pickler which is faster.

## _ReducerRegistry.register {doc}
Attach a reducer function to a given type in the dispatch table.

## _ReducerRegistry.register.dispatcher {lead}
Python 2 pickler dispatching is not explicitly customizable.
Let us use a closure to workaround this limitation.

## register {lead}
\##############################################################################
Registers extra pickling routines to improve picklization  for loky

## _reduce_method {lead}
make methods picklable

## _reduce_method_descriptor {lead}
PyPy uses functions instead of method_descriptors and wrapper_descriptors

## _reduce_partial {lead}
Make partial func pickable

## <module>#try~2 {lead}
global variable to change the pickler behavior

## <module>#try~2/except:ImportError/assign:DEFAULT_ENV {lead}
If cloudpickle is not present, fallback to pickle

## set_loky_pickler#if:loky_pickler in ["", None] {lead}
The default loky_pickler is cloudpickle

## set_loky_pickler.CustomizablePickler._dispatch {lead}
Make the dispatch registry an instance level attribute instead of
a reference to the class dictionary under Python 2

## set_loky_pickler.CustomizablePickler._dispatch_table {lead}
Under Python 3 initialize the dispatch table with a copy of the
default registry

## set_loky_pickler.CustomizablePickler.register {doc}
Attach a reducer function to a given type in the dispatch table.
            

## set_loky_pickler.CustomizablePickler.register.dispatcher {lead}
Python 2 pickler dispatching is not explicitly customizable.
Let us use a closure to workaround this limitation.

## <module>#call:set_loky_pickler {lead}
Set it to its default value

## loads#if:sys.version_info < (3, 3) and isinstance(buf, io.BytesIO) {lead}
Compat for python2.7 version

## dump {doc}
Replacement for pickle.dump() using _LokyPickler.
