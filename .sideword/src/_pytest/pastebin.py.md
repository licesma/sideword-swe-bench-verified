---
style: sphinx
---

## <module> {doc}
 submit failure or test session information to a pastebin service. 

## pytest_configure#if:config.option.pastebin == "all"/if:tr is not None {lead}
if no terminal reporter plugin is present, nothing we can do here;
this can happen when this function executes in a slave node
when using pytest-xdist, for example

## pytest_configure#if:config.option.pastebin == "all"/if:tr is not None/assign:config._pastebinfile {lead}
pastebin file will be utf-8 encoded binary file

## pytest_unconfigure#if:hasattr(config, "_pastebinfile")/call:config._pastebinfile.seek {lead}
get terminal contents and delete file

## pytest_unconfigure#if:hasattr(config, "_pastebinfile")/assign:tr {lead}
undo our patching in the terminal reporter

## pytest_unconfigure#if:hasattr(config, "_pastebinfile")/call:tr.write_sep {lead}
write summary

## create_new_paste {doc}

    Creates a new paste using bpaste.net service.

    :contents: paste contents as utf-8 encoded bytes
    :returns: url to the pasted contents
    
