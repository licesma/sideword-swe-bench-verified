---
style: plain
---

## <module> {doc}

=========================================================
SVM Margins Example
=========================================================
The plots below illustrate the effect the parameter `C` has
on the separation line. A large value of `C` basically tells
our model that we do not have that much faith in our data's
distribution, and will only consider points close to line
of separation.

A small value of `C` includes more/all the observations, allowing
the margins to be calculated using all the data in the area.



## <module>#import:numpy {lead}
Code source: Gaël Varoquaux
Modified for documentation by Jaques Grobler
License: BSD 3 clause

## <module>#call:np.random.seed {lead}
we create 40 separable points

## fignum {lead}
figure number

## <module>#for:name, penalty in (("unreg", 1), ("reg", 0.05)) {lead}
fit the model

## w {lead}
get the separating hyperplane

## margin {lead}
plot the parallels to the separating hyperplane that pass through the
support vectors (margin away from hyperplane in direction
perpendicular to hyperplane). This is sqrt(1+a^2) away vertically in
2-d.

## <module>#for:name, penalty in (("unreg", 1), ("reg", 0.05))/call:plt.figure {lead}
plot the line, the points, and the nearest vectors to the plane

## <module>#for:name, penalty in (("unreg", 1), ("reg", 0.05))/call:plt.contourf {lead}
Put the result into a contour plot
