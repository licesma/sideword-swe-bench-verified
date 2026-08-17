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

## yaml_representer {lead}
\#############################################################################
Serializer Functions
these do Cosmology <-> YAML through a modified dictionary representation of
the Cosmology object. The Unified-I/O functions are just wrappers to the YAML
that calls these functions.

## yaml_representer {doc}
:mod:`yaml` representation of |Cosmology| object.

    Parameters
    ----------
    tag : str
        The class tag, e.g. '!astropy.cosmology.LambdaCDM'

    Returns
    -------
    representer : callable[[`~astropy.io.misc.yaml.AstropyDumper`, |Cosmology|], str]
        Function to construct :mod:`yaml` representation of |Cosmology| object.
    

## yaml_representer.representer {doc}
Cosmology yaml representer function for {}.

        Parameters
        ----------
        dumper : `~astropy.io.misc.yaml.AstropyDumper`
        obj : `~astropy.cosmology.Cosmology`

        Returns
        -------
        str
            :mod:`yaml` representation of |Cosmology| object.
        

## yaml_representer.representer#assign:map {lead}
convert to mapping

## yaml_representer.representer#call:map.pop {lead}
remove the cosmology class info. It's already recorded in `tag`

## yaml_representer.representer#assign:map["meta"] {lead}
make the metadata serializable in an order-preserving way.

## yaml_constructor {doc}
Cosmology| object from :mod:`yaml` representation.

    Parameters
    ----------
    cls : type
        The class type, e.g. `~astropy.cosmology.LambdaCDM`.

    Returns
    -------
    constructor : callable
        Function to construct |Cosmology| object from :mod:`yaml` representation.
    

## yaml_constructor.constructor {doc}
Cosmology yaml constructor function.

        Parameters
        ----------
        loader : `~astropy.io.misc.yaml.AstropyLoader`
        node : `yaml.nodes.MappingNode`
            yaml representation of |Cosmology| object.

        Returns
        -------
        `~astropy.cosmology.Cosmology` subclass instance
        

## yaml_constructor.constructor#assign:map {lead}
create mapping from YAML node

## yaml_constructor.constructor#assign:map["meta"] {lead}
restore metadata to dict

## yaml_constructor.constructor#assign:cosmology {lead}
get cosmology class qualified name from node

## yaml_constructor.constructor#return {lead}
create Cosmology from mapping

## register_cosmology_yaml {doc}
Register :mod:`yaml` for Cosmology class.

    Parameters
    ----------
    cosmo_cls : `~astropy.cosmology.Cosmology` class
    

## register_cosmology_yaml#assign:tag {trail}
Possibly sub fully qualified name for a preferred path

## from_yaml {lead}
\#############################################################################
Unified-I/O Functions

## from_yaml {doc}
Load `~astropy.cosmology.Cosmology` from :mod:`yaml` object.

    Parameters
    ----------
    yml : str
        :mod:`yaml` representation of |Cosmology| object
    cosmology : str, `~astropy.cosmology.Cosmology` class, or None (optional, keyword-only)
        The expected cosmology class (or string name thereof). This argument is
        is only checked for correctness if not `None`.

    Returns
    -------
    `~astropy.cosmology.Cosmology` subclass instance

    Raises
    ------
    TypeError
        If the |Cosmology| object loaded from ``yml`` is not an instance of
        the ``cosmology`` (and ``cosmology`` is not `None`).
    

## from_yaml#if:isinstance(cosmology, str) {lead}
Check argument `cosmology`, if not None
This kwarg is required for compatibility with |Cosmology.from_format|

## to_yaml {doc}
Return the cosmology class, parameters, and metadata as a :mod:`yaml` object.

    Parameters
    ----------
    cosmology : `~astropy.cosmology.Cosmology` subclass instance
    *args
        Not used. Needed for compatibility with
        `~astropy.io.registry.UnifiedReadWriteMethod`

    Returns
    -------
    str
        :mod:`yaml` representation of |Cosmology| object
    

## <module>#for:cosmo_cls in _COSMOLOGY_CLASSES.values() {lead~1}
``read`` cannot handle non-path strings.
 TODO! this says there should be different types of I/O registries.
       not just hacking object conversion on top of file I/O.
def yaml_identify(origin, format, *args, **kwargs):
    """Identify if object uses the yaml format.

    Returns
    -------
    bool
    """
    itis = False
    if origin == "read":
        itis = isinstance(args[1], str) and args[1][0].startswith("!")
        itis &= format in (None, "yaml")

    return itis

## <module>#for:cosmo_cls in _COSMOLOGY_CLASSES.values() {lead~2}
===================================================================
Register

## <module>#call:convert_registry.register_writer/arg:"yaml" {post}
convert_registry.register_identifier("yaml", Cosmology, yaml_identify)
