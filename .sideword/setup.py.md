---
style: plain
---

## overlay_warning {lead}
Warn if we are installing over top of an existing installation. This can
cause issues where files that were deleted from a more recent Django are
still present in site-packages. See #18115.

## <module>#if:"install" in sys.argv/if:lib_paths[0].startswith("/usr/lib/")/call:lib_paths.append {lead}
We have to try also with an explicit prefix of /usr/local in order to
catch Debian's custom user site-packages directory.

## <module>#if:"install" in sys.argv/for:lib_path in lib_paths/if:os.path.exists(existing_path)/assign:overlay_warning {lead}
We note the need for the warning here, but present it after the
command is run, so it's more likely to be seen.

## version {lead}
Dynamically calculate the version based on django.VERSION.
