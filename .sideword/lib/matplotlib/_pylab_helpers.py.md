---
style: plain
---

## <module> {doc}

Manage figures for pyplot interface.


## Gcf {doc}

    Singleton to manage a set of integer-numbered figures.

    This class is never instantiated; it consists of two class
    attributes (a list and a dictionary), and a set of static
    methods that operate on those attributes, accessing them
    directly as class attributes.

    Attributes:

        *figs*:
          dictionary of the form {*num*: *manager*, ...}

        *_activeQue*:
          list of *managers*, with active one at the end

    

## Gcf.get_fig_manager {doc}

        If figure manager *num* exists, make it the active
        figure and return the manager; otherwise return *None*.
        

## Gcf.destroy {doc}

        Try to remove all traces of figure *num*.

        In the interactive backends, this is bound to the
        window "destroy" and "delete" events.
        

## Gcf.destroy_fig {doc}
*fig* is a Figure instance

## Gcf.destroy_all#import:gc {lead}
this is need to ensure that gc is available in corner cases
where modules are being torn down after install with easy_install

## Gcf.has_fignum {doc}

        Return *True* if figure *num* exists.
        

## Gcf.get_all_fig_managers {doc}

        Return a list of figure managers.
        

## Gcf.get_num_fig_managers {doc}

        Return the number of figures being managed.
        

## Gcf.get_active {doc}

        Return the manager of the active figure, or *None*.
        

## Gcf.set_active {doc}

        Make the figure corresponding to *manager* the active one.
        

## Gcf.draw_all {doc}

        Redraw all figures registered with the pyplot
        state machine.
        
