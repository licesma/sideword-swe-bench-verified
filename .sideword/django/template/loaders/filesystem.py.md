---
style: plain
---

## <module> {doc}

Wrapper for loading templates from the filesystem.


## Loader.get_template_sources {doc}

        Return an Origin object pointing to an absolute path in each directory
        in template_dirs. For security reasons, if a path doesn't lie inside
        one of the template_dirs it is excluded from the result set.
        

## Loader.get_template_sources#for:template_dir in self.get_dirs()/try/except:SuspiciousFileOperation/continue {lead}
The joined path was located outside of this template_dir
(it might be inside another one, so this isn't fatal).
