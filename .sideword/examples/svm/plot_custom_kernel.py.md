---
style: plain
---

## <module> {doc}

======================
SVM with custom kernel
======================

Simple usage of Support Vector Machines to classify a sample. It will
plot the decision surface and the support vectors.



## iris {lead}
import some data to play with

## X#item:: {trail}
we only take the first two features. We could

## X#item:: {post}
avoid this ugly slicing by using a two-dim dataset

## my_kernel {doc}

    We create a custom kernel:

                 (2  0)
    k(X, Y) = X  (    ) Y.T
                 (0  1)
    

## h {trail}
step size in the mesh

## clf {lead}
we create an instance of SVM and fit out data.

## <module>#assign:x_min, x_max {lead}
Plot the decision boundary. For that, we will assign a color to each
point in the mesh [x_min, x_max]x[y_min, y_max].

## <module>#assign:Z~2 {lead}
Put the result into a color plot

## <module>#call:plt.scatter {lead}
Plot also the training points
