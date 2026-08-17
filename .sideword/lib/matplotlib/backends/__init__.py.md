---
style: numpy
---

## _get_running_interactive_framework {lead}
NOTE: plt.switch_backend() (called at import time) will add a "backend"
attribute here for backcompat.

## _get_running_interactive_framework {doc}

    Return the interactive framework whose event loop is currently running, if
    any, or "headless" if no event loop can be started, or None.

    Returns
    -------
    Optional[str]
        One of the following values: "qt5", "qt4", "gtk3", "wx", "tk",
        "macosx", "headless", ``None``.
    

## pylab_setup {doc}

    Return new_figure_manager, draw_if_interactive and show for pyplot.

    This provides the backend-specific functions that are used by pyplot to
    abstract away the difference between backends.

    Parameters
    ----------
    name : str, optional
        The name of the backend to use.  If `None`, falls back to
        ``matplotlib.get_backend()`` (which return :rc:`backend`).

    Returns
    -------
    backend_mod : module
        The module which contains the backend of choice

    new_figure_manager : function
        Create a new figure manager (roughly maps to GUI window)

    draw_if_interactive : function
        Redraw the current figure if pyplot is interactive

    show : function
        Show (and possibly block) any unshown figures.
    

## pylab_setup#if:name is None {lead}
Import the requested backend into a generic module object.

## pylab_setup#assign:Backend {lead}
Create a local Backend class whose body corresponds to the contents of
the backend module.  This allows the Backend class to fill in the missing
methods through inheritance.

## pylab_setup#global:backend {lead}
Need to keep a global reference to the backend for compatibility reasons.
See https://github.com/matplotlib/matplotlib/issues/6092
