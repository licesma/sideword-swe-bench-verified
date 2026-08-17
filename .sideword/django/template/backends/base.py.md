---
style: plain
---

## <module>#import:__future__ {lead}
Since this package contains a "django" module, this is required on Python 2.

## BaseEngine.__init__ {lead}
Core methods: engines have to provide their own implementation
              (except for from_string which is optional).

## BaseEngine.__init__ {doc}

        Initializes the template engine.

        Receives the configuration settings as a dict.
        

## BaseEngine.from_string {doc}

        Creates and returns a template for the given source code.

        This method is optional.
        

## BaseEngine.get_template {doc}

        Loads and returns a template for the given name.

        Raises TemplateDoesNotExist if no such template exists.
        

## BaseEngine.template_dirs#decorator:cached_property {lead}
Utility methods: they are provided to minimize code duplication and
                 security issues in third-party backends.

## BaseEngine.template_dirs {doc}

        Returns a list of directories to search for templates.
        

## BaseEngine.template_dirs#assign:template_dirs {lead}
Immutable return value because it's cached and shared by callers.

## BaseEngine.iter_template_filenames {doc}

        Iterates over candidate files for template_name.

        Ignores files that don't lie inside configured template dirs to avoid
        directory traversal attacks.
        

## BaseEngine.iter_template_filenames#for:template_dir in self.template_dirs/try/except:SuspiciousFileOperation/pass {lead}
The joined path was located outside of this template_dir
(it might be inside another one, so this isn't fatal).
