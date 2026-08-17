---
style: plain
---

## Printer {doc}
 Generic printer

    Its job is to provide infrastructure for implementing new printers easily.

    If you want to define your custom Printer or your custom printing method
    for your custom class then see the example above: printer_example_ .
    

## Printer._context {trail}
mutable during printing

## Printer._print_level {lead}
_print_level is the number of times self._print() was recursively
called. See StrPrinter._print_Float() for an example of usage

## Printer.set_global_settings {doc}
Set system-wide printing settings. 

## Printer.doprint {doc}
Returns printer's representation for expr (as a string)

## Printer._print {doc}
Internal dispatcher

        Tries the following concepts to print an expression:
            1. Let the object print itself if it knows how.
            2. Take the best fitting method defined in the printer.
            3. As fall-back use the emptyPrinter method for the printer.
        

## Printer._print#try/if:self.printmethod and hasattr(expr, self.printmethod) and not isinstance(expr, BasicMeta) {lead}
If the printer defines a name for a printing method
(Printer.printmethod) and the object knows for itself how it
should be printed, use that method.

## Printer._print#try/assign:classes {lead}
See if the class of expr is known, or if one of its super
classes is known, and use that print function
Exception: ignore the subclasses of Undefined, so that, e.g.,
Function('gamma') does not get dispatched to _print_gamma

## Printer._print#try/if:Function in classes {lead}
Another exception: if someone subclasses a known function, e.g.,
gamma, and changes the name, then ignore _print_gamma

## Printer._print#try/return {lead}
Unknown object, fall back to the emptyPrinter.

## Printer._as_ordered_terms {doc}
A compatibility function for ordering terms in Add. 

## _PrintFunction {doc}

    Function wrapper to replace ``**settings`` in the signature with printer defaults
    

## _PrintFunction.__init__#assign:params {lead}
find all the non-setting arguments

## _PrintFunction.__reduce__#return {lead}
Since this is used as a decorator, it replaces the original function.
The default pickling will try to pickle self.__wrapped__ and fail
because the wrapped function can't be retrieved by name.

## print_function {doc}
 A decorator to replace kwargs with the printer settings in __signature__ 

## print_function.decorator#if:sys.version_info < (3, 9)/assign:cls {lead}
We have to create a subclass so that `help` actually shows the docstring in older Python versions.
IPython and Sphinx do not need this, only a raw Python console.
