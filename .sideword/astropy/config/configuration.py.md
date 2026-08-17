---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module> {doc}
This module contains classes and functions to standardize access to
configuration files for Astropy and affiliated packages.

.. note::
    The configuration system makes use of the 'configobj' package, which stores
    configuration in a text format like that used in the standard library
    `ConfigParser`. More information and documentation for configobj can be
    found at https://configobj.readthedocs.io .


## InvalidConfigurationItemWarning {doc}
 A Warning that is issued when the configuration value specified in the
    astropy configuration file does not match the type expected for that
    configuration value.
    

## ConfigurationMissingWarning#decorator:deprecated {lead}
This was raised with Astropy < 4.3 when the configuration file was not found.
It is kept for compatibility and should be removed at some point.

## ConfigurationMissingWarning {doc}
 A Warning that is issued when the configuration directory cannot be
    accessed (usually due to a permissions problem). If this warning appears,
    configuration items will be set to their defaults rather than read from the
    configuration file, and no configuration will persist across sessions.
    

## ConfigurationDefaultMissingError {lead}
these are not in __all__ because it's not intended that a user ever see them

## ConfigurationDefaultMissingError {doc}
 An exception that is raised when the configuration defaults (which
    should be generated at build-time) are missing.
    

## ConfigurationDefaultMissingWarning {lead}
this is used in astropy/__init__.py

## ConfigurationDefaultMissingWarning {doc}
 A warning that is issued when the configuration defaults (which
    should be generated at build-time) are missing.
    

## ConfigurationChangedWarning {doc}

    A warning that the configuration options have changed.
    

## ConfigNamespace {doc}

    A namespace of configuration items.  Each subpackage with
    configuration items should define a subclass of this class,
    containing `ConfigItem` instances as members.

    For example::

        class Conf(_config.ConfigNamespace):
            unicode_output = _config.ConfigItem(
                False,
                'Use Unicode characters when outputting values, ...')
            use_color = _config.ConfigItem(
                sys.platform != 'win32',
                'When True, use ANSI color escape sequences when ...',
                aliases=['astropy.utils.console.USE_COLOR'])
        conf = Conf()
    

## ConfigNamespace.values {doc}
Iterate over configuration item values.

## ConfigNamespace.items {doc}
Iterate over configuration item ``(name, value)`` pairs.

## ConfigNamespace.reload {doc}

        Reload a configuration item from the configuration file.

        Parameters
        ----------
        attr : str, optional
            The name of the configuration parameter to reload.  If not
            provided, reload all configuration parameters.
        

## ConfigNamespace.reset {doc}

        Reset a configuration item to its default.

        Parameters
        ----------
        attr : str, optional
            The name of the configuration parameter to reload.  If not
            provided, reset all configuration parameters.
        

## ConfigItem {doc}

    A setting and associated value stored in a configuration file.

    These objects should be created as members of
    `ConfigNamespace` subclasses, for example::

        class _Conf(config.ConfigNamespace):
            unicode_output = config.ConfigItem(
                False,
                'Use Unicode characters when outputting values, and writing widgets '
                'to the console.')
        conf = _Conf()

    Parameters
    ----------
    defaultvalue : object, optional
        The default value for this item. If this is a list of strings, this
        item will be interpreted as an 'options' value - this item must be one
        of those values, and the first in the list will be taken as the default
        value.

    description : str or None, optional
        A description of this item (will be shown as a comment in the
        configuration file)

    cfgtype : str or None, optional
        A type specifier like those used as the *values* of a particular key
        in a ``configspec`` file of ``configobj``. If None, the type will be
        inferred from the default value.

    module : str or None, optional
        The full module name that this item is associated with. The first
        element (e.g. 'astropy' if this is 'astropy.config.configuration')
        will be used to determine the name of the configuration file, while
        the remaining items determine the section. If None, the package will be
        inferred from the package within which this object's initializer is
        called.

    aliases : str, or list of str, optional
        The deprecated location(s) of this configuration item.  If the
        config item is not found at the new location, it will be
        searched for at all of the old locations.

    Raises
    ------
    RuntimeError
        If ``module`` is `None`, but the module this item is created from
        cannot be determined.
    

## ConfigItem._validator {lead}
this is used to make validation faster so a Validator object doesn't
have to be created every time

## ConfigItem.__init__#if:cfgtype is None {lead}
now determine cfgtype if it is not given

## ConfigItem.__init__#if:cfgtype is None/if:isiterable(defaultvalue) and not isinstance(defaultvalue, str)/assign:dvstr {lead}
it is an options list

## ConfigItem.set {doc}

        Sets the current value of this ``ConfigItem``.

        This also updates the comments that give the description and type
        information.

        Parameters
        ----------
        value
            The value this item should be set to.

        Raises
        ------
        TypeError
            If the provided ``value`` is not valid for this ``ConfigItem``.
        

## ConfigItem.set_temp {doc}

        Sets this item to a specified value only inside a with block.

        Use as::

            ITEM = ConfigItem('ITEM', 'default', 'description')

            with ITEM.set_temp('newval'):
                #... do something that wants ITEM's value to be 'newval' ...
                print(ITEM)

            # ITEM is now 'default' after the with block

        Parameters
        ----------
        value
            The value to set this item to inside the with block.

        

## ConfigItem.reload {doc}
 Reloads the value of this ``ConfigItem`` from the relevant
        configuration file.

        Returns
        -------
        val : object
            The new value loaded from the configuration file.

        

## ConfigItem.reload#while:cobj.parent is not cobj {lead}
a ConfigObj's parent is itself, so we look for the parent with that

## ConfigItem.__call__ {doc}
 Returns the value of this ``ConfigItem``

        Returns
        -------
        val : object
            This item's value, with a type determined by the ``cfgtype``
            attribute.

        Raises
        ------
        TypeError
            If the configuration value as stored is not this item's type.

        

## ConfigItem._validate_val {doc}
 Validates the provided value based on cfgtype and returns the
        type-cast value

        throws the underlying configobj exception if it fails
        

## ConfigItem._validate_val#return {lead}
note that this will normally use the *class* attribute `_validator`,
but if some arcane reason is needed for making a special one for an
instance or sub-class, it will be used

## _cfgobjs {lead}
this dictionary stores the primary copy of the ConfigObj's for each
root package

## get_config_filename {doc}

    Get the filename of the config file associated with the given
    package or module.
    

## _override_config_file {lead}
This is used by testing to override the config file, so we can test
with various config files that exercise different features of the
config system.

## get_config {doc}
 Gets the configuration object or section associated with a particular
    package or module.

    Parameters
    ----------
    packageormod : str or None
        The package for which to retrieve the configuration object. If a
        string, it must be a valid package name, or if ``None``, the package from
        which this function is called will be used.

    reload : bool, optional
        Reload the file, even if we have it cached.

    rootname : str or None
        Name of the root configuration directory. If ``None`` and
        ``packageormod`` is ``None``, this defaults to be the name of
        the package from which this function is called. If ``None`` and
        ``packageormod`` is not ``None``, this defaults to ``astropy``.

    Returns
    -------
    cfgobj : ``configobj.ConfigObj`` or ``configobj.Section``
        If the requested package is a base package, this will be the
        ``configobj.ConfigObj`` for that package, or if it is a subpackage or
        module, it will return the relevant ``configobj.Section`` object.

    Raises
    ------
    RuntimeError
        If ``packageormod`` is `None`, but the package this item is created
        from cannot be determined.
    

## get_config#if:rootname is None/if:_autopkg/else/assign:rootname {trail}
so we don't break affiliated packages

## get_config#if:cobj is None or reload/try/if:_override_config_file is not None {lead}
This feature is intended only for use by the unit tests

## get_config#if:cobj is None or reload/try/except:OSError/assign:cobj {lead}
This can happen when HOME is not set

## get_config#if:cobj is None or reload/assign:_cfgobjs[pkgname] {lead}
This caches the object, so if the file becomes accessible, this
function won't see it unless the module is reloaded

## get_config#if:secname {trail}
not the root package

## generate_config {doc}
Generates a configuration file, from the list of `ConfigItem`
    objects for each subpackage.

    .. versionadded:: 4.1

    Parameters
    ----------
    pkgname : str or None
        The package for which to retrieve the configuration object.
    filename : str or file-like or None
        If None, the default configuration path is taken from `get_config`.

    

## generate_config#with:verbosity(), warnings.catch_warnings()/for:mod in pkgutil.walk_packages(path=package.__path__, prefix=package.__name__ + '.')/if:mod.module_finder.path.endswith(('test', 'tests')) or mod.name.endswith('setup_package')/continue {lead}
Skip test and setup_package modules

## generate_config#with:verbosity(), warnings.catch_warnings()/for:mod in pkgutil.walk_packages(path=package.__path__, prefix=package.__name__ + '.')/if:mod.name.split('.')[-1].startswith('_')/continue {lead}
Skip private modules

## generate_config#with:contextlib.ExitStack()/if:isinstance(filename, (str, os.PathLike))/else/assign:fp {lead}
assume it's a file object, or io.StringIO

## generate_config#with:contextlib.ExitStack()/assign:subclasses {lead}
Parse the subclasses, ordered by their module name

## generate_config#with:contextlib.ExitStack()/for:conf in sorted(subclasses, key=lambda x: x.__module__)/if:mod.split('.')[0] != pkgname {lead}
Skip modules for other packages, e.g. astropy modules that
would be imported when running the function for astroquery.

## generate_config#with:contextlib.ExitStack()/for:conf in sorted(subclasses, key=lambda x: x.__module__)/if:mod in processed {lead}
Check that modules are not processed twice, which can happen
when they are imported in another module.

## generate_config#with:contextlib.ExitStack()/for:conf in sorted(subclasses, key=lambda x: x.__module__)/for:item in conf().values()/if:print_module/if:item.module != pkgname {lead}
If this is the first item of the module, we print the
module name, but not if this is the root package...

## reload_config {doc}
 Reloads configuration settings from a configuration file for the root
    package of the requested package/module.

    This overwrites any changes that may have been made in `ConfigItem`
    objects.  This applies for any items that are based on this file, which
    is determined by the *root* package of ``packageormod``
    (e.g. ``'astropy.cfg'`` for the ``'astropy.config.configuration'``
    module).

    Parameters
    ----------
    packageormod : str or None
        The package or module name - see `get_config` for details.
    rootname : str or None
        Name of the root configuration directory - see `get_config`
        for details.
    

## reload_config#while:sec.parent is not sec {lead}
look for the section that is its own parent - that's the base object

## is_unedited_config_file {doc}

    Determines if a config file can be safely replaced because it doesn't
    actually contain any meaningful content, i.e. if it contains only comments
    or is completely empty.
    

## is_unedited_config_file#return {lead}
If any of the items is set, return False

## update_default_config#decorator:deprecated {lead}
This function is no more used by astropy but it is kept for the other
packages that may use it (e.g. astroquery). It should be removed at some
point.
this is not in __all__ because it's not intended that a user uses it

## update_default_config {doc}

    Checks if the configuration file for the specified package exists,
    and if not, copy over the default configuration.  If the
    configuration file looks like it has already been edited, we do
    not write over it, but instead write a file alongside it named
    ``pkg.version.cfg`` as a "template" for the user.

    Parameters
    ----------
    pkg : str
        The package to be updated.
    default_cfg_dir_or_fn : str
        The filename or directory name where the default configuration file is.
        If a directory name, ``'pkg.cfg'`` will be used in that directory.
    version : str, optional
        The current version of the given package.  If not provided, it will
        be obtained from ``pkg.__version__``.
    rootname : str
        Name of the root configuration directory.

    Returns
    -------
    updated : bool
        If the profile was updated, `True`, otherwise `False`.

    Raises
    ------
    AttributeError
        If the version number of the package could not determined.

    

## update_default_config#if:not path.isfile(default_cfgfn)/return {lead}
There is no template configuration file, which basically
means the affiliated package is not using the configuration
system, so just return.

## update_default_config#if:version and 'dev' not in version and cfgfn is not None {lead}
Don't install template files for dev versions, or we'll end up
spamming `~/.astropy/config`.

## update_default_config#if:doupdate or needs_template/if:needs_template/if:not identical and not doupdate {lead}
If we just installed a new template file and we can't
update the main configuration file because it has user
changes, display a warning.

## create_config_file {doc}

    Create the default configuration file for the specified package.
    If the file already exists, it is updated only if it has not been
    modified.  Otherwise the ``overwrite`` flag is needed to overwrite it.

    Parameters
    ----------
    pkg : str
        The package to be updated.
    rootname : str
        Name of the root configuration directory.
    overwrite : bool
        Force updating the file if it already exists.

    Returns
    -------
    updated : bool
        If the profile was updated, `True`, otherwise `False`.

    

## create_config_file#import:astropy.logger {lead}
local import to prevent using the logger before it is configured

## create_config_file#assign:template_content~1 {lead}
generate the default config template

## create_config_file#if:cfgfn is not None and path.exists(cfgfn) {lead}
if the file already exists, check that it has not been modified
