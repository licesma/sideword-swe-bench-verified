---
style: sphinx
---

## <module> {doc}
Submit failure or test session information to a pastebin service.

## pytest_configure#if:config.option.pastebin == "all"/if:tr is not None {lead}
If no terminal reporter plugin is present, nothing we can do here;
this can happen when this function executes in a worker node
when using pytest-xdist, for example.

## pytest_configure#if:config.option.pastebin == "all"/if:tr is not None/assign:config.stash[pastebinfile_key] {lead}
pastebin file will be UTF-8 encoded binary file.

## pytest_unconfigure#if:pastebinfile_key in config.stash/call:pastebinfile.seek {lead}
Get terminal contents and delete file.

## pytest_unconfigure#if:pastebinfile_key in config.stash/assign:tr {lead}
Undo our patching in the terminal reporter.

## pytest_unconfigure#if:pastebinfile_key in config.stash/call:tr.write_sep {lead}
Write summary.

## create_new_paste {doc}
Create a new paste using the bpaste.net service.

    :contents: Paste contents string.
    :returns: URL to the pasted contents, or an error message.
    

## create_new_paste#try/except:OSError {trail}
urllib errors
