---
style: numpy
---

## <module> {doc}
Utility functions for printing version information.

## get_sys_info {doc}
Returns system information as a dict

## get_sys_info#assign:commit {lead}
get full commit hash

## get_sys_info#try/call:blob.extend/arg:[ ("python", sys.version), ("python-bits", struct.calcsize("P") * 8), ("OS", "%s" % (sysname)), ("OS-release", "%s" % (release)), ("machine", "%s" % (machine)), ("processor", "%s" % (processor)), ("byteorder", "%s" % sys.byteorder), ("LC_ALL", "%s" % os.environ.get("LC_ALL", "None")), ("LANG", "%s" % os.environ.get("LANG", "None")), ("LOCALE", "%s.%s" % locale.getlocale()), ]/item:("machine", "%s" % (machine)) {lead}
("Version", "%s" % (version)),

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
