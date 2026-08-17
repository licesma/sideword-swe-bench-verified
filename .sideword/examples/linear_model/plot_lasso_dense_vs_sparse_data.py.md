---
style: plain
---

## <module> {doc}

==============================
Lasso on dense and sparse data
==============================

We show that linear_model.Lasso provides the same results for dense and sparse
data and that in the case of sparse data the speed is improved.



## <module>#assign:X, y {lead}
Comparing the two Lasso implementations on Dense data
-----------------------------------------------------

We create a linear regression problem that is suitable for the Lasso,
that is to say, with more features than samples. We then store the data
matrix in both dense (the usual) and sparse format, and train a Lasso on
each. We compute the runtime of both and check that they learned the
same model by computing the Euclidean norm of the difference between the
coefficients they learned. Because the data is dense, we expect better
runtime with a dense data format.

## X_sp {lead}
create a copy of X in sparse format

## coeff_diff {lead}
compare the regression coefficients

## Xs {lead~1}


## Xs {lead~2}
Comparing the two Lasso implementations on Sparse data
------------------------------------------------------

We make the previous problem sparse by replacing all small values with 0
and run the same comparisons as above. Because the data is now sparse, we
expect the implementation that uses the sparse data format to be faster.

## Xs {lead~3}
make a copy of the previous data

## <module>#assign:Xs[Xs < 2.5] {lead}
make Xs sparse by replacing the values lower than 2.5 with 0s

## Xs_sp {lead}
create a copy of Xs in sparse format

## <module>#call:print~4 {lead}
compute the proportion of non-zero coefficient in the data matrix

## <module>#assign:coeff_diff~2 {lead}
compare the regression coefficients
