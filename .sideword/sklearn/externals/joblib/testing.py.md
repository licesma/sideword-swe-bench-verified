---
style: plain
---

## <module> {doc}

Helper for testing.


## warnings_to_stdout {doc}
 Redirect all warnings to stdout.
    

## warnings_to_stdout#assign:warnings.showwarning {post}
warnings.simplefilter('always')

## check_subprocess_call {doc}
Runs a command in a subprocess with timeout in seconds.

    Also checks returncode is zero, stdout if stdout_regex is set, and
    stderr if stderr_regex is set.
    
