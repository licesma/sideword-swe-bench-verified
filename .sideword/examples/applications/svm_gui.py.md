---
style: plain
---

## <module> {doc}

==========
Libsvm GUI
==========

A simple graphical frontend for Libsvm mainly intended for didactic
purposes. You can create data points by point and click and visualize
the decision region induced by different kernels and parameter settings.

To create positive examples click the left mouse button; to create
negative examples click the right button.

If all examples are from the same class, it uses a one-class SVM.



## <module>#import:matplotlib {lead}
Author: Peter Prettenhoer <peter.prettenhofer@gmail.com>

License: BSD 3 clause

## <module>#try/except:ImportError/import:matplotlib.backends.backend_tkagg {lead}
NavigationToolbar2TkAgg was deprecated in matplotlib 2.2

## Model {doc}
The Model which hold the data. It implements the
    observable in the observer pattern and notifies the
    registered observers on change event.
    

## Model.changed {doc}
Notify the observers.

## Model.add_observer {doc}
Register an observer.

## Controller.fitted {lead}
Whether or not a model has been fitted

## Controller.add_example#call:self.refit {lead}
update decision surface if already fitted.

## Controller.refit {doc}
Refit the model if already fitted.

## View {doc}
Test docstring.

## View.__init__#try/except:AttributeError/call:canvas.show {lead}
support for matplotlib (1.*)

## View.remove_surface {doc}
Remove old decision surface.

## View.plot_support_vectors {doc}
Plot the support vectors by placing circles over the
        corresponding data points and adds the circle collection
        to the contours list.
