---
style: plain
---

## <module>#try {lead}
it is sufficient to import "pyglet" here once

## PygletPlot.__init__#import:. {lead}
Register the plot modes

## PygletPlot.show {lead}
\# Window Interfaces

## PygletPlot.show {doc}

        Creates and displays a plot window, or activates it
        (gives it focus) if it has already been created.
        

## PygletPlot.show#if:self._window and not self._window.has_exit/else/assign:self._window {lead}
if hasattr(self, '_doctest_depends_on'):
   self._win_args['runfromdoctester'] = True

## PygletPlot.close {doc}

        Closes the plot window.
        

## PygletPlot.saveimage {doc}

        Saves a screen capture of the plot window to an
        image file.

        If outfile is given, it can either be a path
        or a file object. Otherwise a png image will
        be saved to the current working directory.
        If the format is omitted, it is determined from
        the filename extension.
        

## PygletPlot.clear {lead}
\# Function List Interfaces

## PygletPlot.clear {doc}

        Clears the function list of this plot.
        

## PygletPlot.__getitem__ {doc}

        Returns the function at position i in the
        function list.
        

## PygletPlot.__setitem__ {doc}

        Parses and adds a PlotMode to the function
        list.
        

## PygletPlot.__setitem__#if:isinstance(args, PlotObject)/else/if:len(args) == 0/return {trail}
no arguments given

## PygletPlot.__delitem__ {doc}

        Removes the function in the function list at
        position i.
        

## PygletPlot.firstavailableindex {doc}

        Returns the first unused index in the function list.
        

## PygletPlot.append {doc}

        Parses and adds a PlotMode to the function
        list at the first available index.
        

## PygletPlot.__len__ {doc}

        Returns the number of functions in the function list.
        

## PygletPlot.__iter__ {doc}

        Allows iteration of the function list.
        

## PygletPlot.__str__ {doc}

        Returns a string containing a new-line separated
        list of the functions in the function list.
        
