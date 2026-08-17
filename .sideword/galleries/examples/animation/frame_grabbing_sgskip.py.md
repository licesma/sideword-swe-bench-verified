---
style: plain
---

## <module> {doc}

==============
Frame grabbing
==============

Use a MovieWriter directly to grab individual frames and write them to a
file.  This avoids any event loop integration, and thus works even with the Agg
backend.  This is not recommended for use in an interactive setting.

Output generated via `matplotlib.animation.Animation.to_jshtml`.


## <module>#call:np.random.seed {lead}
Fixing random state for reproducibility
