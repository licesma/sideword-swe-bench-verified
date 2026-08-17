---
style: plain
---

## <module> {doc}

The matplotlib build options can be modified with a setup.cfg file. See
setup.cfg.template for more information.


## <module>#import:sys {lead}
NOTE: This file must remain Python 2 compatible for the foreseeable future,
to ensure that we error out properly for people with outdated setuptools
and/or pip.

## <module>#try {lead}
The setuptools version of sdist adds a setup.cfg file to the tree.
We don't want that, so we simply remove it, and it will fall back to
vanilla distutils.

## <module>#import:versioneer {lead}
Get the version from versioneer

## mpl_packages {lead}
These are the packages in the order we want to display them.  This
list may contain strings to create section headers for the display.

## BuildExtraLibraries.build_extensions#try {lead}
Remove the -Wstrict-prototypes option, it's not valid for C++.  Fixed
in Py3.7 as bpo-5755.

## _download_jquery_to#assign:url {lead}
Note: When bumping the jquery-ui version, also update the versions in
single_figure.html and all_figures.html.

## sdist_with_jquery {lead}
Relying on versioneer's implementation detail.

## install_lib_with_jquery {lead}
Affects install and bdist_wheel.

## <module>#if:__name__ == '__main__' {lead}
One doesn't normally see `if __name__ == '__main__'` blocks in a setup.py,
however, this is needed on Windows to avoid creating infinite subprocesses
when using multiprocessing.

## packages {lead}
These are distutils.setup parameters that the various packages add
things to.

## ext_modules {lead}
Dummy extension to trigger build_ext, which will swap it out with real
extensions that can depend on numpy for the build.

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv {lead}
If the user just queries for information, don't bother figuring out which
packages to build or install.

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv/else/call:print_line {lead}
Go through all of the packages and figure out which ones we are
going to build/install.

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv/else/if:required_failed {lead}
Abort if any of the required packages can not be built.

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv/else/for:package in good_packages {lead}
Now collect all of the information we need to build all of the
packages.

## data {lead}
Extension modules only get added in build_ext, as numpy will have
been installed (as setup_requires) at that point.

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv/else/with:open('matplotlibrc.template') {lead}
Write the default matplotlibrc file

## <module>#if:__name__ == '__main__'/if:any('--' + opt in sys.argv for opt in Distribution.display_option_names + ['help']) or 'clean' in sys.argv/else/assign:backend_line_idx, {lead}
Also asserts that there is a single such line.

## <module>#if:__name__ == '__main__'/call:setup {lead}
Finally, pass this all along to distutils to do the heavy lifting.

## <module>#if:__name__ == '__main__'/call:setup/arg:install_requires {lead}
List third-party Python packages that we require

## <module>#if:__name__ == '__main__'/call:setup/arg:zip_safe {lead}
matplotlib has C/C++ extensions, so it's not zip safe.
Telling setuptools this prevents it from doing an automatic
check for zip safety.
