---
style: plain
---

## StochasticPSpace {doc}

    Represents probability space of stochastic processes
    and their random variables. Contains mechanics to do
    computations for queries of stochastic processes.

    Explanation
    ===========

    Initialized by symbol, the specific process and
    distribution(optional) if the random indexed symbols
    of the process follows any specific distribution, like,
    in Bernoulli Process, each random indexed symbol follows
    Bernoulli distribution. For processes with memory, this
    parameter should not be passed.
    

## StochasticPSpace.process {doc}

        The associated stochastic process.
        

## StochasticPSpace.probability {doc}

        Transfers the task of handling queries to the specific stochastic
        process because every process has their own logic of handling such
        queries.
        

## StochasticPSpace.compute_expectation {doc}

        Transfers the task of handling queries to the specific stochastic
        process because every process has their own logic of handling such
        queries.
        
