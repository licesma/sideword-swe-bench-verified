---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## Parameter.__init__#assign:self._attr_name {lead}
attribute name on container cosmology class.
really set in __set_name__, but if Parameter is not init'ed as a
descriptor this ensures that the attributes exist.

## Parameter._format_spec#arg:fmt {trail}
deprecated.

## Parameter._unit {lead}
units stuff

## Parameter._fvalidate_in {lead}
Parse registered `fvalidate`

## Parameter._fvalidate_in {trail}
Always store input fvalidate.

## Parameter._attr_name {lead}
attribute name on container cosmology class

## Parameter.name {doc}
Parameter name.

## Parameter.unit {doc}
Parameter unit.

## Parameter.equivalencies {doc}
Equivalencies used when initializing Parameter.

## Parameter.derived {doc}
Whether the Parameter is derived; true parameters are not.

## Parameter.__get__ {lead}
-------------------------------------------
descriptor and property-like methods

## Parameter.__get__#if:cosmology is None {lead}
Get from class

## Parameter.__get__#return {lead}
Get from instance

## Parameter.__set__ {doc}
Allows attribute setting once. Raises AttributeError subsequently.

## Parameter.__set__#if:hasattr(cosmology, self._attr_name_private) {lead}
Raise error if setting 2nd time.

## Parameter.__set__#assign:value {lead}
Validate value, generally setting units if present

## Parameter.__set__#if:hasattr(value, "setflags") {lead}
Make the value read-only, if ndarray-like

## Parameter.__set__#call:setattr {lead}
Set the value on the cosmology

## Parameter.fvalidate#decorator:property {lead}
-------------------------------------------
validate value

## Parameter.fvalidate {doc}
Function to validate a potential value of this Parameter.

## Parameter.validator {doc}
Make new Parameter with custom ``fvalidate``.

        Note: ``Parameter.fvalidator`` must be the top-most descriptor decorator.

        Parameters
        ----------
        fvalidate : callable[[type, type, Any], Any]

        Returns
        -------
        `~astropy.cosmology.Parameter`
            Copy of this Parameter but with custom ``fvalidate``.
        

## Parameter.validate {doc}
Run the validator on this Parameter.

        Parameters
        ----------
        cosmology : `~astropy.cosmology.Cosmology` instance
        value : Any
            The object to validate.

        Returns
        -------
        Any
            The output of calling ``fvalidate(cosmology, self, value)``
            (yes, that parameter order).
        

## Parameter.register_validator {doc}
Decorator to register a new kind of validator function.

        Parameters
        ----------
        key : str
        fvalidate : callable[[object, object, Any], Any] or None, optional
            Value validation function.

        Returns
        -------
        ``validator`` or callable[``validator``]
            if validator is None returns a function that takes and registers a
            validator. This allows ``register_validator`` to be used as a
            decorator.
        

## Parameter.register_validator#if:fvalidate is not None {lead}
fvalidate directly passed

## Parameter.register_validator.register {lead}
for use as a decorator

## Parameter.register_validator.register {doc}
Register validator function.

            Parameters
            ----------
            fvalidate : callable[[object, object, Any], Any]
                Validation function.

            Returns
            -------
            ``validator``
            

## Parameter._get_init_arguments {lead}
-------------------------------------------

## Parameter._get_init_arguments {doc}
Initialization arguments.

        Parameters
        ----------
        processed : bool
            Whether to more closely reproduce the input arguments (`False`,
            default) or the processed arguments (`True`). The former is better
            for string representations and round-tripping with ``eval(repr())``.

        Returns
        -------
        dict[str, Any]
        

## Parameter._get_init_arguments#assign:kw {lead}
The keys are added in this order because `repr` prints them in order.

## Parameter._get_init_arguments#assign:kw/key:fvalidate {lead}
Validator is always turned into a function, but for ``repr`` it's nice
to know if it was originally a string.

## Parameter._get_init_arguments#if:self._format_spec {lead}
fmt will issue a deprecation warning if passed, so only passed if
it's not the default.

## Parameter.clone#assign:kwargs {lead}
Start with defaults, update from kw.

## Parameter.clone#assign:cloned {lead}
All initialization failures, like incorrect input are handled by init

## Parameter.clone#assign:cloned._attr_name {lead}
Transfer over the __set_name__ stuff. If `clone` is used to make a
new descriptor, __set_name__ will be called again, overwriting this.

## Parameter.__eq__#return {lead}
Check equality on all `_init_arguments` & `name`.
Need to compare the processed arguments because the inputs are many-
to-one, e.g. `fvalidate` can be a string or the equivalent function.

## Parameter.__repr__ {doc}
String representation.

        ``eval(repr())`` should work, depending if contents like ``fvalidate``
        can be similarly round-tripped.
        

## _validate_with_unit#decorator:Parameter.register_validator {lead}
===================================================================
Built-in validators

## _validate_with_unit {doc}

    Default Parameter value validator.
    Adds/converts units if Parameter has a unit.
    

## _validate_to_float {doc}
Parameter value validator with units, and converted to float.

## _validate_to_scalar {doc}


## _validate_non_negative {doc}
Parameter value validator where value is a positive float.
