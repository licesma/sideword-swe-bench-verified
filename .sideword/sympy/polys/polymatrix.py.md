---
style: plain
---

## MutablePolyDenseMatrix._sympify {lead}
we don't want to sympify the elements of PolyMatrix

## MutablePolyDenseMatrix.__init__#if:all(isinstance(p, Poly) for p in self._mat) and self._mat {lead}
kwargs are consumed by __new__, so need to be allowed here.
if any non-Poly element is given as input then
'ring' defaults 'EX'

## MutablePolyDenseMatrix._eval_matrix_mul#if:self.cols != 0 and other.rows != 0/for:i in range(len(new_mat))/assign:new_mat[i] {lead}
'Add' shouldn't be used here
