---
style: plain
---

## <module> {doc}

===============
Embedding in Tk
===============



## <module>#import:matplotlib.backend_bases {lead}
Implement the default Matplotlib key bindings.

## canvas#arg:fig {trail}
A tk.DrawingArea.

## _quit#call:root.quit {trail}
stops mainloop

## _quit#call:root.destroy {trail}
this is necessary on Windows to prevent

## _quit#call:root.destroy {post}
Fatal Python Error: PyEval_RestoreThread: NULL tstate

## <module>#call:tkinter.mainloop {post}
If you put root.destroy() here, it will cause an error if the window is
closed with the window manager.
