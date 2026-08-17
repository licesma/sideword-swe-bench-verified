---
style: numpy
---

## <module> {doc}
Utility functions for printing version information.

## get_sys_info {doc}
Returns system information as a dict

## get_sys_info#assign:commit {lead}
get full commit hash

## get_sys_info#try/call:blob.extend/arg:[ ("python", sys.version), ("python-bits", struct.calcsize("P") * 8), ("OS", f"{sysname}"), ("OS-release", f"{release}"), ("machine", f"{machine}"), ("processor", f"{processor}"), ("byteorder", f"{sys.byteorder}"), ("LC_ALL", f'{os.environ.get("LC_ALL", "None")}'), ("LANG", f'{os.environ.get("LANG", "None")}'), ("LOCALE", f"{locale.getlocale()}"), ]/item:("machine", f"{machine}") {lead}
("Version", f"{version}"),

## show_versions {doc}
print the versions of xarray and its dependencies

    Parameters
    ----------
    file : file-like, optional
        print to the given file-like object. Defaults to sys.stdout.
    

## show_versions#assign:deps/item:("xarray", lambda mod: mod.__version__) {lead}
(MODULE_NAME, f(mod) -> mod version)

## show_versions#assign:deps/item:("netCDF4", lambda mod: mod.__version__) {lead}
xarray optionals

## show_versions#assign:deps/item:("setuptools", lambda mod: mod.__version__) {lead}
xarray setup/test

## show_versions#assign:deps/item:("IPython", lambda mod: mod.__version__) {lead}
Misc.
