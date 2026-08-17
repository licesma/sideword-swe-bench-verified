---
style: plain
---

## <module> {doc}

Benchmarks for sampling without replacement of integer.



## compute_time#assign:mu_second {trail}
number of microseconds in a second

## bench_sample#assign:t_start {lead}
start time

## bench_sample#assign:time {lead}
stop time

## op {lead}
\##########################################################################
Option parser
\##########################################################################

## <module>#if:__name__ == "__main__"/assign:(opts, args) {lead}
op.add_option("--random-seed",
              dest="random_seed", default=13, type=int,
              help="Seed used by the random number generators.")

## sampling_algorithm {lead}
\##########################################################################
List sampling algorithm
\##########################################################################
We assume that sampling algorithm has the following signature:
  sample(n_population, n_sample)


## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["python-core-sample"] {lead}
\##########################################################################
Set Python core input

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["custom-auto"] {lead~1}
\##########################################################################

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["custom-auto"] {lead~2}
Set custom automatic method selection

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["custom-tracking-selection"] {lead}
\##########################################################################
Set custom tracking based method

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["custom-reservoir-sampling"] {lead}
\##########################################################################
Set custom reservoir based method

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["custom-pool"] {lead}
\##########################################################################
Set custom reservoir based method

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm["numpy-permutation"] {lead}
\##########################################################################
Numpy permutation based

## <module>#if:__name__ == "__main__"/assign:sampling_algorithm~2 {lead}
\##########################################################################
Remove unspecified algorithm

## time {lead}
\##########################################################################
Perform benchmark
\##########################################################################

## <module>#if:__name__ == "__main__"/call:print~5 {lead}
Print results
\##########################################################################

## <module>#if:__name__ == "__main__"/assign:handles, labels {lead}
Sort legend labels
