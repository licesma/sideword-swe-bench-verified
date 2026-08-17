---
style: plain
---

## Command.handle#try/except:OSError/raise:CommandError {lead}
Note that we're assuming OSError means that the client program
isn't installed. There's a possibility OSError would be raised
for some other reason, in which case this error message would be
inaccurate. Still, this message catches the common case.
