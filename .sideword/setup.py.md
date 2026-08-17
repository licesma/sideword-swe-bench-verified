---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## __minimum_python_version__ {lead}
This is the same check as astropy/__init__.py but this one has to
happen before importing ah_bootstrap

## VERSION {lead}
VERSION should be PEP386 compatible (http://www.python.org/dev/peps/pep-0386)

## RELEASE {lead}
Indicates if this version is a release version

## cmdclassd {lead}
Populate the dict of setup command overrides; this should be done before
invoking any other functionality from distutils since it can potentially
modify distutils' behavior.

## <module>#call:generate_version_py {lead}
Freeze build information in version.py

## package_info {lead}
Get configuration information from all of the various subpackages.
See the docstring for setup_helpers.update_package_files for more
details.

## <module>#call:package_info['package_data'].setdefault('astropy', []).append {lead}
Add the project-global data

## entry_points {lead}
Add any necessary entry points

## <module>#assign:entry_points['console_scripts'] {lead}
Command-line scripts

## <module>#assign:entry_points['asdf_extensions'] {lead}
Register ASDF extensions

## <module>#if:not os.path.exists(os.path.join(os.path.dirname(__file__), 'PKG-INFO')) {lead}
Make sure to have the packages needed for building astropy, but do not require them
when installing from an sdist as the c files are included there.

## <module>#if:is_distutils_display_option() {lead}
Avoid installing setup_requires dependencies if the user just
queries for information

## <module>#call:setup/arg:requires/item:'numpy' {trail}
scipy not required, but strongly recommended
