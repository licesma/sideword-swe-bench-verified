---
style: plain
---

## BaseEngine.__init__ {lead}
Core methods: engines have to provide their own implementation
              (except for from_string which is optional).

## BaseEngine.__init__ {doc}

        Initialize the template engine.

        `params` is a dict of configuration settings.
        

## BaseEngine.from_string {doc}

        Create and return a template for the given source code.

        This method is optional.
        

## BaseEngine.get_template {doc}

        Load and return a template for the given name.

        Raise TemplateDoesNotExist if no such template exists.
        

## BaseEngine.template_dirs#decorator:cached_property {lead}
Utility methods: they are provided to minimize code duplication and
                 security issues in third-party backends.

## BaseEngine.template_dirs {doc}

        Return a list of directories to search for templates.
        

## BaseEngine.template_dirs#assign:template_dirs {lead}
Immutable return value because it's cached and shared by callers.

## BaseEngine.iter_template_filenames {doc}

        Iterate over candidate files for template_name.

        Ignore files that don't lie inside configured template dirs to avoid
        directory traversal attacks.
        

## BaseEngine.iter_template_filenames#for:template_dir in self.template_dirs/try/except:SuspiciousFileOperation/pass {lead}
The joined path was located outside of this template_dir
(it might be inside another one, so this isn't fatal).
