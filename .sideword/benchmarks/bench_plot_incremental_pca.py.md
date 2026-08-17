---
style: plain
---

## <module> {doc}

========================
IncrementalPCA benchmark
========================

Benchmarks for IncrementalPCA



## fixed_batch_size_comparison#assign:all_times {lead}
Compare runtimes and error for fixed batch size

## variable_batch_size_comparison#for:n_components in [i.astype(int) for i in np.linspace(data.shape[1] // 10, data.shape[1], num=4)]/call:all_times['pca'].extend {lead}
Create flat baselines to compare the variation over batch size

## variable_batch_size_comparison#for:n_components in [i.astype(int) for i in np.linspace(data.shape[1] // 10, data.shape[1], num=4)]/call:plot_batch_errors {lead}
RandomizedPCA error is always worse (approx 100x) than other PCA
tests

## X {lead}
limit dataset to 5000 people (don't care who they are!)
