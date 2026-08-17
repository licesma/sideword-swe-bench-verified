---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}

The following are private functions, included here **FOR REFERENCE ONLY** since
the io registry cannot be displayed. These functions are registered into
:meth:`~astropy.cosmology.Cosmology.to_format` and
:meth:`~astropy.cosmology.Cosmology.from_format` and should only be accessed
via these methods.


## __all__ {trail}
nothing is publicly scoped

## _CosmologyModel {doc}
Base class for Cosmology redshift-method Models.

    .. note::

        This class is not publicly scoped so should not be used directly.
        Instead, from a Cosmology instance use ``.to_format("astropy.model")``
        to create an instance of a subclass of this class.

    `_CosmologyModel` (subclasses) wrap a redshift-method of a
    :class:`~astropy.cosmology.Cosmology` class, converting each non-`None`
    |Cosmology| :class:`~astropy.cosmology.Parameter` to a
    :class:`astropy.modeling.Model` :class:`~astropy.modeling.Parameter`
    and the redshift-method to the model's ``__call__ / evaluate``.

    See Also
    --------
    astropy.cosmology.Cosmology.to_format
    

## _CosmologyModel._cosmology_class {doc}
Cosmology class as a private attribute. Set in subclasses.

## _CosmologyModel._method_name {doc}
Cosmology method name as a private attribute. Set in subclasses.

## _CosmologyModel.cosmology_class {doc}
|Cosmology| class.

## _CosmologyModel.cosmology {doc}
Return |Cosmology| using `~astropy.modeling.Parameter` values.

## _CosmologyModel.method_name {doc}
Redshift-method name on |Cosmology| instance.

## _CosmologyModel.evaluate {lead}
---------------------------------------------------------------

## _CosmologyModel.evaluate {doc}
Evaluate method {method!r} of {cosmo_cls!r} Cosmology.

        The Model wraps the :class:`~astropy.cosmology.Cosmology` method,
        converting each |Cosmology| :class:`~astropy.cosmology.Parameter` to a
        :class:`astropy.modeling.Model` :class:`~astropy.modeling.Parameter`
        (unless the Parameter is None, in which case it is skipped).
        Here an instance of the cosmology is created using the current
        Parameter values and the method is evaluated given the input.

        Parameters
        ----------
        *args, **kwargs
            The first ``n_inputs`` of ``*args`` are for evaluating the method
            of the cosmology. The remaining args and kwargs are passed to the
            cosmology class constructor.
            Any unspecified Cosmology Parameter use the current value of the
            corresponding Model Parameter.

        Returns
        -------
        Any
            Results of evaluating the Cosmology method.
        

## _CosmologyModel.evaluate#assign:ba {lead}
create BoundArgument with all available inputs beyond the Parameters,
which will be filled in next

## _CosmologyModel.evaluate#for:k in self.param_names {lead}
fill in missing Parameters

## _CosmologyModel.evaluate#for:k in self.param_names/if:np.shape(ba.arguments[k]) {lead}
unvectorize, since Cosmology is not vectorized
TODO! remove when vectorized

## _CosmologyModel.evaluate#for:k in self.param_names/if:np.shape(ba.arguments[k]) {trail}
only in __call__

## _CosmologyModel.evaluate#for:k in self.param_names/if:np.shape(ba.arguments[k])/if:k == "m_nu" and len(ba.arguments[k].shape) == 1 {lead}
m_nu is a special case  # TODO! fix by making it 'structured'

## _CosmologyModel.evaluate#assign:cosmo {lead}
make instance of cosmology

## _CosmologyModel.evaluate#assign:result {lead}
evaluate method

## from_model {lead}
\#############################################################################

## from_model#assign:params {lead}
assemble the Parameters

## from_model#for:n in model.param_names/assign:meta[p.name] {lead}
put all attributes in a dict

## to_model#if:not hasattr(cosmology, method) {lead}
get bound method & sig from cosmology (unbound if class).

## to_model#assign:n_inputs {lead}
introspect for number of positional inputs, ignoring "self"

## to_model#assign:attrs {trail}
class attributes

## to_model#assign:params {trail}
Parameters (also class attributes)

## to_model#for:n in cosmology.__parameters__/assign:v/arg:cosmology {trail}
parameter value

## to_model#for:n in cosmology.__parameters__/if:v is None {trail}
skip unspecified parameters

## to_model#for:n in cosmology.__parameters__/assign:params[n] {lead}
add as Model Parameter

## to_model#assign:clsname {lead}
class name is cosmology name + Cosmology + method name + Model

## to_model#assign:CosmoModel {lead}
make Model class

## to_model#assign:CosmoModel.evaluate.__signature__ {lead}
override __signature__ and format the doc.

## to_model#assign:ps {lead}
instantiate class using default values

## model_identify {doc}
Identify if object uses the :class:`~astropy.modeling.Model` format.

    Returns
    -------
    bool
    

## <module>#call:convert_registry.register_reader {lead}
===================================================================
Register
