---
style: plain
---

## getcfg {doc}

    Search the list of arguments for a valid ini-file for pytest,
    and return a tuple of (rootdir, inifile, cfg-dict).

    note: config is optional and used only to issue warnings explicitly (#2891).
    

## getcfg#for:arg in args/for:base in arg.parts(reverse=True)/for:inibasename in inibasenames/if:exists(p)/if:inibasename == "setup.cfg" and "tool:pytest" in iniconfig.sections/elif:inibasename == "pytest.ini"/return {lead}
allowed to be empty

## get_dirs_from_args#assign:possible_paths {lead}
These look like paths but may not exist
