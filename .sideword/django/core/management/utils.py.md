---
style: plain
---

## popen_wrapper {doc}

    Friendly wrapper around Popen.

    Returns stdout output, stderr output and OS status code.
    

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
    
