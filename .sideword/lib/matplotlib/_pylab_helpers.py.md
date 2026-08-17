---
style: plain
---

## <module> {doc}

Manage figures for the pyplot interface.


## Gcf {doc}

    Singleton to maintain the relation between figures and their managers, and
    keep track of and "active" figure and manager.

    The canvas of a figure created through pyplot is associated with a figure
    manager, which handles the interaction between the figure and the backend.
    pyplot keeps track of figure managers using an identifier, the "figure
    number" or "manager number" (which can actually be any hashable value);
    this number is available as the :attr:`number` attribute of the manager.

    This class is never instantiated; it consists of an `OrderedDict` mapping
    figure/manager numbers to managers, and a set of class methods that
    manipulate this `OrderedDict`.

    Attributes
    ----------
    figs : OrderedDict
        `OrderedDict` mapping numbers to managers; the active manager is at the
        end.
    

## Gcf.get_fig_manager {doc}

        If manager number *num* exists, make it the active one and return it;
        otherwise return *None*.
        

## Gcf.destroy {doc}

        Destroy manager *num* -- either a manager instance or a manager number.

        In the interactive backends, this is bound to the window "destroy" and
        "delete" events.

        It is recommended to pass a manager instance, to avoid confusion when
        two managers share the same number.
        

## Gcf.destroy#call:gc.collect {lead}
Full cyclic garbage collection may be too expensive to do on every
figure destruction, so we collect only the youngest two generations.
see: https://github.com/matplotlib/matplotlib/pull/3045

## Gcf.destroy_fig {doc}
Destroy figure *fig*.

## Gcf.destroy_all {doc}
Destroy all figures.

## Gcf.destroy_all#import:gc {lead}
Reimport gc in case the module globals have already been removed
during interpreter shutdown.

## Gcf.has_fignum {doc}
Return whether figure number *num* exists.

## Gcf.get_all_fig_managers {doc}
Return a list of figure managers.

## Gcf.get_num_fig_managers {doc}
Return the number of figures being managed.

## Gcf.get_active {doc}
Return the active manager, or *None* if there is no manager.

## Gcf._set_new_active_manager {doc}
Adopt *manager* into pyplot and make it the active manager.

## Gcf.set_active {doc}
Make *manager* the active manager.

## Gcf.draw_all {doc}

        Redraw all stale managed figures, or, if *force* is True, all managed
        figures.
        
