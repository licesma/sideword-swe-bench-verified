---
style: plain
---

## PlotMode {doc}

    Grandparent class for plotting
    modes. Serves as interface for
    registration, lookup, and init
    of modes.

    To create a new plot mode,
    inherit from PlotModeBase
    or one of its children, such
    as PlotSurface or PlotCurve.
    

## PlotMode#assign:i_vars, d_vars {lead}
\# Class-level attributes
\# used to register and lookup
\# plot modes. See PlotModeBase
\# for descriptions and usage.

## PlotMode.draw {lead}
\# Draw is the only method here which
\# is meant to be overridden in child
\# classes, and PlotModeBase provides
\# a base implementation.

## PlotMode._mode_alias_list {lead~1}
\# Everything else in this file has to
\# do with registration and retrieval
\# of plot modes. This is where I've
\# hidden much of the ugliness of automatic
\# plot mode divination...

## PlotMode._mode_alias_list {lead~2}
\# Plot mode registry data structures

## PlotMode._mode_map {trail}
[d][i][alias_str]: class

## PlotMode._mode_default_map {trail}
[d][i]: class

## PlotMode.__new__ {doc}

        This is the function which interprets
        arguments given to Plot.__init__ and
        Plot.__setattr__. Returns an initialized
        instance of the appropriate child class.
        

## PlotMode.__new__#assign:d_vars, intervals {lead}
Interpret the arguments

## PlotMode.__new__#assign:subcls {lead}
Find the appropriate mode

## PlotMode.__new__#assign:o {lead}
Create the object

## PlotMode.__new__#assign:o.d_vars {lead}
Do some setup for the mode instance

## PlotMode._get_mode {doc}

        Tries to return an appropriate mode class.
        Intended to be called only by __new__.

        mode_arg
            Can be a string or a class. If it is a
            PlotMode subclass, it is simply returned.
            If it is a string, it can an alias for
            a mode or an empty string. In the latter
            case, we try to find a default mode for
            the i_var_count and d_var_count.

        i_var_count
            The number of independent variables
            needed to evaluate the d_vars.

        d_var_count
            The number of dependent variables;
            usually the number of functions to
            be evaluated in plotting.

        For example, a Cartesian function y = f(x) has
        one i_var (x) and one d_var (y). A parametric
        form x,y,z = f(u,v), f(u,v), f(u,v) has two
        two i_vars (u,v) and three d_vars (x,y,z).
        

## PlotMode._get_mode#try {lead}
if the mode_arg is simply a PlotMode class,
check that the mode supports the numbers
of independent and dependent vars, then
return it

## PlotMode._get_mode#if:isinstance(mode_arg, string_types) {lead}
If it is a string, there are two possibilities.

## PlotMode._get_mode#if:isinstance(mode_arg, string_types)/if:not mode_arg {lead}
If the string is '', try to find a suitable
default mode

## PlotMode._get_mode#if:isinstance(mode_arg, string_types)/if:not mode_arg/else {lead}
Otherwise, interpret the string as a mode
alias (e.g. 'cartesian', 'parametric', etc)

## PlotMode._get_default_mode#try/except:KeyError/if:i < PlotMode._i_var_max {lead}
Keep looking for modes in higher i var counts
which support the given d var count until we
reach the max i_var count.

## PlotMode._get_aliased_mode#try/except:TypeError/if:i < PlotMode._i_var_max {lead}
Keep looking for modes in higher i var counts
which support the given d var count and alias
until we reach the max i_var count.

## PlotMode._register {doc}

        Called once for each user-usable plot mode.
        For Cartesian2D, it is invoked after the
        class definition: Cartesian2D._register()
        

## PlotMode._register#try/for:a in cls.aliases {lead}
Add the mode to _mode_map under all
given aliases

## PlotMode._register#try/for:a in cls.aliases/if:a not in PlotMode._mode_alias_list/call:PlotMode._mode_alias_list.append {lead}
Also track valid aliases, so
we can quickly know when given
an invalid one in _get_mode.

## PlotMode._register#try/if:cls.is_default/assign:PlotMode._mode_default_map[d][i] {lead}
If this mode was marked as the
default for this d,i combination,
also set that.

## PlotMode._init_mode {doc}

        Initializes the plot mode based on
        the 'mode-specific parameters' above.
        Only intended to be called by
        PlotMode._register(). To use a mode without
        registering it, you can directly call
        ModeSubclass._init_mode().
        

## PlotMode._init_mode#assign:cls.i_vars {lead}
Convert the vars strs into
lists of symbols.

## PlotMode._init_mode#assign:cls.i_var_count {lead}
Var count is used often, calculate
it once here

## PlotMode._init_mode#if:len(cls.aliases) > 0 {lead}
Try to use first alias as primary_alias

## PlotMode._init_mode#for:i in range(cls.i_var_count)/if:len(di[i]) != 3 {lead}
default intervals must be given [min,max,steps]
(no var, but they must be in the same order as i_vars)

## PlotMode._init_mode#for:i in range(cls.i_var_count)/assign:di[i] {lead}
Initialize an incomplete interval,
to later be filled with a var when
the mode is instantiated.

## PlotMode._init_mode#assign:cls._was_initialized {lead}
To prevent people from using modes
without these required fields set up.

## PlotMode._find_i_vars#decorator:staticmethod {lead}
\# Initializer Helper Methods

## PlotMode._find_i_vars#for:i in intervals {lead}
First, collect i_vars in the
order they are given in any
intervals.

## PlotMode._find_i_vars#for:f in functions {lead}
Then, find any remaining
i_vars in given functions
(aka d_vars)

## PlotMode.i_vars {lead}
copy default i_vars

## PlotMode._fill_i_vars#for:i in range(len(i_vars)) {lead}
replace with given i_vars

## PlotMode._fill_intervals#assign:self.intervals {lead}
copy default intervals

## PlotMode._fill_intervals#assign:v_used {lead}
track i_vars used so far

## PlotMode._fill_intervals#for:i in range(len(intervals)) {lead}
fill copy of default
intervals with given info

## PlotMode._fill_intervals#for:i in range(len(self.intervals)) {lead}
Find any orphan intervals and
assign them i_vars

## var_count_error {doc}

    Used to format an error message which differs
    slightly in 4 places.
    
