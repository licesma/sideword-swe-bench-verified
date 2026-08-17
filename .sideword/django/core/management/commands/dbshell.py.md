---
style: plain
---

## Command.handle#try/except:FileNotFoundError/raise:CommandError {lead}
Note that we're assuming the FileNotFoundError relates to the
command missing. It could be raised for some other reason, in
which case this error message would be inaccurate. Still, this
message catches the common case.
