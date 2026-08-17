---
style: plain
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## get_extensions#if:int(os.environ.get("ASTROPY_USE_SYSTEM_EXPAT", 0)) or int( os.environ.get("ASTROPY_USE_SYSTEM_ALL", 0) )/else/if:sys.platform.startswith("linux")/call:cfg["extra_link_args"].extend {lead}
This is to ensure we only export the Python entry point
symbols and the linker won't try to use the system expat in
place of ours.
