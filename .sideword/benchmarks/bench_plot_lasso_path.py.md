---
style: plain
---

## <module> {doc}
Benchmarks of Lasso regularization path computation using Lars and CD

The input data is mostly low rank but is a fat infinite tail.


## compute_bench#for:n_samples in samples_range/for:n_features in features_range/assign:dataset_kwargs/key:bias {lead}
'effective_rank': None,

## compute_bench#for:n_samples in samples_range/for:n_features in features_range/assign:G/arg:X.T {trail}
precomputed Gram matrix

## <module>#if:__name__ == '__main__'/import:mpl_toolkits.mplot3d/item:axes3d {trail}
register the 3d projection

## <module>#if:__name__ == '__main__'/for:c, (label, timings) in zip('bcry', sorted(results.items()))/call:ax.plot_surface {lead}
plot the actual surface

## <module>#if:__name__ == '__main__'/for:c, (label, timings) in zip('bcry', sorted(results.items()))/call:ax.set_xlabel {lead}
dummy point plot to stick the legend to since surface plot do not
support legends (yet?)
ax.plot([1], [1], [1], color=c, label=label)

## <module>#if:__name__ == '__main__'/for:c, (label, timings) in zip('bcry', sorted(results.items()))/assign:i {lead}
ax.legend()
