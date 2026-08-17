---
style: sphinx
---

## TemplateCommand {doc}

    Copies either a Django application layout template or a Django project
    layout template into the specified directory.

    :param style: A color style object (see django.core.management.color).
    :param app_or_project: The string 'app' or 'project'.
    :param name: The name of the application or project.
    :param directory: The directory to which the template should be copied.
    :param options: The additional variables passed to project or app templates
    

## TemplateCommand.url_schemes {lead}
The supported URL schemes

## TemplateCommand.leave_locale_alone {lead}
Can't perform any active locale changes during this command, because
setting might not be available at all.

## TemplateCommand.rewrite_template_suffixes {lead}
Rewrite the following suffixes when determining the target filename.

## TemplateCommand.rewrite_template_suffixes#item:('.py-tpl', '.py') {lead}
Allow shipping invalid .py files without byte-compilation.

## TemplateCommand.handle#if:target is None {lead}
if some directory is given, make sure it's nicely expanded

## TemplateCommand.handle#if:not settings.configured {lead}
Setup a stub settings environment for template rendering

## TemplateCommand.handle#for:root, dirs, files in os.walk(template_dir)/for:filename in files/if:filename.endswith(('.pyo', '.pyc', '.py.class'))/continue {lead}
Ignore some files as they cause various breakages.

## TemplateCommand.handle#for:root, dirs, files in os.walk(template_dir)/for:filename in files/for:old_suffix, new_suffix in self.rewrite_template_suffixes/if:new_path.endswith(old_suffix)/break {trail}
Only rewrite once

## TemplateCommand.handle#for:root, dirs, files in os.walk(template_dir)/for:filename in files/if:new_path.endswith(extensions) or filename in extra_files {lead}
Only render the Python files, as we don't want to
accidentally render Django templates files

## TemplateCommand.handle_template {doc}

        Determines where the app or project templates are.
        Use django.__path__[0] as the default because we don't
        know into which directory Django has been installed.
        

## TemplateCommand.handle_template#if:template is None/else/if:self.is_url(template)/assign:absolute_path {lead}
downloads the file and returns the path

## TemplateCommand.validate_name#if:six.PY2 {lead}
If it's not a valid directory name.

## TemplateCommand.validate_name#if:six.PY2/if:not re.search(r'^[_a-zA-Z]\w*$', name)/if:not re.search(r'^[_a-zA-Z]', name) {lead}
Provide a smart error message, depending on the error.

## TemplateCommand.download {doc}

        Downloads the given URL and returns the file name.
        

## TemplateCommand.download#assign:content_disposition {lead}
Trying to get better name from response headers

## TemplateCommand.download#assign:ext {lead}
Falling back to content type guessing

## TemplateCommand.download#if:used_name != guessed_filename {lead}
Move the temporary file to a filename that has better
chances of being recognized by the archive utils

## TemplateCommand.download#return {lead}
Giving up

## TemplateCommand.splitext {doc}

        Like os.path.splitext, but takes off .tar, too
        

## TemplateCommand.extract {doc}

        Extracts the given file to a temporarily and returns
        the path of the directory with the extracted content.
        

## TemplateCommand.is_url {doc}

        Returns True if the name looks like a URL
        

## TemplateCommand.make_writeable {doc}

        Make sure that the file is writeable.
        Useful if our source is read-only.
        

## TemplateCommand.make_writeable#if:sys.platform.startswith('java')/return {lead}
On Jython there is no os.access()
