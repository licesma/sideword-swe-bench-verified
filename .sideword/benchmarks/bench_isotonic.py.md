---
style: plain
---

## <module> {doc}

Benchmarks of isotonic regression performance.

We generate a synthetic dataset of size 10^n, for n in [min, max], and
examine the time taken to run isotonic regression over the dataset.

The timings are then output to stdout, or visualized on a log-log scale
with matplotlib.

This allows the scaling of the algorithm with the problem size to be
visualized and understood.


## generate_pathological_dataset#return {lead}
Triggers O(n^2) complexity on the original implementation.

## bench_isotonic_regression {doc}

    Runs a single iteration of isotonic regression on the input data,
    and reports the total time taken (in seconds).
    

## <module>#if:__name__ == '__main__'/for:exponent in range(args.log_min_problem_size, args.log_max_problem_size)/if:not args.show_plot {lead}
If we're not plotting, dump the timing to stdout
