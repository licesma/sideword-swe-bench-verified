---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## _get_allowed_units {doc}

    From a list of target units (either as strings or unit objects) and physical
    types, return a list of Unit objects.
    

## _get_allowed_units#for:target in targets/try/except:(TypeError, ValueError)/try/except:(TypeError, ValueError, KeyError) {trail}
KeyError for Enum

## _validate_arg_value {doc}

    Validates the object passed in to the wrapped function, ``arg``, with target
    unit or physical type, ``target``.
    

## _validate_arg_value#if:dimensionless_unscaled in allowed_units and not strict_dimensionless and not hasattr(arg, "unit") {lead}
If dimensionless is an allowed unit and the argument is unit-less,
  allow numbers or numpy arrays with numeric dtypes

## _validate_arg_value#for:allowed_unit in allowed_units/try/except:AttributeError {trail}
Either there is no .unit or no .is_equivalent

## _parse_annotation#try {lead}
check if unit-like

## _parse_annotation#try/except:(TypeError, ValueError)/try/except:(TypeError, ValueError, KeyError) {trail}
KeyError for Enum

## _parse_annotation#assign:origin {lead}
could be a type hint

## _parse_annotation#if:origin is T.Union/elif:origin is not T.Annotated {trail}
can't be Quantity[]

## _parse_annotation#assign:cls, *annotations {lead}
parse type hint

## _parse_annotation#assign:unit, *rest {lead}
get unit from type hint

## QuantityInput.as_decorator {doc}

        A decorator for validating the units of arguments to functions.

        Unit specifications can be provided as keyword arguments to the
        decorator, or by using function annotation syntax. Arguments to the
        decorator take precedence over any function annotations present.

        A `~astropy.units.UnitsError` will be raised if the unit attribute of
        the argument is not equivalent to the unit specified to the decorator or
        in the annotation. If the argument has no unit attribute, i.e. it is not
        a Quantity object, a `ValueError` will be raised unless the argument is
        an annotation. This is to allow non Quantity annotations to pass
        through.

        Where an equivalency is specified in the decorator, the function will be
        executed with that equivalency in force.

        Notes
        -----
        The checking of arguments inside variable arguments to a function is not
        supported (i.e. \*arg or \**kwargs).

        The original function is accessible by the attributed ``__wrapped__``.
        See :func:`functools.wraps` for details.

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

        Or using a unit-aware Quantity annotation.

        .. code-block:: python

            @u.quantity_input
            def myfunction(myangle: u.Quantity[u.arcsec]):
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

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.kind in ( inspect.Parameter.VAR_KEYWORD, inspect.Parameter.VAR_POSITIONAL, ) {lead}
We do not support variable arguments (*args, **kwargs)

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.name not in bound_args.arguments and param.default is not param.empty {lead}
Catch the (never triggered) case where bind relied on a default value.

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/assign:arg {lead}
Get the value of this parameter (argument to new function)

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.name in self.decorator_kwargs {lead}
Get target unit or physical type, either from decorator kwargs
  or annotations

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:param.name in self.decorator_kwargs/else/assign:targets~2 {lead}
parses to unit if it's an annotation (or list thereof)

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:targets is inspect.Parameter.empty {lead}
If the targets is empty, then no target units or physical
  types were specified so we can continue to the next arg

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:arg is None and param.default is None {lead}
If the argument value is None, and the default value is None,
  pass through the None even if there is a target unit

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:isinstance(targets, str) or not isinstance(targets, Sequence) {lead}
Here, we check whether multiple target unit/physical type's
  were specified in the decorator/annotation, or whether a
  single string (unit or physical type) or a Unit object was
  specified

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:isinstance(targets, str) or not isinstance(targets, Sequence)/elif:None in targets or NoneType in targets {lead}
Check for None in the supplied list of allowed units and, if
  present and the passed value is also None, ignore.

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/if:is_annotation {lead}
If we're dealing with an annotation, skip all the targets that
   are not strings or subclasses of Unit. This is to allow
   non unit related annotations to pass through

## QuantityInput.__call__.wrapper#for:param in wrapped_signature.parameters.values()/call:_validate_arg_value {lead}
Now we loop over the allowed units/physical types and validate
  the value of the argument:

## QuantityInput.__call__.wrapper#with:add_enabled_equivalencies(self.equivalencies) {lead}
Call the original function with any equivalencies in force.

## QuantityInput.__call__.wrapper#assign:ra {lead}
Return
