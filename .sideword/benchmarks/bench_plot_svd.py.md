---
style: plain
---

## <module> {doc}
Benchmarks of Singular Value Decomposition (Exact and Approximate)

The data is mostly low rank but is a fat infinite tail.


## <module>#if:__name__ == '__main__'/import:mpl_toolkits.mplot3d/item:axes3d {trail}
register the 3d projection

## <module>#if:__name__ == '__main__'/for:c, (label, timings) in zip('rbg', sorted(six.iteritems(results)))/call:ax.plot_surface {lead}
plot the actual surface

## <module>#if:__name__ == '__main__'/for:c, (label, timings) in zip('rbg', sorted(six.iteritems(results)))/call:ax.plot {lead}
dummy point plot to stick the legend to since surface plot do not
support legends (yet?)
