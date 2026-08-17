---
style: numpy
---

## <module> {doc}
Algorithms to support fitting routines in seaborn plotting functions.

## bootstrap {doc}
Resample one or more arrays with replacement and store aggregate values.

    Positional arguments are a sequence of arrays to bootstrap along the first
    axis and pass to a summary function.

    Keyword arguments:
        n_boot : int, default=10000
            Number of iterations
        axis : int, default=None
            Will pass axis to ``func`` as a keyword argument.
        units : array, default=None
            Array of sampling unit IDs. When used the bootstrap resamples units
            and then observations within units instead of individual
            datapoints.
        func : string or callable, default="mean"
            Function to call on the args that are passed in. If string, uses as
            name of function in the numpy namespace. If nans are present in the
            data, will try to use nan-aware version of named function.
        seed : Generator | SeedSequence | RandomState | int | None
            Seed for the random number generator; useful if you want
            reproducible resamples.

    Returns
    -------
    boot_dist: array
        array of bootstrapped statistic values

    

## bootstrap#if:len(np.unique(list(map(len, args)))) > 1 {lead}
Ensure list of arrays are same length

## bootstrap#assign:n_boot {lead}
Default keyword arguments

## bootstrap#assign:rng {lead}
Initialize the resampler

## bootstrap#assign:args {lead}
Coerce to arrays

## bootstrap#if:isinstance(func, str)/assign:f {lead}
Allow named numpy functions

## bootstrap#if:isinstance(func, str)/assign:missing_data {lead}
Try to use nan-aware version of function if necessary

## bootstrap#try {lead}
Handle numpy changes

## bootstrap#if:units is not None~2 {lead}
Do the bootstrap

## bootstrap#for:i in range(int(n_boot))/assign:resampler/arg:0 {trail}
intp is indexing dtype

## _structured_bootstrap {doc}
Resample units instead of datapoints.

## _handle_random_seed {doc}
Given a seed in one of many formats, return a random number generator.

    Generalizes across the numpy 1.17 changes, preferring newer functionality.

    

## _handle_random_seed#if:isinstance(seed, np.random.RandomState)/else/try/assign:rng {lead}
General interface for seeding on numpy >= 1.17

## _handle_random_seed#if:isinstance(seed, np.random.RandomState)/else/try/except:AttributeError/if:isinstance(seed, (numbers.Integral, np.integer)) {lead}
We are on numpy < 1.17, handle options ourselves
