---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_allowed_units {doc}

    From a list of target units (either as strings or unit objects) and physical
    types, return a list of Unit objects.
    

## _get_allowed_units#for:target in targets/try {trail}
unit passed in as a string

## _get_allowed_units#for:target in targets/try/except:ValueError/try {trail}
See if the function writer specified a physical type

## _get_allowed_units#for:target in targets/try/except:ValueError/try/except:KeyError {trail}
Function argument target is invalid

## _get_allowed_units#for:target in targets/try/except:ValueError/assign:target_unit {lead}
get unit directly from physical type id

## _validate_arg_value {doc}

    Validates the object passed in to the wrapped function, ``arg``, with target
    unit or physical type, ``target``.
    

## _validate_arg_value#for:allowed_unit in allowed_units/try/except:AttributeError {trail}
Either there is no .unit or no .is_equivalent

## QuantityInput.as_decorator {doc}

        A decorator for validating the units of arguments to functions.

        Unit specifications can be provided as keyword arguments to the decorator,
        or by using function annotation syntax. Arguments to the decorator
        take precedence over any function annotations present.

        A `~astropy.units.UnitsError` will be raised if the unit attribute of
        the argument is not equivalent to the unit specified to the decorator
        or in the annotation.
        If the argument has no unit attribute, i.e. it is not a Quantity object, a
        `ValueError` will be raised.

        Where an equivalency is specified in the decorator, the function will be
        executed with that equivalency in force.

        Notes
        -----

        The checking of arguments inside variable arguments to a function is not
        supported (i.e. \*arg or \**kwargs).

        Examples
        --------

        .. code-block:: python

            import astropy.units as u
            @u.quantity_input(myangle=u.arcsec)
            def myfunction(myangle):
                return myangle**2


        .. code-block:: python

            import astropy.units as u
            @u.quantity_input
            def myfunction(myangle: u.arcsec):
                return myangle**2

        Also you can specify a return value annotation, which will
        cause the function to always return a `~astropy.units.Quantity` in that
        unit.

        .. code-block:: python

            import astropy.units as u
            @u.quantity_input
            def myfunction(myangle: u.arcsec) -> u.deg**2:
                return myangle**2

        Using equivalencies::

            import astropy.units as u
            @u.quantity_input(myenergy=u.eV, equivalencies=u.mass_energy())
            def myfunction(myenergy):
                return myenergy**2

        

## QuantityInput.__call__#assign:wrapped_signature {lead}
Extract the function signature for the function we are wrapping.

## QuantityInput.__call__.wrapper#decorator:wraps {lead}
Define a new function to return in place of the wrapped one

## QuantityInput.__call__.wrapper#assign:bound_args {lead}
Bind the arguments to our new function to the signature of the original.

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values() {lead}
Iterate through the parameters of the original signature

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.kind in (inspect.Parameter.VAR_KEYWORD, inspect.Parameter.VAR_POSITIONAL) {lead}
We do not support variable arguments (*args, **kwargs)

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.name not in bound_args.arguments and param.default is not param.empty {lead}
Catch the (never triggered) case where bind relied on a default value.

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/assign:arg {lead}
Get the value of this parameter (argument to new function)

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.name in self.decorator_kwargs {lead}
Get target unit or physical type, either from decorator kwargs
  or annotations

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:targets is inspect.Parameter.empty {lead}
If the targets is empty, then no target units or physical
  types were specified so we can continue to the next arg

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:arg is None and param.default is None {lead}
If the argument value is None, and the default value is None,
  pass through the None even if there is a target unit

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:isinstance(targets, str) or not isiterable(targets) {lead}
Here, we check whether multiple target unit/physical type's
  were specified in the decorator/annotation, or whether a
  single string (unit or physical type) or a Unit object was
  specified

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:isinstance(targets, str) or not isiterable(targets)/elif:None in targets {lead}
Check for None in the supplied list of allowed units and, if
  present and the passed value is also None, ignore.

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/call:_validate_arg_value {lead}
Now we loop over the allowed units/physical types and validate
  the value of the argument:

## QuantityInput.__call__.wrapper#with:add_enabled_equivalencies(self.equivalencies) {lead}
Call the original function with any equivalencies in force.
