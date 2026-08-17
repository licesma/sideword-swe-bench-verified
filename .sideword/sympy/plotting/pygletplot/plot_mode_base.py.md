---
style: plain
---

## PlotModeBase {doc~1}

    Intended parent class for plotting
    modes. Provides base functionality
    in conjunction with its parent,
    PlotMode.
    

## PlotModeBase#expr:""" The following attributes are meant to be set at the class level, and serve as parameters to the plot mode registry (in PlotMode). See plot_modes.py for concrete examples. """ {lead}
\#
\# Class-Level Attributes
\#

## PlotModeBase {doc~2}

    The following attributes are meant
    to be set at the class level, and serve
    as parameters to the plot mode registry
    (in PlotMode). See plot_modes.py for
    concrete examples.
    

## PlotModeBase {doc~3}

    i_vars
        'x' for Cartesian2D
        'xy' for Cartesian3D
        etc.

    d_vars
        'y' for Cartesian2D
        'r' for Polar
        etc.
    

## PlotModeBase._get_evaluator {lead~1}
\#
\# Instance-Level Attributes
\#

## PlotModeBase._get_evaluator {lead~2}
\# 'Abstract' member functions

## PlotModeBase.__init__ {lead}
\# Base member functions

## PlotModeBase.push_wireframe {doc}

        Push a function which performs gl commands
        used to build a display list. (The list is
        built outside of the function)
        

## PlotModeBase.push_wireframe#if:len(self._draw_wireframe) > self._max_render_stack_size/del:self._draw_wireframe[1] {trail}
leave marker element

## PlotModeBase.push_solid {doc}

        Push a function which performs gl commands
        used to build a display list. (The list is
        built outside of the function)
        

## PlotModeBase.push_solid#if:len(self._draw_solid) > self._max_render_stack_size/del:self._draw_solid[1] {trail}
leave marker element

## PlotModeBase._render_stack_top#if:top == -1/return {trail}
nothing to display

## PlotModeBase._render_stack_top#if:top == -1/elif:callable(top)/return {trail}
display newly added list

## PlotModeBase._render_stack_top#if:top == -1/elif:len(top) == 2/if:pgl.GL_TRUE == pgl.glIsList(top[0])/return {trail}
display stored list

## PlotModeBase._render_stack_top#if:top == -1/elif:len(top) == 2/return {trail}
display regenerated list

## PlotModeBase.draw#if:style & 2 {lead}
Draw solid component if style includes solid

## PlotModeBase.draw#if:style & 1 {lead}
Draw wireframe component if style includes wireframe

## PlotModeBase._calculate_cverts#while:self._calculating_cverts.isSet()/call:sleep/arg:0 {trail}
wait for previous calculation

## PlotModeBase._get_style {lead}
\# Property handlers

## PlotModeBase.__str__ {lead}
\# String representations
