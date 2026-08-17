---
style: plain
---

## <module> {doc}
Author: Arthur Mensch, Nelle Varoquaux

Benchmarks of sklearn SAGA vs lightning SAGA vs Liblinear. Shows the gain
in using multinomial logistic regression in term of learning time.


## fit_single#for:this_max_iter in range(1, max_iter + 1, 2)/call:X_train.max {lead}
Makes cpu cache even for all fit calls

## fit_single#for:this_max_iter in range(1, max_iter + 1, 2)/for:(X, y) in [(X_train, y_train), (X_test, y_test)]/try/except:NotImplementedError/assign:y_pred {lead}
Lightning predict_proba is not implemented for n_classes > 2
