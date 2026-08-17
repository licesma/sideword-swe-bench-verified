---
style: plain
---

## popen_wrapper {doc}

    Friendly wrapper around Popen.

    Return stdout output, stderr output, and OS status code.
    

## find_command#if:pathext is None {lead}
check if there are funny path extensions for executables, e.g. Windows

## find_command#for:ext in pathext {lead}
don't use extensions if the command ends with one of them

## find_command#for:p in path {lead}
check if we find the command on PATH

## get_random_secret_key {doc}

    Return a 50 character random string usable as a SECRET_KEY setting value.
    

## parse_apps_and_model_labels {doc}

    Parse a list of "app_label.ModelName" or "app_label" strings into actual
    objects and return a two-element tuple:
        (set of model classes, set of app_configs).
    Raise a CommandError if some specified models or apps don't exist.
    

## get_command_line_option {doc}

    Return the value of a command line option (which should include leading
    dashes, e.g. '--testrunner') from an argument list. Return None if the
    option wasn't passed or if the argument list couldn't be parsed.
    

## normalize_path_patterns {doc}
Normalize an iterable of glob style patterns based on OS.

## is_ignored_path {doc}

    Check if the given path should be ignored or not based on matching
    one of the glob style `ignore_patterns`.
    
