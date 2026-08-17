from __future__ import division, print_function

from types import FunctionType

from mpmath.libmp.libmpf import prec_to_dps

from sympy.core.add import Add
from sympy.core.basic import Basic
from sympy.core.compatibility import (
    Callable, NotIterable, as_int, default_sort_key, is_sequence, range,
    reduce, string_types)
from sympy.core.decorators import deprecated
from sympy.core.expr import Expr
from sympy.core.function import expand_mul
from sympy.core.numbers import Float, Integer, mod_inverse
from sympy.core.power import Pow
from sympy.core.singleton import S
from sympy.core.symbol import Dummy, Symbol, _uniquely_named_symbol, symbols
from sympy.core.sympify import sympify
from sympy.functions import exp, factorial
from sympy.functions.elementary.miscellaneous import Max, Min, sqrt
from sympy.polys import PurePoly, cancel, roots
from sympy.printing import sstr
from sympy.simplify import nsimplify
from sympy.simplify import simplify as _simplify
from sympy.utilities.exceptions import SymPyDeprecationWarning
from sympy.utilities.iterables import flatten, numbered_symbols
from sympy.utilities.misc import filldedent

from .common import (
    MatrixCommon, MatrixError, NonSquareMatrixError, ShapeError)


def _iszero(x):
    return getattr(x, 'is_zero', None)


def _is_zero_after_expand_mul(x):
    return expand_mul(x) == 0


class DeferredVector(Symbol, NotIterable):
    """A vector whose components are deferred (e.g. for use with lambdify)

    Examples
    ========

    >>> from sympy import DeferredVector, lambdify
    >>> X = DeferredVector( 'X' )
    >>> X
    X
    >>> expr = (X[0] + 2, X[2] + 3)
    >>> func = lambdify( X, expr)
    >>> func( [1, 2, 3] )
    (3, 6)
    """

    def __getitem__(self, i):
        if i == -0:
            i = 0
        if i < 0:
            raise IndexError('DeferredVector index out of range')
        component_name = '%s[%d]' % (self.name, i)
        return Symbol(component_name)

    def __str__(self):
        return sstr(self)

    def __repr__(self):
        return "DeferredVector('%s')" % self.name


class MatrixDeterminant(MatrixCommon):

    def _eval_berkowitz_toeplitz_matrix(self):

        if self.rows == 0 and self.cols == 0:
            return self._new(1,1, [S.One])


        a, R = self[0,0],   self[0, 1:]
        C, A = self[1:, 0], self[1:,1:]


        diags = [C]
        for i in range(self.rows - 2):
            diags.append(A * diags[i])
        diags = [(-R*d)[0, 0] for d in diags]
        diags = [S.One, -a] + diags

        def entry(i,j):
            if j > i:
                return S.Zero
            return diags[i - j]

        toeplitz = self._new(self.cols + 1, self.rows, entry)
        return (A, toeplitz)

    def _eval_berkowitz_vector(self):

        if self.rows == 0 and self.cols == 0:
            return self._new(1, 1, [S.One])
        elif self.rows == 1 and self.cols == 1:
            return self._new(2, 1, [S.One, -self[0,0]])

        submat, toeplitz = self._eval_berkowitz_toeplitz_matrix()
        return toeplitz * submat._eval_berkowitz_vector()

    def _eval_det_bareiss(self, iszerofunc=_is_zero_after_expand_mul):

        def bareiss(mat, cumm=1):
            if mat.rows == 0:
                return S.One
            elif mat.rows == 1:
                return mat[0, 0]

            pivot_pos, pivot_val, _, _ = _find_reasonable_pivot(mat[:, 0],
                                         iszerofunc=iszerofunc)
            if pivot_pos is None:
                return S.Zero

            sign = (-1) ** (pivot_pos % 2)

            rows = list(i for i in range(mat.rows) if i != pivot_pos)
            cols = list(range(mat.cols))
            tmp_mat = mat.extract(rows, cols)

            def entry(i, j):
                ret = (pivot_val*tmp_mat[i, j + 1] - mat[pivot_pos, j + 1]*tmp_mat[i, 0]) / cumm
                if not ret.is_Atom:
                    return cancel(ret)
                return ret

            return sign*bareiss(self._new(mat.rows - 1, mat.cols - 1, entry), pivot_val)

        return cancel(bareiss(self))

    def _eval_det_berkowitz(self):
        berk_vector = self._eval_berkowitz_vector()
        return (-1)**(len(berk_vector) - 1) * berk_vector[-1]

    def _eval_det_lu(self, iszerofunc=_iszero, simpfunc=None):

        if self.rows == 0:
            return S.One

        lu, row_swaps = self.LUdecomposition_Simple(iszerofunc=iszerofunc, simpfunc=None)

        if iszerofunc(lu[lu.rows-1, lu.rows-1]):
            return S.Zero

        det = -S.One if len(row_swaps)%2 else S.One

        for k in range(lu.rows):
            det *= lu[k, k]

        return det

    def _eval_determinant(self):
        return self.det()

    def adjugate(self, method="berkowitz"):
        return self.cofactor_matrix(method).transpose()

    def charpoly(self, x='lambda', simplify=_simplify):
        """Computes characteristic polynomial det(x*I - self) where I is
        the identity matrix.

        A PurePoly is returned, so using different variables for ``x`` does
        not affect the comparison or the polynomials:

        Examples
        ========

        >>> from sympy import Matrix
        >>> from sympy.abc import x, y
        >>> A = Matrix([[1, 3], [2, 0]])
        >>> A.charpoly(x) == A.charpoly(y)
        True

        Specifying ``x`` is optional; a symbol named ``lambda`` is used by
        default (which looks good when pretty-printed in unicode):

        >>> A.charpoly().as_expr()
        lambda**2 - lambda - 6

        And if ``x`` clashes with an existing symbol, underscores will
        be preppended to the name to make it unique:

        >>> A = Matrix([[1, 2], [x, 0]])
        >>> A.charpoly(x).as_expr()
        _x**2 - _x - 2*x

        Whether you pass a symbol or not, the generator can be obtained
        with the gen attribute since it may not be the same as the symbol
        that was passed:

        >>> A.charpoly(x).gen
        _x
        >>> A.charpoly(x).gen == x
        False

        Notes
        =====

        The Samuelson-Berkowitz algorithm is used to compute
        the characteristic polynomial efficiently and without any
        division operations.  Thus the characteristic polynomial over any
        commutative ring without zero divisors can be computed.

        See Also
        ========

        det
        """

        if not self.is_square:
            raise NonSquareMatrixError()

        berk_vector = self._eval_berkowitz_vector()
        x = _uniquely_named_symbol(x, berk_vector)
        return PurePoly([simplify(a) for a in berk_vector], x)

    def cofactor(self, i, j, method="berkowitz"):

        if not self.is_square or self.rows < 1:
            raise NonSquareMatrixError()

        return (-1)**((i + j) % 2) * self.minor(i, j, method)

    def cofactor_matrix(self, method="berkowitz"):

        if not self.is_square or self.rows < 1:
            raise NonSquareMatrixError()

        return self._new(self.rows, self.cols,
                         lambda i, j: self.cofactor(i, j, method))

    def det(self, method="bareiss", iszerofunc=None):

        method = method.lower()
        if method == "bareis":
            method = "bareiss"
        if method == "det_lu":
            method = "lu"
        if method not in ("bareiss", "berkowitz", "lu"):
            raise ValueError("Determinant method '%s' unrecognized" % method)

        if iszerofunc is None:
            if method == "bareiss":
                iszerofunc = _is_zero_after_expand_mul
            elif method == "lu":
                iszerofunc = _iszero
        elif not isinstance(iszerofunc, FunctionType):
            raise ValueError("Zero testing method '%s' unrecognized" % iszerofunc)

        if not self.is_square:
            raise NonSquareMatrixError()

        n = self.rows
        if n == 0:
            return S.One
        elif n == 1:
            return self[0,0]
        elif n == 2:
            return self[0, 0] * self[1, 1] - self[0, 1] * self[1, 0]
        elif n == 3:
            return  (self[0, 0] * self[1, 1] * self[2, 2]
                   + self[0, 1] * self[1, 2] * self[2, 0]
                   + self[0, 2] * self[1, 0] * self[2, 1]
                   - self[0, 2] * self[1, 1] * self[2, 0]
                   - self[0, 0] * self[1, 2] * self[2, 1]
                   - self[0, 1] * self[1, 0] * self[2, 2])

        if method == "bareiss":
            return self._eval_det_bareiss(iszerofunc=iszerofunc)
        elif method == "berkowitz":
            return self._eval_det_berkowitz()
        elif method == "lu":
            return self._eval_det_lu(iszerofunc=iszerofunc)

    def minor(self, i, j, method="berkowitz"):

        if not self.is_square or self.rows < 1:
            raise NonSquareMatrixError()

        return self.minor_submatrix(i, j).det(method=method)

    def minor_submatrix(self, i, j):

        if i < 0:
            i += self.rows
        if j < 0:
            j += self.cols

        if not 0 <= i < self.rows or not 0 <= j < self.cols:
            raise ValueError("`i` and `j` must satisfy 0 <= i < ``self.rows`` "
                             "(%d)" % self.rows + "and 0 <= j < ``self.cols`` (%d)." % self.cols)

        rows = [a for a in range(self.rows) if a != i]
        cols = [a for a in range(self.cols) if a != j]
        return self.extract(rows, cols)


class MatrixReductions(MatrixDeterminant):

    def _eval_col_op_swap(self, col1, col2):
        def entry(i, j):
            if j == col1:
                return self[i, col2]
            elif j == col2:
                return self[i, col1]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_col_op_multiply_col_by_const(self, col, k):
        def entry(i, j):
            if j == col:
                return k * self[i, j]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_col_op_add_multiple_to_other_col(self, col, k, col2):
        def entry(i, j):
            if j == col:
                return self[i, j] + k * self[i, col2]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_row_op_swap(self, row1, row2):
        def entry(i, j):
            if i == row1:
                return self[row2, j]
            elif i == row2:
                return self[row1, j]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_row_op_multiply_row_by_const(self, row, k):
        def entry(i, j):
            if i == row:
                return k * self[i, j]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_row_op_add_multiple_to_other_row(self, row, k, row2):
        def entry(i, j):
            if i == row:
                return self[i, j] + k * self[row2, j]
            return self[i, j]
        return self._new(self.rows, self.cols, entry)

    def _eval_echelon_form(self, iszerofunc, simpfunc):
        reduced, pivot_cols, swaps = self._row_reduce(iszerofunc, simpfunc,
                                                      normalize_last=True,
                                                      normalize=False,
                                                      zero_above=False)
        return reduced, pivot_cols, swaps

    def _eval_is_echelon(self, iszerofunc):
        if self.rows <= 0 or self.cols <= 0:
            return True
        zeros_below = all(iszerofunc(t) for t in self[1:, 0])
        if iszerofunc(self[0, 0]):
            return zeros_below and self[:, 1:]._eval_is_echelon(iszerofunc)
        return zeros_below and self[1:, 1:]._eval_is_echelon(iszerofunc)

    def _eval_rref(self, iszerofunc, simpfunc, normalize_last=True):
        reduced, pivot_cols, swaps = self._row_reduce(iszerofunc, simpfunc,
                                                      normalize_last, normalize=True,
                                                      zero_above=True)
        return reduced, pivot_cols

    def _normalize_op_args(self, op, col, k, col1, col2, error_str="col"):
        if op not in ["n->kn", "n<->m", "n->n+km"]:
            raise ValueError("Unknown {} operation '{}'. Valid col operations "
                             "are 'n->kn', 'n<->m', 'n->n+km'".format(error_str, op))

        if op == "n->kn":
            col = col if col is not None else col1
            if col is None or k is None:
                raise ValueError("For a {0} operation 'n->kn' you must provide the "
                                 "kwargs `{0}` and `k`".format(error_str))
            if not 0 <= col <= self.cols:
                raise ValueError("This matrix doesn't have a {} '{}'".format(error_str, col))

        if op == "n<->m":
            cols = set((col, k, col1, col2)).difference([None])
            if len(cols) > 2:
                cols = set((col, col1, col2)).difference([None])
            if len(cols) != 2:
                raise ValueError("For a {0} operation 'n<->m' you must provide the "
                                 "kwargs `{0}1` and `{0}2`".format(error_str))
            col1, col2 = cols
            if not 0 <= col1 <= self.cols:
                raise ValueError("This matrix doesn't have a {} '{}'".format(error_str, col1))
            if not 0 <= col2 <= self.cols:
                raise ValueError("This matrix doesn't have a {} '{}'".format(error_str, col2))

        if op == "n->n+km":
            col = col1 if col is None else col
            col2 = col1 if col2 is None else col2
            if col is None or col2 is None or k is None:
                raise ValueError("For a {0} operation 'n->n+km' you must provide the "
                                 "kwargs `{0}`, `k`, and `{0}2`".format(error_str))
            if col == col2:
                raise ValueError("For a {0} operation 'n->n+km' `{0}` and `{0}2` must "
                                 "be different.".format(error_str))
            if not 0 <= col <= self.cols:
                raise ValueError("This matrix doesn't have a {} '{}'".format(error_str, col))
            if not 0 <= col2 <= self.cols:
                raise ValueError("This matrix doesn't have a {} '{}'".format(error_str, col2))

        return op, col, k, col1, col2

    def _permute_complexity_right(self, iszerofunc):

        def complexity(i):
            return sum(1 if iszerofunc(e) is None else 0 for e in self[:, i])
        complex = [(complexity(i), i) for i in range(self.cols)]
        perm = [j for (i, j) in sorted(complex)]

        return (self.permute(perm, orientation='cols'), perm)

    def _row_reduce(self, iszerofunc, simpfunc, normalize_last=True,
                    normalize=True, zero_above=True):
        rows, cols = self.rows, self.cols
        mat = list(self)
        def get_col(i):
            return mat[i::cols]

        def row_swap(i, j):
            mat[i*cols:(i + 1)*cols], mat[j*cols:(j + 1)*cols] = \
                mat[j*cols:(j + 1)*cols], mat[i*cols:(i + 1)*cols]

        def cross_cancel(a, i, b, j):
            q = (j - i)*cols
            for p in range(i*cols, (i + 1)*cols):
                mat[p] = a*mat[p] - b*mat[p + q]

        piv_row, piv_col = 0, 0
        pivot_cols = []
        swaps = []
        while piv_col < cols and piv_row < rows:
            pivot_offset, pivot_val, \
            assumed_nonzero, newly_determined = _find_reasonable_pivot(
                get_col(piv_col)[piv_row:], iszerofunc, simpfunc)

            for (offset, val) in newly_determined:
                offset += piv_row
                mat[offset*cols + piv_col] = val

            if pivot_offset is None:
                piv_col += 1
                continue

            pivot_cols.append(piv_col)
            if pivot_offset != 0:
                row_swap(piv_row, pivot_offset + piv_row)
                swaps.append((piv_row, pivot_offset + piv_row))

            if normalize_last is False:
                i, j = piv_row, piv_col
                mat[i*cols + j] = S.One
                for p in range(i*cols + j + 1, (i + 1)*cols):
                    mat[p] = mat[p] / pivot_val
                pivot_val = S.One

            for row in range(rows):
                if row == piv_row:
                    continue
                if zero_above is False and row < piv_row:
                    continue
                val = mat[row*cols + piv_col]
                if iszerofunc(val):
                    continue

                cross_cancel(pivot_val, row, val, piv_row)
            piv_row += 1

        if normalize_last is True and normalize is True:
            for piv_i, piv_j in enumerate(pivot_cols):
                pivot_val = mat[piv_i*cols + piv_j]
                mat[piv_i*cols + piv_j] = S.One
                for p in range(piv_i*cols + piv_j + 1, (piv_i + 1)*cols):
                    mat[p] = mat[p] / pivot_val

        return self._new(self.rows, self.cols, mat), tuple(pivot_cols), tuple(swaps)

    def echelon_form(self, iszerofunc=_iszero, simplify=False, with_pivots=False):
        simpfunc = simplify if isinstance(
            simplify, FunctionType) else _simplify

        mat, pivots, swaps = self._eval_echelon_form(iszerofunc, simpfunc)
        if with_pivots:
            return mat, pivots
        return mat

    def elementary_col_op(self, op="n->kn", col=None, k=None, col1=None, col2=None):

        op, col, k, col1, col2 = self._normalize_op_args(op, col, k, col1, col2, "col")

        if op == "n->kn":
            return self._eval_col_op_multiply_col_by_const(col, k)
        if op == "n<->m":
            return self._eval_col_op_swap(col1, col2)
        if op == "n->n+km":
            return self._eval_col_op_add_multiple_to_other_col(col, k, col2)

    def elementary_row_op(self, op="n->kn", row=None, k=None, row1=None, row2=None):

        op, row, k, row1, row2 = self._normalize_op_args(op, row, k, row1, row2, "row")

        if op == "n->kn":
            return self._eval_row_op_multiply_row_by_const(row, k)
        if op == "n<->m":
            return self._eval_row_op_swap(row1, row2)
        if op == "n->n+km":
            return self._eval_row_op_add_multiple_to_other_row(row, k, row2)

    @property
    def is_echelon(self, iszerofunc=_iszero):

        return self._eval_is_echelon(iszerofunc)

    def rank(self, iszerofunc=_iszero, simplify=False):
        """
        Returns the rank of a matrix

        >>> from sympy import Matrix
        >>> from sympy.abc import x
        >>> m = Matrix([[1, 2], [x, 1 - 1/x]])
        >>> m.rank()
        2
        >>> n = Matrix(3, 3, range(1, 10))
        >>> n.rank()
        2
        """
        simpfunc = simplify if isinstance(
            simplify, FunctionType) else _simplify

        if self.rows <= 0 or self.cols <= 0:
            return 0
        if self.rows <= 1 or self.cols <= 1:
            zeros = [iszerofunc(x) for x in self]
            if False in zeros:
                return 1
        if self.rows == 2 and self.cols == 2:
            zeros = [iszerofunc(x) for x in self]
            if not False in zeros and not None in zeros:
                return 0
            det = self.det()
            if iszerofunc(det) and False in zeros:
                return 1
            if iszerofunc(det) is False:
                return 2

        mat, _ = self._permute_complexity_right(iszerofunc=iszerofunc)
        echelon_form, pivots, swaps = mat._eval_echelon_form(iszerofunc=iszerofunc, simpfunc=simpfunc)
        return len(pivots)

    def rref(self, iszerofunc=_iszero, simplify=False, pivots=True, normalize_last=True):
        """Return reduced row-echelon form of matrix and indices of pivot vars.

        Parameters
        ==========

        iszerofunc : Function
            A function used for detecting whether an element can
            act as a pivot.  ``lambda x: x.is_zero`` is used by default.
        simplify : Function
            A function used to simplify elements when looking for a pivot.
            By default SymPy's ``simplify`` is used.
        pivots : True or False
            If ``True``, a tuple containing the row-reduced matrix and a tuple
            of pivot columns is returned.  If ``False`` just the row-reduced
            matrix is returned.
        normalize_last : True or False
            If ``True``, no pivots are normalized to `1` until after all
            entries above and below each pivot are zeroed.  This means the row
            reduction algorithm is fraction free until the very last step.
            If ``False``, the naive row reduction procedure is used where
            each pivot is normalized to be `1` before row operations are
            used to zero above and below the pivot.

        Notes
        =====

        The default value of ``normalize_last=True`` can provide significant
        speedup to row reduction, especially on matrices with symbols.  However,
        if you depend on the form row reduction algorithm leaves entries
        of the matrix, set ``noramlize_last=False``


        Examples
        ========

        >>> from sympy import Matrix
        >>> from sympy.abc import x
        >>> m = Matrix([[1, 2], [x, 1 - 1/x]])
        >>> m.rref()
        (Matrix([
        [1, 0],
        [0, 1]]), (0, 1))
        >>> rref_matrix, rref_pivots = m.rref()
        >>> rref_matrix
        Matrix([
        [1, 0],
        [0, 1]])
        >>> rref_pivots
        (0, 1)
        """
        simpfunc = simplify if isinstance(
            simplify, FunctionType) else _simplify

        ret, pivot_cols = self._eval_rref(iszerofunc=iszerofunc,
                                          simpfunc=simpfunc,
                                          normalize_last=normalize_last)
        if pivots:
            ret = (ret, pivot_cols)
        return ret


class MatrixSubspaces(MatrixReductions):

    def columnspace(self, simplify=False):
        """Returns a list of vectors (Matrix objects) that span columnspace of ``self``

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> m = Matrix(3, 3, [1, 3, 0, -2, -6, 0, 3, 9, 6])
        >>> m
        Matrix([
        [ 1,  3, 0],
        [-2, -6, 0],
        [ 3,  9, 6]])
        >>> m.columnspace()
        [Matrix([
        [ 1],
        [-2],
        [ 3]]), Matrix([
        [0],
        [0],
        [6]])]

        See Also
        ========

        nullspace
        rowspace
        """
        reduced, pivots = self.echelon_form(simplify=simplify, with_pivots=True)

        return [self.col(i) for i in pivots]

    def nullspace(self, simplify=False, iszerofunc=_iszero):
        """Returns list of vectors (Matrix objects) that span nullspace of ``self``

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> m = Matrix(3, 3, [1, 3, 0, -2, -6, 0, 3, 9, 6])
        >>> m
        Matrix([
        [ 1,  3, 0],
        [-2, -6, 0],
        [ 3,  9, 6]])
        >>> m.nullspace()
        [Matrix([
        [-3],
        [ 1],
        [ 0]])]

        See Also
        ========

        columnspace
        rowspace
        """

        reduced, pivots = self.rref(iszerofunc=iszerofunc, simplify=simplify)

        free_vars = [i for i in range(self.cols) if i not in pivots]

        basis = []
        for free_var in free_vars:
            vec = [S.Zero]*self.cols
            vec[free_var] = S.One
            for piv_row, piv_col in enumerate(pivots):
                vec[piv_col] -= reduced[piv_row, free_var]
            basis.append(vec)

        return [self._new(self.cols, 1, b) for b in basis]

    def rowspace(self, simplify=False):

        reduced, pivots = self.echelon_form(simplify=simplify, with_pivots=True)

        return [reduced.row(i) for i in range(len(pivots))]

    @classmethod
    def orthogonalize(cls, *vecs, **kwargs):
        normalize = kwargs.get('normalize', False)
        rankcheck = kwargs.get('rankcheck', False)

        def project(a, b):
            return b * (a.dot(b) / b.dot(b))

        def perp_to_subspace(vec, basis):
            components = [project(vec, b) for b in basis]
            if len(basis) == 0:
                return vec
            return vec - reduce(lambda a, b: a + b, components)

        ret = []
        vecs = list(vecs)
        while len(vecs) > 0 and vecs[0].is_zero:
            if rankcheck is False:
                del vecs[0]
            else:
                raise ValueError(
                    "GramSchmidt: vector set not linearly independent")

        for vec in vecs:
            perp = perp_to_subspace(vec, ret)
            if not perp.is_zero:
                ret.append(perp)
            elif rankcheck is True:
                raise ValueError(
                    "GramSchmidt: vector set not linearly independent")

        if normalize:
            ret = [vec / vec.norm() for vec in ret]

        return ret


class MatrixEigen(MatrixSubspaces):

    @property
    def _cache_is_diagonalizable(self):
        SymPyDeprecationWarning(
            feature='_cache_is_diagonalizable',
            deprecated_since_version="1.4",
            issue=15887
            ).warn()
        return None

    @property
    def _cache_eigenvects(self):
        SymPyDeprecationWarning(
            feature='_cache_eigenvects',
            deprecated_since_version="1.4",
            issue=15887
            ).warn()
        return None

    def diagonalize(self, reals_only=False, sort=False, normalize=False):
        """
        Return (P, D), where D is diagonal and

            D = P^-1 * M * P

        where M is current matrix.

        Parameters
        ==========

        reals_only : bool. Whether to throw an error if complex numbers are need
                     to diagonalize. (Default: False)
        sort : bool. Sort the eigenvalues along the diagonal. (Default: False)
        normalize : bool. If True, normalize the columns of P. (Default: False)

        Examples
        ========

        >>> from sympy import Matrix
        >>> m = Matrix(3, 3, [1, 2, 0, 0, 3, 0, 2, -4, 2])
        >>> m
        Matrix([
        [1,  2, 0],
        [0,  3, 0],
        [2, -4, 2]])
        >>> (P, D) = m.diagonalize()
        >>> D
        Matrix([
        [1, 0, 0],
        [0, 2, 0],
        [0, 0, 3]])
        >>> P
        Matrix([
        [-1, 0, -1],
        [ 0, 0, -1],
        [ 2, 1,  2]])
        >>> P.inv() * m * P
        Matrix([
        [1, 0, 0],
        [0, 2, 0],
        [0, 0, 3]])

        See Also
        ========

        is_diagonal
        is_diagonalizable
        """

        if not self.is_square:
            raise NonSquareMatrixError()

        if not self.is_diagonalizable(reals_only=reals_only):
            raise MatrixError("Matrix is not diagonalizable")

        eigenvecs = self.eigenvects(simplify=True)

        if sort:
            eigenvecs = sorted(eigenvecs, key=default_sort_key)

        p_cols, diag = [], []
        for val, mult, basis in eigenvecs:
            diag += [val] * mult
            p_cols += basis

        if normalize:
            p_cols = [v / v.norm() for v in p_cols]

        return self.hstack(*p_cols), self.diag(*diag)

    def eigenvals(self, error_when_incomplete=True, **flags):
        simplify = flags.get('simplify', False)
        multiple = flags.get('multiple', False)
        rational = flags.pop('rational', True)

        mat = self
        if not mat:
            return {}

        if rational:
            mat = mat.applyfunc(
                lambda x: nsimplify(x, rational=True) if x.has(Float) else x)

        if mat.is_upper or mat.is_lower:
            if not self.is_square:
                raise NonSquareMatrixError()

            diagonal_entries = [mat[i, i] for i in range(mat.rows)]

            if multiple:
                eigs = diagonal_entries
            else:
                eigs = {}
                for diagonal_entry in diagonal_entries:
                    if diagonal_entry not in eigs:
                        eigs[diagonal_entry] = 0
                    eigs[diagonal_entry] += 1
        else:
            flags.pop('simplify', None)
            if isinstance(simplify, FunctionType):
                eigs = roots(mat.charpoly(x=Dummy('x'), simplify=simplify), **flags)
            else:
                eigs = roots(mat.charpoly(x=Dummy('x')), **flags)

        if error_when_incomplete and (sum(eigs.values()) if
            isinstance(eigs, dict) else len(eigs)) != self.cols:
            raise MatrixError("Could not compute eigenvalues for {}".format(self))

        if not simplify:
            return eigs
        if not isinstance(simplify, FunctionType):
            simplify = _simplify
        if not multiple:
            return {simplify(key): value for key, value in eigs.items()}
        else:
            return [simplify(value) for value in eigs]

    def eigenvects(self, error_when_incomplete=True, iszerofunc=_iszero, **flags):
        from sympy.matrices import eye

        simplify = flags.get('simplify', True)
        if not isinstance(simplify, FunctionType):
            simpfunc = _simplify if simplify else lambda x: x
        primitive = flags.get('simplify', False)
        chop = flags.pop('chop', False)

        flags.pop('multiple', None)

        mat = self
        has_floats = self.has(Float)
        if has_floats:
            mat = mat.applyfunc(lambda x: nsimplify(x, rational=True))

        def eigenspace(eigenval):
            m = mat - self.eye(mat.rows) * eigenval
            ret = m.nullspace(iszerofunc=iszerofunc)
            if len(ret) == 0 and simplify:
                ret = m.nullspace(iszerofunc=iszerofunc, simplify=True)
            if len(ret) == 0:
                raise NotImplementedError(
                        "Can't evaluate eigenvector for eigenvalue %s" % eigenval)
            return ret

        eigenvals = mat.eigenvals(rational=False,
                                  error_when_incomplete=error_when_incomplete,
                                  **flags)
        ret = [(val, mult, eigenspace(val)) for val, mult in
                    sorted(eigenvals.items(), key=default_sort_key)]
        if primitive:
            def denom_clean(l):
                from sympy import gcd
                return [(v / gcd(list(v))).applyfunc(simpfunc) for v in l]
            ret = [(val, mult, denom_clean(es)) for val, mult, es in ret]
        if has_floats:
            ret = [(val.evalf(chop=chop), mult, [v.evalf(chop=chop) for v in es]) for val, mult, es in ret]
        return ret

    def is_diagonalizable(self, reals_only=False, **kwargs):
        """Returns true if a matrix is diagonalizable.

        Parameters
        ==========

        reals_only : bool. If reals_only=True, determine whether the matrix can be
                     diagonalized without complex numbers. (Default: False)

        kwargs
        ======

        clear_cache : bool. If True, clear the result of any computations when finished.
                      (Default: True)

        Examples
        ========

        >>> from sympy import Matrix
        >>> m = Matrix(3, 3, [1, 2, 0, 0, 3, 0, 2, -4, 2])
        >>> m
        Matrix([
        [1,  2, 0],
        [0,  3, 0],
        [2, -4, 2]])
        >>> m.is_diagonalizable()
        True
        >>> m = Matrix(2, 2, [0, 1, 0, 0])
        >>> m
        Matrix([
        [0, 1],
        [0, 0]])
        >>> m.is_diagonalizable()
        False
        >>> m = Matrix(2, 2, [0, 1, -1, 0])
        >>> m
        Matrix([
        [ 0, 1],
        [-1, 0]])
        >>> m.is_diagonalizable()
        True
        >>> m.is_diagonalizable(reals_only=True)
        False

        See Also
        ========

        is_diagonal
        diagonalize
        """
        if 'clear_cache' in kwargs:
            SymPyDeprecationWarning(
                feature='clear_cache',
                deprecated_since_version=1.4,
                issue=15887
            ).warn()
        if 'clear_subproducts' in kwargs:
            SymPyDeprecationWarning(
                feature='clear_subproducts',
                deprecated_since_version=1.4,
                issue=15887
            ).warn()

        if not self.is_square:
            return False

        if all(e.is_real for e in self) and self.is_symmetric():
            return True

        eigenvecs = self.eigenvects(simplify=True)

        ret = True
        for val, mult, basis in eigenvecs:
            if reals_only and not val.is_real:
                ret = False
            if mult != len(basis):
                ret = False
        return ret

    def jordan_form(self, calc_transform=True, **kwargs):
        """Return ``(P, J)`` where `J` is a Jordan block
        matrix and `P` is a matrix such that

            ``self == P*J*P**-1``


        Parameters
        ==========

        calc_transform : bool
            If ``False``, then only `J` is returned.
        chop : bool
            All matrices are convered to exact types when computing
            eigenvalues and eigenvectors.  As a result, there may be
            approximation errors.  If ``chop==True``, these errors
            will be truncated.

        Examples
        ========

        >>> from sympy import Matrix
        >>> m = Matrix([[ 6,  5, -2, -3], [-3, -1,  3,  3], [ 2,  1, -2, -3], [-1,  1,  5,  5]])
        >>> P, J = m.jordan_form()
        >>> J
        Matrix([
        [2, 1, 0, 0],
        [0, 2, 0, 0],
        [0, 0, 2, 1],
        [0, 0, 0, 2]])

        See Also
        ========

        jordan_block
        """
        if not self.is_square:
            raise NonSquareMatrixError("Only square matrices have Jordan forms")

        chop = kwargs.pop('chop', False)
        mat = self
        has_floats = self.has(Float)

        if has_floats:
            try:
                max_prec = max(term._prec for term in self._mat if isinstance(term, Float))
            except ValueError:
                max_prec = 53
            max_dps = max(prec_to_dps(max_prec), 15)

        def restore_floats(*args):
            if has_floats:
                args = [m.evalf(prec=max_dps, chop=chop) for m in args]
            if len(args) == 1:
                return args[0]
            return args

        mat_cache = {}
        def eig_mat(val, pow):
            if (val, pow) in mat_cache:
                return mat_cache[(val, pow)]
            if (val, pow - 1) in mat_cache:
                mat_cache[(val, pow)] = mat_cache[(val, pow - 1)] * mat_cache[(val, 1)]
            else:
                mat_cache[(val, pow)] = (mat - val*self.eye(self.rows))**pow
            return mat_cache[(val, pow)]

        def nullity_chain(val, algebraic_multiplicity):
            cols = self.cols
            ret = [0]
            nullity = cols - eig_mat(val, 1).rank()
            i = 2
            while nullity != ret[-1]:
                ret.append(nullity)
                if nullity == algebraic_multiplicity:
                    break
                nullity = cols - eig_mat(val, i).rank()
                i += 1

                if nullity < ret[-1] or nullity > algebraic_multiplicity:
                    raise MatrixError(
                        "SymPy had encountered an inconsistent "
                        "result while computing Jordan block: "
                        "{}".format(self))

            return ret

        def blocks_from_nullity_chain(d):
            mid = [2*d[n] - d[n - 1] - d[n + 1] for n in range(1, len(d) - 1)]
            end = [d[-1] - d[-2]] if len(d) > 1 else [d[0]]
            return mid + end

        def pick_vec(small_basis, big_basis):
            if len(small_basis) == 0:
                return big_basis[0]
            for v in big_basis:
                _, pivots = self.hstack(*(small_basis + [v])).echelon_form(with_pivots=True)
                if pivots[-1] == len(small_basis):
                    return v

        if has_floats:
            mat = mat.applyfunc(lambda x: nsimplify(x, rational=True))

        eigs = mat.eigenvals()

        if sum(m for m in eigs.values()) != mat.cols:
            raise MatrixError("Could not compute eigenvalues for {}".format(mat))

        if len(eigs.keys()) == mat.cols:
            blocks = list(sorted(eigs.keys(), key=default_sort_key))
            jordan_mat = mat.diag(*blocks)
            if not calc_transform:
                return restore_floats(jordan_mat)
            jordan_basis = [eig_mat(eig, 1).nullspace()[0] for eig in blocks]
            basis_mat = mat.hstack(*jordan_basis)
            return restore_floats(basis_mat, jordan_mat)

        block_structure = []
        for eig in sorted(eigs.keys(), key=default_sort_key):
            algebraic_multiplicity = eigs[eig]
            chain = nullity_chain(eig, algebraic_multiplicity)
            block_sizes = blocks_from_nullity_chain(chain)
            size_nums = [(i+1, num) for i, num in enumerate(block_sizes)]
            size_nums.reverse()

            block_structure.extend(
                (eig, size) for size, num in size_nums for _ in range(num))

        jordan_form_size = sum(size for eig, size in block_structure)

        if jordan_form_size != self.rows:
            raise MatrixError(
                "SymPy had encountered an inconsistent result while "
                "computing Jordan block. : {}".format(self))

        blocks = (mat.jordan_block(size=size, eigenvalue=eig) for eig, size in block_structure)
        jordan_mat = mat.diag(*blocks)

        if not calc_transform:
            return restore_floats(jordan_mat)

        jordan_basis = []

        for eig in sorted(eigs.keys(), key=default_sort_key):
            eig_basis = []
            for block_eig, size in block_structure:
                if block_eig != eig:
                    continue
                null_big = (eig_mat(eig, size)).nullspace()
                null_small = (eig_mat(eig, size - 1)).nullspace()
                vec = pick_vec(null_small + eig_basis, null_big)
                new_vecs = [(eig_mat(eig, i))*vec for i in range(size)]
                eig_basis.extend(new_vecs)
                jordan_basis.extend(reversed(new_vecs))

        basis_mat = mat.hstack(*jordan_basis)

        return restore_floats(basis_mat, jordan_mat)

    def left_eigenvects(self, **flags):
        """Returns left eigenvectors and eigenvalues.

        This function returns the list of triples (eigenval, multiplicity,
        basis) for the left eigenvectors. Options are the same as for
        eigenvects(), i.e. the ``**flags`` arguments gets passed directly to
        eigenvects().

        Examples
        ========

        >>> from sympy import Matrix
        >>> M = Matrix([[0, 1, 1], [1, 0, 0], [1, 1, 1]])
        >>> M.eigenvects()
        [(-1, 1, [Matrix([
        [-1],
        [ 1],
        [ 0]])]), (0, 1, [Matrix([
        [ 0],
        [-1],
        [ 1]])]), (2, 1, [Matrix([
        [2/3],
        [1/3],
        [  1]])])]
        >>> M.left_eigenvects()
        [(-1, 1, [Matrix([[-2, 1, 1]])]), (0, 1, [Matrix([[-1, -1, 1]])]), (2,
        1, [Matrix([[1, 1, 1]])])]

        """
        eigs = self.transpose().eigenvects(**flags)

        return [(val, mult, [l.transpose() for l in basis]) for val, mult, basis in eigs]

    def singular_values(self):
        """Compute the singular values of a Matrix

        Examples
        ========

        >>> from sympy import Matrix, Symbol
        >>> x = Symbol('x', real=True)
        >>> A = Matrix([[0, 1, 0], [0, x, 0], [-1, 0, 0]])
        >>> A.singular_values()
        [sqrt(x**2 + 1), 1, 0]

        See Also
        ========

        condition_number
        """
        mat = self
        if self.rows >= self.cols:
            valmultpairs = (mat.H * mat).eigenvals()
        else:
            valmultpairs = (mat * mat.H).eigenvals()

        vals = []
        for k, v in valmultpairs.items():
            vals += [sqrt(k)] * v

        if len(vals) < self.cols:
            vals += [S.Zero] * (self.cols - len(vals))

        vals.sort(reverse=True, key=default_sort_key)

        return vals



class MatrixCalculus(MatrixCommon):

    def diff(self, *args, **kwargs):
        """Calculate the derivative of each element in the matrix.
        ``args`` will be passed to the ``integrate`` function.

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> from sympy.abc import x, y
        >>> M = Matrix([[x, y], [1, 0]])
        >>> M.diff(x)
        Matrix([
        [1, 0],
        [0, 0]])

        See Also
        ========

        integrate
        limit
        """
        from sympy import Derivative
        kwargs.setdefault('evaluate', True)
        deriv = Derivative(self, *args, evaluate=True)
        if not isinstance(self, Basic):
            return deriv.as_mutable()
        else:
            return deriv

    def _eval_derivative(self, arg):
        return self.applyfunc(lambda x: x.diff(arg))

    def _accept_eval_derivative(self, s):
        return s._visit_eval_derivative_array(self)

    def _visit_eval_derivative_scalar(self, base):
        return self.applyfunc(lambda x: base.diff(x))

    def _visit_eval_derivative_array(self, base):
        from sympy import derive_by_array
        return derive_by_array(base, self)

    def integrate(self, *args):
        """Integrate each element of the matrix.  ``args`` will
        be passed to the ``integrate`` function.

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> from sympy.abc import x, y
        >>> M = Matrix([[x, y], [1, 0]])
        >>> M.integrate((x, ))
        Matrix([
        [x**2/2, x*y],
        [     x,   0]])
        >>> M.integrate((x, 0, 2))
        Matrix([
        [2, 2*y],
        [2,   0]])

        See Also
        ========

        limit
        diff
        """
        return self.applyfunc(lambda x: x.integrate(*args))

    def jacobian(self, X):
        """Calculates the Jacobian matrix (derivative of a vector-valued function).

        Parameters
        ==========

        ``self`` : vector of expressions representing functions f_i(x_1, ..., x_n).
        X : set of x_i's in order, it can be a list or a Matrix

        Both ``self`` and X can be a row or a column matrix in any order
        (i.e., jacobian() should always work).

        Examples
        ========

        >>> from sympy import sin, cos, Matrix
        >>> from sympy.abc import rho, phi
        >>> X = Matrix([rho*cos(phi), rho*sin(phi), rho**2])
        >>> Y = Matrix([rho, phi])
        >>> X.jacobian(Y)
        Matrix([
        [cos(phi), -rho*sin(phi)],
        [sin(phi),  rho*cos(phi)],
        [   2*rho,             0]])
        >>> X = Matrix([rho*cos(phi), rho*sin(phi)])
        >>> X.jacobian(Y)
        Matrix([
        [cos(phi), -rho*sin(phi)],
        [sin(phi),  rho*cos(phi)]])

        See Also
        ========

        hessian
        wronskian
        """
        if not isinstance(X, MatrixBase):
            X = self._new(X)
        if self.shape[0] == 1:
            m = self.shape[1]
        elif self.shape[1] == 1:
            m = self.shape[0]
        else:
            raise TypeError("``self`` must be a row or a column matrix")
        if X.shape[0] == 1:
            n = X.shape[1]
        elif X.shape[1] == 1:
            n = X.shape[0]
        else:
            raise TypeError("X must be a row or a column matrix")

        return self._new(m, n, lambda j, i: self[j].diff(X[i]))

    def limit(self, *args):
        """Calculate the limit of each element in the matrix.
        ``args`` will be passed to the ``limit`` function.

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> from sympy.abc import x, y
        >>> M = Matrix([[x, y], [1, 0]])
        >>> M.limit(x, 2)
        Matrix([
        [2, y],
        [1, 0]])

        See Also
        ========

        integrate
        diff
        """
        return self.applyfunc(lambda x: x.limit(*args))


class MatrixDeprecated(MatrixCommon):
    def _legacy_array_dot(self, b):
        from .dense import Matrix

        if not isinstance(b, MatrixBase):
            if is_sequence(b):
                if len(b) != self.cols and len(b) != self.rows:
                    raise ShapeError(
                        "Dimensions incorrect for dot product: %s, %s" % (
                            self.shape, len(b)))
                return self.dot(Matrix(b))
            else:
                raise TypeError(
                    "`b` must be an ordered iterable or Matrix, not %s." %
                    type(b))

        mat = self
        if mat.cols == b.rows:
            if b.cols != 1:
                mat = mat.T
                b = b.T
            prod = flatten((mat * b).tolist())
            return prod
        if mat.cols == b.cols:
            return mat.dot(b.T)
        elif mat.rows == b.rows:
            return mat.T.dot(b)
        else:
            raise ShapeError("Dimensions incorrect for dot product: %s, %s" % (
                self.shape, b.shape))


    def berkowitz_charpoly(self, x=Dummy('lambda'), simplify=_simplify):
        return self.charpoly(x=x)

    def berkowitz_det(self):
        return self.det(method='berkowitz')

    def berkowitz_eigenvals(self, **flags):
        return self.eigenvals(**flags)

    def berkowitz_minors(self):
        sign, minors = S.One, []

        for poly in self.berkowitz():
            minors.append(sign * poly[-1])
            sign = -sign

        return tuple(minors)

    def berkowitz(self):
        from sympy.matrices import zeros
        berk = ((1,),)
        if not self:
            return berk

        if not self.is_square:
            raise NonSquareMatrixError()

        A, N = self, self.rows
        transforms = [0] * (N - 1)

        for n in range(N, 1, -1):
            T, k = zeros(n + 1, n), n - 1

            R, C = -A[k, :k], A[:k, k]
            A, a = A[:k, :k], -A[k, k]

            items = [C]

            for i in range(0, n - 2):
                items.append(A * items[i])

            for i, B in enumerate(items):
                items[i] = (R * B)[0, 0]

            items = [S.One, a] + items

            for i in range(n):
                T[i:, i] = items[:n - i + 1]

            transforms[k - 1] = T

        polys = [self._new([S.One, -A[0, 0]])]

        for i, T in enumerate(transforms):
            polys.append(T * polys[i])

        return berk + tuple(map(tuple, polys))

    def cofactorMatrix(self, method="berkowitz"):
        return self.cofactor_matrix(method=method)

    def det_bareis(self):
        return self.det(method='bareiss')

    def det_bareiss(self):
        return self.det(method='bareiss')

    def det_LU_decomposition(self):
        return self.det(method='lu')

    def jordan_cell(self, eigenval, n):
        return self.jordan_block(size=n, eigenvalue=eigenval)

    def jordan_cells(self, calc_transformation=True):
        P, J = self.jordan_form()
        return P, J.get_diag_blocks()

    def minorEntry(self, i, j, method="berkowitz"):
        return self.minor(i, j, method=method)

    def minorMatrix(self, i, j):
        return self.minor_submatrix(i, j)

    def permuteBkwd(self, perm):
        return self.permute_rows(perm, direction='backward')

    def permuteFwd(self, perm):
        return self.permute_rows(perm, direction='forward')


class MatrixBase(MatrixDeprecated,
                 MatrixCalculus,
                 MatrixEigen,
                 MatrixCommon):
    __array_priority__ = 11

    is_Matrix = True
    _class_priority = 3
    _sympify = staticmethod(sympify)

    __hash__ = None


    def _repr_latex_(self):
        from sympy.printing.latex import latex
        s = latex(self, mode='plain')
        return "$\\displaystyle %s$" % s

    _repr_latex_orig = _repr_latex_

    def __array__(self, dtype=object):
        from .dense import matrix2numpy
        return matrix2numpy(self, dtype=dtype)

    def __getattr__(self, attr):
        if attr in ('diff', 'integrate', 'limit'):
            def doit(*args):
                item_doit = lambda item: getattr(item, attr)(*args)
                return self.applyfunc(item_doit)

            return doit
        else:
            raise AttributeError(
                "%s has no attribute %s." % (self.__class__.__name__, attr))

    def __len__(self):
        return self.rows * self.cols

    def __mathml__(self):
        mml = ""
        for i in range(self.rows):
            mml += "<matrixrow>"
            for j in range(self.cols):
                mml += self[i, j].__mathml__()
            mml += "</matrixrow>"
        return "<matrix>" + mml + "</matrix>"

    def __ne__(self, other):
        return not self == other

    def _matrix_pow_by_jordan_blocks(self, num):
        from sympy.matrices import diag, MutableMatrix
        from sympy import binomial

        def jordan_cell_power(jc, n):
            N = jc.shape[0]
            l = jc[0, 0]
            if l == 0 and (n < N - 1) != False:
                raise ValueError("Matrix det == 0; not invertible")
            elif l == 0 and N > 1 and n % 1 != 0:
                raise ValueError("Non-integer power cannot be evaluated")
            for i in range(N):
                for j in range(N-i):
                    bn = binomial(n, i)
                    if isinstance(bn, binomial):
                        bn = bn._eval_expand_func()
                    jc[j, i+j] = l**(n-i)*bn

        P, J = self.jordan_form()
        jordan_cells = J.get_diag_blocks()
        jordan_cells = [MutableMatrix(j) for j in jordan_cells]
        for j in jordan_cells:
            jordan_cell_power(j, num)
        return self._new(P*diag(*jordan_cells)*P.inv())

    def __repr__(self):
        return sstr(self)

    def __str__(self):
        if self.rows == 0 or self.cols == 0:
            return 'Matrix(%s, %s, [])' % (self.rows, self.cols)
        return "Matrix(%s)" % str(self.tolist())

    def _diagonalize_clear_subproducts(self):
        del self._is_symbolic
        del self._is_symmetric
        del self._eigenvects

    def _format_str(self, printer=None):
        if not printer:
            from sympy.printing.str import StrPrinter
            printer = StrPrinter()
        if self.rows == 0 or self.cols == 0:
            return 'Matrix(%s, %s, [])' % (self.rows, self.cols)
        if self.rows == 1:
            return "Matrix([%s])" % self.table(printer, rowsep=',\n')
        return "Matrix([\n%s])" % self.table(printer, rowsep=',\n')

    @classmethod
    def irregular(cls, ntop, *matrices, **kwargs):
      """Return a matrix filled by the given matrices which
      are listed in order of appearance from left to right, top to
      bottom as they first appear in the matrix. They must fill the
      matrix completely.

      Examples
      ========

      >>> from sympy import ones, Matrix
      >>> Matrix.irregular(3, ones(2,1), ones(3,3)*2, ones(2,2)*3,
      ...   ones(1,1)*4, ones(2,2)*5, ones(1,2)*6, ones(1,2)*7)
      Matrix([
        [1, 2, 2, 2, 3, 3],
        [1, 2, 2, 2, 3, 3],
        [4, 2, 2, 2, 5, 5],
        [6, 6, 7, 7, 5, 5]])
      """
      from sympy.core.compatibility import as_int
      ntop = as_int(ntop)
      b = [i.as_explicit() if hasattr(i, 'as_explicit') else i
          for i in matrices]
      q = list(range(len(b)))
      dat = [i.rows for i in b]
      active = [q.pop(0) for _ in range(ntop)]
      cols = sum([b[i].cols for i in active])
      rows = []
      while any(dat):
          r = []
          for a, j in enumerate(active):
              r.extend(b[j][-dat[j], :])
              dat[j] -= 1
              if dat[j] == 0 and q:
                  active[a] = q.pop(0)
          if len(r) != cols:
            raise ValueError(filldedent('''
                Matrices provided do not appear to fill
                the space completely.'''))
          rows.append(r)
      return cls._new(rows)

    @classmethod
    def _handle_creation_inputs(cls, *args, **kwargs):
        """Return the number of rows, cols and flat matrix elements.

        Examples
        ========

        >>> from sympy import Matrix, I

        Matrix can be constructed as follows:

        * from a nested list of iterables

        >>> Matrix( ((1, 2+I), (3, 4)) )
        Matrix([
        [1, 2 + I],
        [3,     4]])

        * from un-nested iterable (interpreted as a column)

        >>> Matrix( [1, 2] )
        Matrix([
        [1],
        [2]])

        * from un-nested iterable with dimensions

        >>> Matrix(1, 2, [1, 2] )
        Matrix([[1, 2]])

        * from no arguments (a 0 x 0 matrix)

        >>> Matrix()
        Matrix(0, 0, [])

        * from a rule

        >>> Matrix(2, 2, lambda i, j: i/(j + 1) )
        Matrix([
        [0,   0],
        [1, 1/2]])

        See Also
        ========
        irregular - filling a matrix with irregular blocks
        """
        from sympy.matrices.sparse import SparseMatrix
        from sympy.matrices.expressions.matexpr import MatrixSymbol
        from sympy.matrices.expressions.blockmatrix import BlockMatrix
        from sympy.utilities.iterables import reshape

        flat_list = None

        if len(args) == 1:
            if isinstance(args[0], SparseMatrix):
                return args[0].rows, args[0].cols, flatten(args[0].tolist())

            elif isinstance(args[0], MatrixBase):
                return args[0].rows, args[0].cols, args[0]._mat

            elif isinstance(args[0], Basic) and args[0].is_Matrix:
                return args[0].rows, args[0].cols, args[0].as_explicit()._mat

            elif hasattr(args[0], "__array__"):
                arr = args[0].__array__()
                if len(arr.shape) == 2:
                    rows, cols = arr.shape[0], arr.shape[1]
                    flat_list = [cls._sympify(i) for i in arr.ravel()]
                    return rows, cols, flat_list
                elif len(arr.shape) == 1:
                    rows, cols = arr.shape[0], 1
                    flat_list = [S.Zero] * rows
                    for i in range(len(arr)):
                        flat_list[i] = cls._sympify(arr[i])
                    return rows, cols, flat_list
                else:
                    raise NotImplementedError(
                        "SymPy supports just 1D and 2D matrices")

            elif is_sequence(args[0]) \
                    and not isinstance(args[0], DeferredVector):
                dat = list(args[0])
                ismat = lambda i: isinstance(i, MatrixBase) and (
                    evaluate or
                    isinstance(i, BlockMatrix) or
                    isinstance(i, MatrixSymbol))
                raw = lambda i: is_sequence(i) and not ismat(i)
                evaluate = kwargs.get('evaluate', True)
                if evaluate:
                    def do(x):
                        if isinstance(x, (list, tuple)):
                            return type(x)([do(i) for i in x])
                        if isinstance(x, BlockMatrix) or \
                                isinstance(x, MatrixSymbol) and \
                                all(_.is_Integer for _ in x.shape):
                            return x.as_explicit()
                        return x
                    dat = do(dat)

                if dat == [] or dat == [[]]:
                    rows = cols = 0
                    flat_list = []
                elif not any(raw(i) or ismat(i) for i in dat):
                    flat_list = [cls._sympify(i) for i in dat]
                    rows = len(flat_list)
                    cols = 1 if rows else 0
                elif evaluate and all(ismat(i) for i in dat):
                    ncol = set(i.cols for i in dat if any(i.shape))
                    if ncol:
                        if len(ncol) != 1:
                            raise ValueError('mismatched dimensions')
                        flat_list = [_ for i in dat for r in i.tolist() for _ in r]
                        cols = ncol.pop()
                        rows = len(flat_list)//cols
                    else:
                        rows = cols = 0
                        flat_list = []
                elif evaluate and any(ismat(i) for i in dat):
                    ncol = set()
                    flat_list = []
                    for i in dat:
                        if ismat(i):
                            flat_list.extend(
                                [k for j in i.tolist() for k in j])
                            if any(i.shape):
                                ncol.add(i.cols)
                        elif raw(i):
                            if i:
                                ncol.add(len(i))
                                flat_list.extend(i)
                        else:
                            ncol.add(1)
                            flat_list.append(i)
                        if len(ncol) > 1:
                            raise ValueError('mismatched dimensions')
                    cols = ncol.pop()
                    rows = len(flat_list)//cols
                else:
                    flat_list = []
                    ncol = set()
                    rows = cols = 0
                    for row in dat:
                        if not is_sequence(row) and \
                                not getattr(row, 'is_Matrix', False):
                            raise ValueError('expecting list of lists')
                        if not row:
                            continue
                        if evaluate and all(ismat(i) for i in row):
                            r, c, flatT = cls._handle_creation_inputs(
                                [i.T for i in row])
                            T = reshape(flatT, [c])
                            flat = [T[i][j] for j in range(c) for i in range(r)]
                            r, c = c, r
                        else:
                            r = 1
                            if getattr(row, 'is_Matrix', False):
                                c = 1
                                flat = [row]
                            else:
                                c = len(row)
                                flat = [cls._sympify(i) for i in row]
                        ncol.add(c)
                        if len(ncol) > 1:
                            raise ValueError('mismatched dimensions')
                        flat_list.extend(flat)
                        rows += r
                    cols = ncol.pop() if ncol else 0

        elif len(args) == 3:
            rows = as_int(args[0])
            cols = as_int(args[1])

            if rows < 0 or cols < 0:
                raise ValueError("Cannot create a {} x {} matrix. "
                                 "Both dimensions must be positive".format(rows, cols))

            if len(args) == 3 and isinstance(args[2], Callable):
                op = args[2]
                flat_list = []
                for i in range(rows):
                    flat_list.extend(
                        [cls._sympify(op(cls._sympify(i), cls._sympify(j)))
                         for j in range(cols)])

            elif len(args) == 3 and is_sequence(args[2]):
                flat_list = args[2]
                if len(flat_list) != rows * cols:
                    raise ValueError(
                        'List length should be equal to rows*columns')
                flat_list = [cls._sympify(i) for i in flat_list]


        elif len(args) == 0:
            rows = cols = 0
            flat_list = []

        if flat_list is None:
            raise TypeError(filldedent('''
                Data type not understood; expecting list of lists
                or lists of values.'''))

        return rows, cols, flat_list

    def _setitem(self, key, value):
        """Helper to set value at location given by key.

        Examples
        ========

        >>> from sympy import Matrix, I, zeros, ones
        >>> m = Matrix(((1, 2+I), (3, 4)))
        >>> m
        Matrix([
        [1, 2 + I],
        [3,     4]])
        >>> m[1, 0] = 9
        >>> m
        Matrix([
        [1, 2 + I],
        [9,     4]])
        >>> m[1, 0] = [[0, 1]]

        To replace row r you assign to position r*m where m
        is the number of columns:

        >>> M = zeros(4)
        >>> m = M.cols
        >>> M[3*m] = ones(1, m)*2; M
        Matrix([
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [2, 2, 2, 2]])

        And to replace column c you can assign to position c:

        >>> M[2] = ones(m, 1)*4; M
        Matrix([
        [0, 0, 4, 0],
        [0, 0, 4, 0],
        [0, 0, 4, 0],
        [2, 2, 4, 2]])
        """
        from .dense import Matrix

        is_slice = isinstance(key, slice)
        i, j = key = self.key2ij(key)
        is_mat = isinstance(value, MatrixBase)
        if type(i) is slice or type(j) is slice:
            if is_mat:
                self.copyin_matrix(key, value)
                return
            if not isinstance(value, Expr) and is_sequence(value):
                self.copyin_list(key, value)
                return
            raise ValueError('unexpected value: %s' % value)
        else:
            if (not is_mat and
                    not isinstance(value, Basic) and is_sequence(value)):
                value = Matrix(value)
                is_mat = True
            if is_mat:
                if is_slice:
                    key = (slice(*divmod(i, self.cols)),
                           slice(*divmod(j, self.cols)))
                else:
                    key = (slice(i, i + value.rows),
                           slice(j, j + value.cols))
                self.copyin_matrix(key, value)
            else:
                return i, j, self._sympify(value)
            return

    def add(self, b):
        return self + b

    def cholesky_solve(self, rhs):
        hermitian = True
        if self.is_symmetric():
            hermitian = False
            L = self._cholesky(hermitian=hermitian)
        elif self.is_hermitian:
            L = self._cholesky(hermitian=hermitian)
        elif self.rows >= self.cols:
            L = (self.H * self)._cholesky(hermitian=hermitian)
            rhs = self.H * rhs
        else:
            raise NotImplementedError('Under-determined System. '
                                      'Try M.gauss_jordan_solve(rhs)')
        Y = L._lower_triangular_solve(rhs)
        if hermitian:
            return (L.H)._upper_triangular_solve(Y)
        else:
            return (L.T)._upper_triangular_solve(Y)

    def cholesky(self, hermitian=True):
        """Returns the Cholesky-type decomposition L of a matrix A
        such that L * L.H == A if hermitian flag is True,
        or L * L.T == A if hermitian is False.

        A must be a Hermitian positive-definite matrix if hermitian is True,
        or a symmetric matrix if it is False.

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> A = Matrix(((25, 15, -5), (15, 18, 0), (-5, 0, 11)))
        >>> A.cholesky()
        Matrix([
        [ 5, 0, 0],
        [ 3, 3, 0],
        [-1, 1, 3]])
        >>> A.cholesky() * A.cholesky().T
        Matrix([
        [25, 15, -5],
        [15, 18,  0],
        [-5,  0, 11]])

        The matrix can have complex entries:

        >>> from sympy import I
        >>> A = Matrix(((9, 3*I), (-3*I, 5)))
        >>> A.cholesky()
        Matrix([
        [ 3, 0],
        [-I, 2]])
        >>> A.cholesky() * A.cholesky().H
        Matrix([
        [   9, 3*I],
        [-3*I,   5]])

        Non-hermitian Cholesky-type decomposition may be useful when the
        matrix is not positive-definite.

        >>> A = Matrix([[1, 2], [2, 1]])
        >>> L = A.cholesky(hermitian=False)
        >>> L
        Matrix([
        [1,         0],
        [2, sqrt(3)*I]])
        >>> L*L.T == A
        True

        See Also
        ========

        LDLdecomposition
        LUdecomposition
        QRdecomposition
        """

        if not self.is_square:
            raise NonSquareMatrixError("Matrix must be square.")
        if hermitian and not self.is_hermitian:
            raise ValueError("Matrix must be Hermitian.")
        if not hermitian and not self.is_symmetric():
            raise ValueError("Matrix must be symmetric.")
        return self._cholesky(hermitian=hermitian)

    def condition_number(self):
        """Returns the condition number of a matrix.

        This is the maximum singular value divided by the minimum singular value

        Examples
        ========

        >>> from sympy import Matrix, S
        >>> A = Matrix([[1, 0, 0], [0, 10, 0], [0, 0, S.One/10]])
        >>> A.condition_number()
        100

        See Also
        ========

        singular_values
        """
        if not self:
            return S.Zero
        singularvalues = self.singular_values()
        return Max(*singularvalues) / Min(*singularvalues)

    def copy(self):
        """
        Returns the copy of a matrix.

        Examples
        ========

        >>> from sympy import Matrix
        >>> A = Matrix(2, 2, [1, 2, 3, 4])
        >>> A.copy()
        Matrix([
        [1, 2],
        [3, 4]])

        """
        return self._new(self.rows, self.cols, self._mat)

    def cross(self, b):
        if not is_sequence(b):
            raise TypeError(
                "`b` must be an ordered iterable or Matrix, not %s." %
                type(b))
        if not (self.rows * self.cols == b.rows * b.cols == 3):
            raise ShapeError("Dimensions incorrect for cross product: %s x %s" %
                             ((self.rows, self.cols), (b.rows, b.cols)))
        else:
            return self._new(self.rows, self.cols, (
                (self[1] * b[2] - self[2] * b[1]),
                (self[2] * b[0] - self[0] * b[2]),
                (self[0] * b[1] - self[1] * b[0])))

    @property
    def D(self):
        """Return Dirac conjugate (if ``self.rows == 4``).

        Examples
        ========

        >>> from sympy import Matrix, I, eye
        >>> m = Matrix((0, 1 + I, 2, 3))
        >>> m.D
        Matrix([[0, 1 - I, -2, -3]])
        >>> m = (eye(4) + I*eye(4))
        >>> m[0, 3] = 2
        >>> m.D
        Matrix([
        [1 - I,     0,      0,      0],
        [    0, 1 - I,      0,      0],
        [    0,     0, -1 + I,      0],
        [    2,     0,      0, -1 + I]])

        If the matrix does not have 4 rows an AttributeError will be raised
        because this property is only defined for matrices with 4 rows.

        >>> Matrix(eye(2)).D
        Traceback (most recent call last):
        ...
        AttributeError: Matrix has no attribute D.

        See Also
        ========

        conjugate: By-element conjugation
        H: Hermite conjugation
        """
        from sympy.physics.matrices import mgamma
        if self.rows != 4:
            raise AttributeError
        return self.H * mgamma(0)

    def diagonal_solve(self, rhs):
        """Solves ``Ax = B`` efficiently, where A is a diagonal Matrix,
        with non-zero diagonal entries.

        Examples
        ========

        >>> from sympy.matrices import Matrix, eye
        >>> A = eye(2)*2
        >>> B = Matrix([[1, 2], [3, 4]])
        >>> A.diagonal_solve(B) == B/2
        True

        See Also
        ========

        lower_triangular_solve
        upper_triangular_solve
        gauss_jordan_solve
        cholesky_solve
        LDLsolve
        LUsolve
        QRsolve
        pinv_solve
        """
        if not self.is_diagonal():
            raise TypeError("Matrix should be diagonal")
        if rhs.rows != self.rows:
            raise TypeError("Size mis-match")
        return self._diagonal_solve(rhs)

    def dot(self, b, hermitian=None, conjugate_convention=None):
        """Return the dot or inner product of two vectors of equal length.
        Here ``self`` must be a ``Matrix`` of size 1 x n or n x 1, and ``b``
        must be either a matrix of size 1 x n, n x 1, or a list/tuple of length n.
        A scalar is returned.

        By default, ``dot`` does not conjugate ``self`` or ``b``, even if there are
        complex entries. Set ``hermitian=True`` (and optionally a ``conjugate_convention``)
        to compute the hermitian inner product.

        Possible kwargs are ``hermitian`` and ``conjugate_convention``.

        If ``conjugate_convention`` is ``"left"``, ``"math"`` or ``"maths"``,
        the conjugate of the first vector (``self``) is used.  If ``"right"``
        or ``"physics"`` is specified, the conjugate of the second vector ``b`` is used.

        Examples
        ========

        >>> from sympy import Matrix
        >>> M = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
        >>> v = Matrix([1, 1, 1])
        >>> M.row(0).dot(v)
        6
        >>> M.col(0).dot(v)
        12
        >>> v = [3, 2, 1]
        >>> M.row(0).dot(v)
        10

        >>> from sympy import I
        >>> q = Matrix([1*I, 1*I, 1*I])
        >>> q.dot(q, hermitian=False)
        -3

        >>> q.dot(q, hermitian=True)
        3

        >>> q1 = Matrix([1, 1, 1*I])
        >>> q.dot(q1, hermitian=True, conjugate_convention="maths")
        1 - 2*I
        >>> q.dot(q1, hermitian=True, conjugate_convention="physics")
        1 + 2*I


        See Also
        ========

        cross
        multiply
        multiply_elementwise
        """
        from .dense import Matrix

        if not isinstance(b, MatrixBase):
            if is_sequence(b):
                if len(b) != self.cols and len(b) != self.rows:
                    raise ShapeError(
                        "Dimensions incorrect for dot product: %s, %s" % (
                            self.shape, len(b)))
                return self.dot(Matrix(b))
            else:
                raise TypeError(
                    "`b` must be an ordered iterable or Matrix, not %s." %
                    type(b))

        mat = self
        if (1 not in mat.shape) or (1 not in b.shape) :
            SymPyDeprecationWarning(
                feature="Dot product of non row/column vectors",
                issue=13815,
                deprecated_since_version="1.2",
                useinstead="* to take matrix products").warn()
            return mat._legacy_array_dot(b)
        if len(mat) != len(b):
            raise ShapeError("Dimensions incorrect for dot product: %s, %s" % (self.shape, b.shape))
        n = len(mat)
        if mat.shape != (1, n):
            mat = mat.reshape(1, n)
        if b.shape != (n, 1):
            b = b.reshape(n, 1)



        if conjugate_convention is not None and hermitian is None:
            hermitian = True
        if hermitian and conjugate_convention is None:
            conjugate_convention = "maths"

        if hermitian == True:
            if conjugate_convention in ("maths", "left", "math"):
                mat = mat.conjugate()
            elif conjugate_convention in ("physics", "right"):
                b = b.conjugate()
            else:
                raise ValueError("Unknown conjugate_convention was entered."
                                 " conjugate_convention must be one of the"
                                 " following: math, maths, left, physics or right.")
        return (mat * b)[0]

    def dual(self):
        from sympy import LeviCivita
        from sympy.matrices import zeros

        M, n = self[:, :], self.rows
        work = zeros(n)
        if self.is_symmetric():
            return work

        for i in range(1, n):
            for j in range(1, n):
                acum = 0
                for k in range(1, n):
                    acum += LeviCivita(i, j, 0, k) * M[0, k]
                work[i, j] = acum
                work[j, i] = -acum

        for l in range(1, n):
            acum = 0
            for a in range(1, n):
                for b in range(1, n):
                    acum += LeviCivita(0, l, a, b) * M[a, b]
            acum /= 2
            work[0, l] = -acum
            work[l, 0] = acum

        return work

    def exp(self):
        if not self.is_square:
            raise NonSquareMatrixError(
                "Exponentiation is valid only for square matrices")
        try:
            P, J = self.jordan_form()
            cells = J.get_diag_blocks()
        except MatrixError:
            raise NotImplementedError(
                "Exponentiation is implemented only for matrices for which the Jordan normal form can be computed")

        def _jblock_exponential(b):
            nr = b.rows
            l = b[0, 0]
            if nr == 1:
                res = exp(l)
            else:
                from sympy import eye
                d = b[0, 0] * eye(nr)
                n = b - d
                nex = eye(nr)
                for i in range(1, nr):
                    nex = nex + n ** i / factorial(i)
                res = exp(b[0, 0]) * nex
            return (res)

        blocks = list(map(_jblock_exponential, cells))
        from sympy.matrices import diag
        from sympy import re
        eJ = diag(*blocks)
        ret = P * eJ * P.inv()
        if all(value.is_real for value in self.values()):
            return type(self)(re(ret))
        else:
            return type(self)(ret)

    def gauss_jordan_solve(self, B, freevar=False):
        """
        Solves ``Ax = B`` using Gauss Jordan elimination.

        There may be zero, one, or infinite solutions.  If one solution
        exists, it will be returned. If infinite solutions exist, it will
        be returned parametrically. If no solutions exist, It will throw
        ValueError.

        Parameters
        ==========

        B : Matrix
            The right hand side of the equation to be solved for.  Must have
            the same number of rows as matrix A.

        freevar : List
            If the system is underdetermined (e.g. A has more columns than
            rows), infinite solutions are possible, in terms of arbitrary
            values of free variables. Then the index of the free variables
            in the solutions (column Matrix) will be returned by freevar, if
            the flag `freevar` is set to `True`.

        Returns
        =======

        x : Matrix
            The matrix that will satisfy ``Ax = B``.  Will have as many rows as
            matrix A has columns, and as many columns as matrix B.

        params : Matrix
            If the system is underdetermined (e.g. A has more columns than
            rows), infinite solutions are possible, in terms of arbitrary
            parameters. These arbitrary parameters are returned as params
            Matrix.

        Examples
        ========

        >>> from sympy import Matrix
        >>> A = Matrix([[1, 2, 1, 1], [1, 2, 2, -1], [2, 4, 0, 6]])
        >>> B = Matrix([7, 12, 4])
        >>> sol, params = A.gauss_jordan_solve(B)
        >>> sol
        Matrix([
        [-2*tau0 - 3*tau1 + 2],
        [                 tau0],
        [           2*tau1 + 5],
        [                 tau1]])
        >>> params
        Matrix([
        [tau0],
        [tau1]])
        >>> taus_zeroes = { tau:0 for tau in params }
        >>> sol_unique = sol.xreplace(taus_zeroes)
        >>> sol_unique
         Matrix([
        [2],
        [0],
        [5],
        [0]])


        >>> A = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 10]])
        >>> B = Matrix([3, 6, 9])
        >>> sol, params = A.gauss_jordan_solve(B)
        >>> sol
        Matrix([
        [-1],
        [ 2],
        [ 0]])
        >>> params
        Matrix(0, 1, [])

        >>> A = Matrix([[2, -7], [-1, 4]])
        >>> B = Matrix([[-21, 3], [12, -2]])
        >>> sol, params = A.gauss_jordan_solve(B)
        >>> sol
        Matrix([
        [0, -2],
        [3, -1]])
        >>> params
        Matrix(0, 2, [])

        See Also
        ========

        lower_triangular_solve
        upper_triangular_solve
        cholesky_solve
        diagonal_solve
        LDLsolve
        LUsolve
        QRsolve
        pinv

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Gaussian_elimination

        """
        from sympy.matrices import Matrix, zeros

        aug = self.hstack(self.copy(), B.copy())
        B_cols = B.cols
        row, col = aug[:, :-B_cols].shape

        A, pivots = aug.rref(simplify=True)
        A, v = A[:, :-B_cols], A[:, -B_cols:]
        pivots = list(filter(lambda p: p < col, pivots))
        rank = len(pivots)

        permutation = Matrix(range(col)).T

        for i, c in enumerate(pivots):
            permutation.col_swap(i, c)


        if not v[rank:, :].is_zero:
            raise ValueError("Linear system has no solution")

        free_var_index = permutation[
                         len(pivots):]

        name = _uniquely_named_symbol('tau', aug,
            compare=lambda i: str(i).rstrip('1234567890')).name
        gen = numbered_symbols(name)
        tau = Matrix([next(gen) for k in range((col - rank)*B_cols)]).reshape(
            col - rank, B_cols)

        V = A[:rank,:]
        for c in reversed(pivots):
            V.col_del(c)
        vt = v[:rank, :]
        free_sol = tau.vstack(vt - V * tau, tau)

        sol = zeros(col, B_cols)
        for k in range(col):
            sol[permutation[k], :] = free_sol[k,:]

        if freevar:
            return sol, tau, free_var_index
        else:
            return sol, tau

    def inv_mod(self, m):
        r"""
        Returns the inverse of the matrix `K` (mod `m`), if it exists.

        Method to find the matrix inverse of `K` (mod `m`) implemented in this function:

        * Compute `\mathrm{adj}(K) = \mathrm{cof}(K)^t`, the adjoint matrix of `K`.

        * Compute `r = 1/\mathrm{det}(K) \pmod m`.

        * `K^{-1} = r\cdot \mathrm{adj}(K) \pmod m`.

        Examples
        ========

        >>> from sympy import Matrix
        >>> A = Matrix(2, 2, [1, 2, 3, 4])
        >>> A.inv_mod(5)
        Matrix([
        [3, 1],
        [4, 2]])
        >>> A.inv_mod(3)
        Matrix([
        [1, 1],
        [0, 1]])

        """
        if not self.is_square:
            raise NonSquareMatrixError()
        N = self.cols
        det_K = self.det()
        det_inv = None

        try:
            det_inv = mod_inverse(det_K, m)
        except ValueError:
            raise ValueError('Matrix is not invertible (mod %d)' % m)

        K_adj = self.adjugate()
        K_inv = self.__class__(N, N,
                               [det_inv * K_adj[i, j] % m for i in range(N) for
                                j in range(N)])
        return K_inv

    def inverse_ADJ(self, iszerofunc=_iszero):
        if not self.is_square:
            raise NonSquareMatrixError("A Matrix must be square to invert.")

        d = self.det(method='berkowitz')
        zero = d.equals(0)
        if zero is None:
            ok = self.rref(simplify=True)[0]
            zero = any(iszerofunc(ok[j, j]) for j in range(ok.rows))
        if zero:
            raise ValueError("Matrix det == 0; not invertible.")

        return self.adjugate() / d

    def inverse_GE(self, iszerofunc=_iszero):
        from .dense import Matrix
        if not self.is_square:
            raise NonSquareMatrixError("A Matrix must be square to invert.")

        big = Matrix.hstack(self.as_mutable(), Matrix.eye(self.rows))
        red = big.rref(iszerofunc=iszerofunc, simplify=True)[0]
        if any(iszerofunc(red[j, j]) for j in range(red.rows)):
            raise ValueError("Matrix det == 0; not invertible.")

        return self._new(red[:, big.rows:])

    def inverse_LU(self, iszerofunc=_iszero):
        if not self.is_square:
            raise NonSquareMatrixError()

        ok = self.rref(simplify=True)[0]
        if any(iszerofunc(ok[j, j]) for j in range(ok.rows)):
            raise ValueError("Matrix det == 0; not invertible.")

        return self.LUsolve(self.eye(self.rows), iszerofunc=_iszero)

    def inv(self, method=None, **kwargs):
        if not self.is_square:
            raise NonSquareMatrixError()
        if method is not None:
            kwargs['method'] = method
        return self._eval_inverse(**kwargs)

    def is_nilpotent(self):
        """Checks if a matrix is nilpotent.

        A matrix B is nilpotent if for some integer k, B**k is
        a zero matrix.

        Examples
        ========

        >>> from sympy import Matrix
        >>> a = Matrix([[0, 0, 0], [1, 0, 0], [1, 1, 0]])
        >>> a.is_nilpotent()
        True

        >>> a = Matrix([[1, 0, 1], [1, 0, 0], [1, 1, 0]])
        >>> a.is_nilpotent()
        False
        """
        if not self:
            return True
        if not self.is_square:
            raise NonSquareMatrixError(
                "Nilpotency is valid only for square matrices")
        x = _uniquely_named_symbol('x', self)
        p = self.charpoly(x)
        if p.args[0] == x ** self.rows:
            return True
        return False

    def key2bounds(self, keys):
        from sympy.matrices.common import a2idx as a2idx_

        islice, jslice = [isinstance(k, slice) for k in keys]
        if islice:
            if not self.rows:
                rlo = rhi = 0
            else:
                rlo, rhi = keys[0].indices(self.rows)[:2]
        else:
            rlo = a2idx_(keys[0], self.rows)
            rhi = rlo + 1
        if jslice:
            if not self.cols:
                clo = chi = 0
            else:
                clo, chi = keys[1].indices(self.cols)[:2]
        else:
            clo = a2idx_(keys[1], self.cols)
            chi = clo + 1
        return rlo, rhi, clo, chi

    def key2ij(self, key):
        from sympy.matrices.common import a2idx as a2idx_

        if is_sequence(key):
            if not len(key) == 2:
                raise TypeError('key must be a sequence of length 2')
            return [a2idx_(i, n) if not isinstance(i, slice) else i
                    for i, n in zip(key, self.shape)]
        elif isinstance(key, slice):
            return key.indices(len(self))[:2]
        else:
            return divmod(a2idx_(key, len(self)), self.cols)

    def LDLdecomposition(self, hermitian=True):
        """Returns the LDL Decomposition (L, D) of matrix A,
        such that L * D * L.H == A if hermitian flag is True, or
        L * D * L.T == A if hermitian is False.
        This method eliminates the use of square root.
        Further this ensures that all the diagonal entries of L are 1.
        A must be a Hermitian positive-definite matrix if hermitian is True,
        or a symmetric matrix otherwise.

        Examples
        ========

        >>> from sympy.matrices import Matrix, eye
        >>> A = Matrix(((25, 15, -5), (15, 18, 0), (-5, 0, 11)))
        >>> L, D = A.LDLdecomposition()
        >>> L
        Matrix([
        [   1,   0, 0],
        [ 3/5,   1, 0],
        [-1/5, 1/3, 1]])
        >>> D
        Matrix([
        [25, 0, 0],
        [ 0, 9, 0],
        [ 0, 0, 9]])
        >>> L * D * L.T * A.inv() == eye(A.rows)
        True

        The matrix can have complex entries:

        >>> from sympy import I
        >>> A = Matrix(((9, 3*I), (-3*I, 5)))
        >>> L, D = A.LDLdecomposition()
        >>> L
        Matrix([
        [   1, 0],
        [-I/3, 1]])
        >>> D
        Matrix([
        [9, 0],
        [0, 4]])
        >>> L*D*L.H == A
        True

        See Also
        ========

        cholesky
        LUdecomposition
        QRdecomposition
        """
        if not self.is_square:
            raise NonSquareMatrixError("Matrix must be square.")
        if hermitian and not self.is_hermitian:
            raise ValueError("Matrix must be Hermitian.")
        if not hermitian and not self.is_symmetric():
            raise ValueError("Matrix must be symmetric.")
        return self._LDLdecomposition(hermitian=hermitian)

    def LDLsolve(self, rhs):
        """Solves ``Ax = B`` using LDL decomposition,
        for a general square and non-singular matrix.

        For a non-square matrix with rows > cols,
        the least squares solution is returned.

        Examples
        ========

        >>> from sympy.matrices import Matrix, eye
        >>> A = eye(2)*2
        >>> B = Matrix([[1, 2], [3, 4]])
        >>> A.LDLsolve(B) == B/2
        True

        See Also
        ========

        LDLdecomposition
        lower_triangular_solve
        upper_triangular_solve
        gauss_jordan_solve
        cholesky_solve
        diagonal_solve
        LUsolve
        QRsolve
        pinv_solve
        """
        hermitian = True
        if self.is_symmetric():
            hermitian = False
            L, D = self.LDLdecomposition(hermitian=hermitian)
        elif self.is_hermitian:
            L, D = self.LDLdecomposition(hermitian=hermitian)
        elif self.rows >= self.cols:
            L, D = (self.H * self).LDLdecomposition(hermitian=hermitian)
            rhs = self.H * rhs
        else:
            raise NotImplementedError('Under-determined System. '
                                      'Try M.gauss_jordan_solve(rhs)')
        Y = L._lower_triangular_solve(rhs)
        Z = D._diagonal_solve(Y)
        if hermitian:
            return (L.H)._upper_triangular_solve(Z)
        else:
            return (L.T)._upper_triangular_solve(Z)

    def lower_triangular_solve(self, rhs):

        if not self.is_square:
            raise NonSquareMatrixError("Matrix must be square.")
        if rhs.rows != self.rows:
            raise ShapeError("Matrices size mismatch.")
        if not self.is_lower:
            raise ValueError("Matrix must be lower triangular.")
        return self._lower_triangular_solve(rhs)

    def LUdecomposition(self,
                        iszerofunc=_iszero,
                        simpfunc=None,
                        rankcheck=False):
        """Returns (L, U, perm) where L is a lower triangular matrix with unit
        diagonal, U is an upper triangular matrix, and perm is a list of row
        swap index pairs. If A is the original matrix, then
        A = (L*U).permuteBkwd(perm), and the row permutation matrix P such
        that P*A = L*U can be computed by P=eye(A.row).permuteFwd(perm).

        See documentation for LUCombined for details about the keyword argument
        rankcheck, iszerofunc, and simpfunc.

        Examples
        ========

        >>> from sympy import Matrix
        >>> a = Matrix([[4, 3], [6, 3]])
        >>> L, U, _ = a.LUdecomposition()
        >>> L
        Matrix([
        [  1, 0],
        [3/2, 1]])
        >>> U
        Matrix([
        [4,    3],
        [0, -3/2]])

        See Also
        ========

        cholesky
        LDLdecomposition
        QRdecomposition
        LUdecomposition_Simple
        LUdecompositionFF
        LUsolve
        """

        combined, p = self.LUdecomposition_Simple(iszerofunc=iszerofunc,
                                                  simpfunc=simpfunc,
                                                  rankcheck=rankcheck)

        def entry_L(i, j):
            if i < j:
                return S.Zero
            elif i == j:
                return S.One
            elif j < combined.cols:
                return combined[i, j]
            return S.Zero

        def entry_U(i, j):
            return S.Zero if i > j else combined[i, j]

        L = self._new(combined.rows, combined.rows, entry_L)
        U = self._new(combined.rows, combined.cols, entry_U)

        return L, U, p


    def LUdecomposition_Simple(self,
                               iszerofunc=_iszero,
                               simpfunc=None,
                               rankcheck=False):

        if rankcheck:
            pass

        if self.rows == 0 or self.cols == 0:
            return self.zeros(self.rows, self.cols), []

        lu = self.as_mutable()
        row_swaps = []

        pivot_col = 0
        for pivot_row in range(0, lu.rows - 1):

            iszeropivot = True
            while pivot_col != self.cols and iszeropivot:
                sub_col = (lu[r, pivot_col] for r in range(pivot_row, self.rows))
                pivot_row_offset, pivot_value, is_assumed_non_zero, ind_simplified_pairs =\
                    _find_reasonable_pivot_naive(sub_col, iszerofunc, simpfunc)
                iszeropivot = pivot_value is None
                if iszeropivot:
                    pivot_col += 1

            if rankcheck and pivot_col != pivot_row:
                raise ValueError("Rank of matrix is strictly less than"
                                 " number of rows or columns."
                                 " Pass keyword argument"
                                 " rankcheck=False to compute"
                                 " the LU decomposition of this matrix.")

            candidate_pivot_row = None if pivot_row_offset is None else pivot_row + pivot_row_offset

            if candidate_pivot_row is None and iszeropivot:
                return lu, row_swaps

            for offset, val in ind_simplified_pairs:
                lu[pivot_row + offset, pivot_col] = val

            if pivot_row != candidate_pivot_row:
                row_swaps.append([pivot_row, candidate_pivot_row])

                lu[pivot_row, 0:pivot_row], lu[candidate_pivot_row, 0:pivot_row] = \
                    lu[candidate_pivot_row, 0:pivot_row], lu[pivot_row, 0:pivot_row]

                lu[pivot_row, pivot_col:lu.cols], lu[candidate_pivot_row, pivot_col:lu.cols] = \
                    lu[candidate_pivot_row, pivot_col:lu.cols], lu[pivot_row, pivot_col:lu.cols]

            start_col = pivot_col + 1
            for row in range(pivot_row + 1, lu.rows):
                lu[row, pivot_row] =\
                    lu[row, pivot_col]/lu[pivot_row, pivot_col]

                for c in range(start_col, lu.cols):
                    lu[row, c] = lu[row, c] - lu[row, pivot_row]*lu[pivot_row, c]

            if pivot_row != pivot_col:
                for row in range(pivot_row + 1, lu.rows):
                    lu[row, pivot_col] = S.Zero

            pivot_col += 1
            if pivot_col == lu.cols:
                return lu, row_swaps

        if rankcheck:
            if iszerofunc(
            lu[Min(lu.rows, lu.cols) - 1, Min(lu.rows, lu.cols) - 1]):
                raise ValueError("Rank of matrix is strictly less than"
                                 " number of rows or columns."
                                 " Pass keyword argument"
                                 " rankcheck=False to compute"
                                 " the LU decomposition of this matrix.")

        return lu, row_swaps

    def LUdecompositionFF(self):
        from sympy.matrices import SparseMatrix
        zeros = SparseMatrix.zeros
        eye = SparseMatrix.eye

        n, m = self.rows, self.cols
        U, L, P = self.as_mutable(), eye(n), eye(n)
        DD = zeros(n, n)
        oldpivot = 1

        for k in range(n - 1):
            if U[k, k] == 0:
                for kpivot in range(k + 1, n):
                    if U[kpivot, k]:
                        break
                else:
                    raise ValueError("Matrix is not full rank")
                U[k, k:], U[kpivot, k:] = U[kpivot, k:], U[k, k:]
                L[k, :k], L[kpivot, :k] = L[kpivot, :k], L[k, :k]
                P[k, :], P[kpivot, :] = P[kpivot, :], P[k, :]
            L[k, k] = Ukk = U[k, k]
            DD[k, k] = oldpivot * Ukk
            for i in range(k + 1, n):
                L[i, k] = Uik = U[i, k]
                for j in range(k + 1, m):
                    U[i, j] = (Ukk * U[i, j] - U[k, j] * Uik) / oldpivot
                U[i, k] = 0
            oldpivot = Ukk
        DD[n - 1, n - 1] = oldpivot
        return P, L, DD, U

    def LUsolve(self, rhs, iszerofunc=_iszero):
        if rhs.rows != self.rows:
            raise ShapeError(
                "``self`` and ``rhs`` must have the same number of rows.")

        m = self.rows
        n = self.cols
        if m < n:
            raise NotImplementedError("Underdetermined systems not supported.")

        try:
            A, perm = self.LUdecomposition_Simple(
                iszerofunc=_iszero, rankcheck=True)
        except ValueError:
            raise NotImplementedError("Underdetermined systems not supported.")

        b = rhs.permute_rows(perm).as_mutable()
        for i in range(m):
            for j in range(min(i, n)):
                scale = A[i, j]
                b.zip_row_op(i, j, lambda x, y: x - y * scale)
        if m > n:
            for i in range(n, m):
                for j in range(b.cols):
                    if not iszerofunc(b[i, j]):
                        raise ValueError("The system is inconsistent.")
            b = b[0:n, :]
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                scale = A[i, j]
                b.zip_row_op(i, j, lambda x, y: x - y * scale)
            scale = A[i, i]
            b.row_op(i, lambda x, _: x / scale)
        return rhs.__class__(b)

    def multiply(self, b):
        return self * b

    def normalized(self, iszerofunc=_iszero):
        if self.rows != 1 and self.cols != 1:
            raise ShapeError("A Matrix must be a vector to normalize.")
        norm = self.norm()
        if iszerofunc(norm):
            out = self.zeros(self.rows, self.cols)
        else:
            out = self.applyfunc(lambda i: i / norm)
        return out

    def norm(self, ord=None):
        """Return the Norm of a Matrix or Vector.
        In the simplest case this is the geometric size of the vector
        Other norms can be specified by the ord parameter


        =====  ============================  ==========================
        ord    norm for matrices             norm for vectors
        =====  ============================  ==========================
        None   Frobenius norm                2-norm
        'fro'  Frobenius norm                - does not exist
        inf    maximum row sum               max(abs(x))
        -inf   --                            min(abs(x))
        1      maximum column sum            as below
        -1     --                            as below
        2      2-norm (largest sing. value)  as below
        -2     smallest singular value       as below
        other  - does not exist              sum(abs(x)**ord)**(1./ord)
        =====  ============================  ==========================

        Examples
        ========

        >>> from sympy import Matrix, Symbol, trigsimp, cos, sin, oo
        >>> x = Symbol('x', real=True)
        >>> v = Matrix([cos(x), sin(x)])
        >>> trigsimp( v.norm() )
        1
        >>> v.norm(10)
        (sin(x)**10 + cos(x)**10)**(1/10)
        >>> A = Matrix([[1, 1], [1, 1]])
        >>> A.norm(1) # maximum sum of absolute values of A is 2
        2
        >>> A.norm(2) # Spectral norm (max of |Ax|/|x| under 2-vector-norm)
        2
        >>> A.norm(-2) # Inverse spectral norm (smallest singular value)
        0
        >>> A.norm() # Frobenius Norm
        2
        >>> A.norm(oo) # Infinity Norm
        2
        >>> Matrix([1, -2]).norm(oo)
        2
        >>> Matrix([-1, 2]).norm(-oo)
        1

        See Also
        ========

        normalized
        """
        vals = list(self.values()) or [0]
        if self.rows == 1 or self.cols == 1:
            if ord == 2 or ord is None:
                return sqrt(Add(*(abs(i) ** 2 for i in vals)))

            elif ord == 1:
                return Add(*(abs(i) for i in vals))

            elif ord == S.Infinity:
                return Max(*[abs(i) for i in vals])

            elif ord == S.NegativeInfinity:
                return Min(*[abs(i) for i in vals])

            try:
                return Pow(Add(*(abs(i) ** ord for i in vals)), S(1) / ord)
            except (NotImplementedError, TypeError):
                raise ValueError("Expected order to be Number, Symbol, oo")

        else:
            if ord == 1:
                m = self.applyfunc(abs)
                return Max(*[sum(m.col(i)) for i in range(m.cols)])

            elif ord == 2:
                return Max(*self.singular_values())

            elif ord == -2:
                return Min(*self.singular_values())

            elif ord == S.Infinity:
                m = self.applyfunc(abs)
                return Max(*[sum(m.row(i)) for i in range(m.rows)])

            elif (ord is None or isinstance(ord,
                                            string_types) and ord.lower() in
                ['f', 'fro', 'frobenius', 'vector']):
                return self.vec().norm(ord=2)

            else:
                raise NotImplementedError("Matrix Norms under development")

    def pinv_solve(self, B, arbitrary_matrix=None):
        """Solve ``Ax = B`` using the Moore-Penrose pseudoinverse.

        There may be zero, one, or infinite solutions.  If one solution
        exists, it will be returned.  If infinite solutions exist, one will
        be returned based on the value of arbitrary_matrix.  If no solutions
        exist, the least-squares solution is returned.

        Parameters
        ==========

        B : Matrix
            The right hand side of the equation to be solved for.  Must have
            the same number of rows as matrix A.
        arbitrary_matrix : Matrix
            If the system is underdetermined (e.g. A has more columns than
            rows), infinite solutions are possible, in terms of an arbitrary
            matrix.  This parameter may be set to a specific matrix to use
            for that purpose; if so, it must be the same shape as x, with as
            many rows as matrix A has columns, and as many columns as matrix
            B.  If left as None, an appropriate matrix containing dummy
            symbols in the form of ``wn_m`` will be used, with n and m being
            row and column position of each symbol.

        Returns
        =======

        x : Matrix
            The matrix that will satisfy ``Ax = B``.  Will have as many rows as
            matrix A has columns, and as many columns as matrix B.

        Examples
        ========

        >>> from sympy import Matrix
        >>> A = Matrix([[1, 2, 3], [4, 5, 6]])
        >>> B = Matrix([7, 8])
        >>> A.pinv_solve(B)
        Matrix([
        [ _w0_0/6 - _w1_0/3 + _w2_0/6 - 55/18],
        [-_w0_0/3 + 2*_w1_0/3 - _w2_0/3 + 1/9],
        [ _w0_0/6 - _w1_0/3 + _w2_0/6 + 59/18]])
        >>> A.pinv_solve(B, arbitrary_matrix=Matrix([0, 0, 0]))
        Matrix([
        [-55/18],
        [   1/9],
        [ 59/18]])

        See Also
        ========

        lower_triangular_solve
        upper_triangular_solve
        gauss_jordan_solve
        cholesky_solve
        diagonal_solve
        LDLsolve
        LUsolve
        QRsolve
        pinv

        Notes
        =====

        This may return either exact solutions or least squares solutions.
        To determine which, check ``A * A.pinv() * B == B``.  It will be
        True if exact solutions exist, and False if only a least-squares
        solution exists.  Be aware that the left hand side of that equation
        may need to be simplified to correctly compare to the right hand
        side.

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Moore-Penrose_pseudoinverse#Obtaining_all_solutions_of_a_linear_system

        """
        from sympy.matrices import eye
        A = self
        A_pinv = self.pinv()
        if arbitrary_matrix is None:
            rows, cols = A.cols, B.cols
            w = symbols('w:{0}_:{1}'.format(rows, cols), cls=Dummy)
            arbitrary_matrix = self.__class__(cols, rows, w).T
        return A_pinv * B + (eye(A.cols) - A_pinv * A) * arbitrary_matrix

    def pinv(self):
        """Calculate the Moore-Penrose pseudoinverse of the matrix.

        The Moore-Penrose pseudoinverse exists and is unique for any matrix.
        If the matrix is invertible, the pseudoinverse is the same as the
        inverse.

        Examples
        ========

        >>> from sympy import Matrix
        >>> Matrix([[1, 2, 3], [4, 5, 6]]).pinv()
        Matrix([
        [-17/18,  4/9],
        [  -1/9,  1/9],
        [ 13/18, -2/9]])

        See Also
        ========

        inv
        pinv_solve

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Moore-Penrose_pseudoinverse

        """
        A = self
        AH = self.H
        if A.is_zero:
            return AH
        try:
            if self.rows >= self.cols:
                return (AH * A).inv() * AH
            else:
                return AH * (A * AH).inv()
        except ValueError:
            pass
        try:
            if self.rows >= self.cols:
                P, D = (AH * A).diagonalize(normalize=True)
                D_pinv = D.applyfunc(lambda x: 0 if _iszero(x) else 1 / x)
                return P * D_pinv * P.H * AH
            else:
                P, D = (A * AH).diagonalize(normalize=True)
                D_pinv = D.applyfunc(lambda x: 0 if _iszero(x) else 1 / x)
                return AH * P * D_pinv * P.H
        except MatrixError:
            raise NotImplementedError('pinv for rank-deficient matrices where diagonalization '
                                      'of A.H*A fails is not supported yet.')

    def print_nonzero(self, symb="X"):
        """Shows location of non-zero entries for fast shape lookup.

        Examples
        ========

        >>> from sympy.matrices import Matrix, eye
        >>> m = Matrix(2, 3, lambda i, j: i*3+j)
        >>> m
        Matrix([
        [0, 1, 2],
        [3, 4, 5]])
        >>> m.print_nonzero()
        [ XX]
        [XXX]
        >>> m = eye(4)
        >>> m.print_nonzero("x")
        [x   ]
        [ x  ]
        [  x ]
        [   x]

        """
        s = []
        for i in range(self.rows):
            line = []
            for j in range(self.cols):
                if self[i, j] == 0:
                    line.append(" ")
                else:
                    line.append(str(symb))
            s.append("[%s]" % ''.join(line))
        print('\n'.join(s))

    def project(self, v):
        """Return the projection of ``self`` onto the line containing ``v``.

        Examples
        ========

        >>> from sympy import Matrix, S, sqrt
        >>> V = Matrix([sqrt(3)/2, S.Half])
        >>> x = Matrix([[1, 0]])
        >>> V.project(x)
        Matrix([[sqrt(3)/2, 0]])
        >>> V.project(-x)
        Matrix([[sqrt(3)/2, 0]])
        """
        return v * (self.dot(v) / v.dot(v))

    def QRdecomposition(self):
        """Return Q, R where A = Q*R, Q is orthogonal and R is upper triangular.

        Examples
        ========

        This is the example from wikipedia:

        >>> from sympy import Matrix
        >>> A = Matrix([[12, -51, 4], [6, 167, -68], [-4, 24, -41]])
        >>> Q, R = A.QRdecomposition()
        >>> Q
        Matrix([
        [ 6/7, -69/175, -58/175],
        [ 3/7, 158/175,   6/175],
        [-2/7,    6/35,  -33/35]])
        >>> R
        Matrix([
        [14,  21, -14],
        [ 0, 175, -70],
        [ 0,   0,  35]])
        >>> A == Q*R
        True

        QR factorization of an identity matrix:

        >>> A = Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1]])
        >>> Q, R = A.QRdecomposition()
        >>> Q
        Matrix([
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]])
        >>> R
        Matrix([
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]])

        See Also
        ========

        cholesky
        LDLdecomposition
        LUdecomposition
        QRsolve
        """
        cls = self.__class__
        mat = self.as_mutable()

        n = mat.rows
        m = mat.cols
        ranked = list()

        if n < m:
            nOrig = n
            n = m
            mat = mat.col_join(mat.zeros(n - nOrig, m))
        else:
            nOrig = n

        Q, R = mat.zeros(n, m), mat.zeros(m)
        for j in range(m):
            tmp = mat[:, j]
            for i in range(j):
                R[i, j] = Q[:, i].dot(mat[:, j])
                tmp -= Q[:, i] * R[i, j]
                tmp.expand()
            R[j, j] = tmp.norm()
            if not R[j, j].is_zero:
                ranked.append(j)
                Q[:, j] = tmp / R[j, j]


        if len(ranked) != 0:
            return (
            cls(Q.extract(range(nOrig), ranked)),
            cls(R.extract(ranked, range(R.cols)))
            )
        else:
            for i in range(Min(nOrig, m)):
                Q[i, i] = 1
            return (
            cls(Q.extract(range(nOrig), range(Min(nOrig, m)))),
            cls(R.extract(range(Min(nOrig, m)), range(R.cols)))
            )

    def QRsolve(self, b):

        Q, R = self.as_mutable().QRdecomposition()
        y = Q.T * b

        x = []
        n = R.rows
        for j in range(n - 1, -1, -1):
            tmp = y[j, :]
            for k in range(j + 1, n):
                tmp -= R[j, k] * x[n - 1 - k]
            x.append(tmp / R[j, j])
        return self._new([row._mat for row in reversed(x)])

    def rank_decomposition(self, iszerofunc=_iszero, simplify=False):
        r"""Returns a pair of matrices (`C`, `F`) with matching rank
        such that `A = C F`.

        Parameters
        ==========

        iszerofunc : Function, optional
            A function used for detecting whether an element can
            act as a pivot.  ``lambda x: x.is_zero`` is used by default.

        simplify : Bool or Function, optional
            A function used to simplify elements when looking for a
            pivot. By default SymPy's ``simplify`` is used.

        Returns
        =======

        (C, F) : Matrices
            `C` and `F` are full-rank matrices with rank as same as `A`,
            whose product gives `A`.

            See Notes for additional mathematical details.

        Examples
        ========

        >>> from sympy.matrices import Matrix
        >>> A = Matrix([
        ...     [1, 3, 1, 4],
        ...     [2, 7, 3, 9],
        ...     [1, 5, 3, 1],
        ...     [1, 2, 0, 8]
        ... ])
        >>> C, F = A.rank_decomposition()
        >>> C
        Matrix([
        [1, 3, 4],
        [2, 7, 9],
        [1, 5, 1],
        [1, 2, 8]])
        >>> F
        Matrix([
        [1, 0, -2, 0],
        [0, 1,  1, 0],
        [0, 0,  0, 1]])
        >>> C * F == A
        True

        Notes
        =====

        Obtaining `F`, an RREF of `A`, is equivalent to creating a
        product

        .. math::
            E_n E_{n-1} ... E_1 A = F

        where `E_n, E_{n-1}, ... , E_1` are the elimination matrices or
        permutation matrices equivalent to each row-reduction step.

        The inverse of the same product of elimination matrices gives
        `C`:

        .. math::
            C = (E_n E_{n-1} ... E_1)^{-1}

        It is not necessary, however, to actually compute the inverse:
        the columns of `C` are those from the original matrix with the
        same column indices as the indices of the pivot columns of `F`.

        References
        ==========

        .. [1] https://en.wikipedia.org/wiki/Rank_factorization

        .. [2] Piziak, R.; Odell, P. L. (1 June 1999).
            "Full Rank Factorization of Matrices".
            Mathematics Magazine. 72 (3): 193. doi:10.2307/2690882

        See Also
        ========

        rref
        """
        (F, pivot_cols) = self.rref(
            simplify=simplify, iszerofunc=iszerofunc, pivots=True)
        rank = len(pivot_cols)

        C = self.extract(range(self.rows), pivot_cols)
        F = F[:rank, :]

        return (C, F)

    def solve_least_squares(self, rhs, method='CH'):
        """Return the least-square fit to the data.

        Parameters
        ==========

        rhs : Matrix
            Vector representing the right hand side of the linear equation.

        method : string or boolean, optional
            If set to ``'CH'``, ``cholesky_solve`` routine will be used.

            If set to ``'LDL'``, ``LDLsolve`` routine will be used.

            If set to ``'QR'``, ``QRsolve`` routine will be used.

            If set to ``'PINV'``, ``pinv_solve`` routine will be used.

            Otherwise, the conjugate of ``self`` will be used to create a system
            of equations that is passed to ``solve`` along with the hint
            defined by ``method``.

        Returns
        =======

        solutions : Matrix
            Vector representing the solution.

        Examples
        ========

        >>> from sympy.matrices import Matrix, ones
        >>> A = Matrix([1, 2, 3])
        >>> B = Matrix([2, 3, 4])
        >>> S = Matrix(A.row_join(B))
        >>> S
        Matrix([
        [1, 2],
        [2, 3],
        [3, 4]])

        If each line of S represent coefficients of Ax + By
        and x and y are [2, 3] then S*xy is:

        >>> r = S*Matrix([2, 3]); r
        Matrix([
        [ 8],
        [13],
        [18]])

        But let's add 1 to the middle value and then solve for the
        least-squares value of xy:

        >>> xy = S.solve_least_squares(Matrix([8, 14, 18])); xy
        Matrix([
        [ 5/3],
        [10/3]])

        The error is given by S*xy - r:

        >>> S*xy - r
        Matrix([
        [1/3],
        [1/3],
        [1/3]])
        >>> _.norm().n(2)
        0.58

        If a different xy is used, the norm will be higher:

        >>> xy += ones(2, 1)/10
        >>> (S*xy - r).norm().n(2)
        1.5

        """
        if method == 'CH':
            return self.cholesky_solve(rhs)
        elif method == 'QR':
            return self.QRsolve(rhs)
        elif method == 'LDL':
            return self.LDLsolve(rhs)
        elif method == 'PINV':
            return self.pinv_solve(rhs)
        else:
            t = self.H
            return (t * self).solve(t * rhs, method=method)

    def solve(self, rhs, method='GJ'):

        if method == 'GJ':
            try:
                soln, param = self.gauss_jordan_solve(rhs)
                if param:
                    raise ValueError("Matrix det == 0; not invertible. "
                    "Try ``self.gauss_jordan_solve(rhs)`` to obtain a parametric solution.")
            except ValueError:
                self.zeros(1).inv()
            return soln
        elif method == 'LU':
            return self.LUsolve(rhs)
        elif method == 'CH':
            return self.cholesky_solve(rhs)
        elif method == 'QR':
            return self.QRsolve(rhs)
        elif method == 'LDL':
            return self.LDLsolve(rhs)
        elif method == 'PINV':
            return self.pinv_solve(rhs)
        else:
            return self.inv(method=method)*rhs

    def table(self, printer, rowstart='[', rowend=']', rowsep='\n',
              colsep=', ', align='right'):
        r"""
        String form of Matrix as a table.

        ``printer`` is the printer to use for on the elements (generally
        something like StrPrinter())

        ``rowstart`` is the string used to start each row (by default '[').

        ``rowend`` is the string used to end each row (by default ']').

        ``rowsep`` is the string used to separate rows (by default a newline).

        ``colsep`` is the string used to separate columns (by default ', ').

        ``align`` defines how the elements are aligned. Must be one of 'left',
        'right', or 'center'.  You can also use '<', '>', and '^' to mean the
        same thing, respectively.

        This is used by the string printer for Matrix.

        Examples
        ========

        >>> from sympy import Matrix
        >>> from sympy.printing.str import StrPrinter
        >>> M = Matrix([[1, 2], [-33, 4]])
        >>> printer = StrPrinter()
        >>> M.table(printer)
        '[  1, 2]\n[-33, 4]'
        >>> print(M.table(printer))
        [  1, 2]
        [-33, 4]
        >>> print(M.table(printer, rowsep=',\n'))
        [  1, 2],
        [-33, 4]
        >>> print('[%s]' % M.table(printer, rowsep=',\n'))
        [[  1, 2],
        [-33, 4]]
        >>> print(M.table(printer, colsep=' '))
        [  1 2]
        [-33 4]
        >>> print(M.table(printer, align='center'))
        [ 1 , 2]
        [-33, 4]
        >>> print(M.table(printer, rowstart='{', rowend='}'))
        {  1, 2}
        {-33, 4}
        """
        if self.rows == 0 or self.cols == 0:
            return '[]'
        res = []
        maxlen = [0] * self.cols
        for i in range(self.rows):
            res.append([])
            for j in range(self.cols):
                s = printer._print(self[i, j])
                res[-1].append(s)
                maxlen[j] = max(len(s), maxlen[j])
        align = {
            'left': 'ljust',
            'right': 'rjust',
            'center': 'center',
            '<': 'ljust',
            '>': 'rjust',
            '^': 'center',
        }[align]
        for i, row in enumerate(res):
            for j, elem in enumerate(row):
                row[j] = getattr(elem, align)(maxlen[j])
            res[i] = rowstart + colsep.join(row) + rowend
        return rowsep.join(res)

    def upper_triangular_solve(self, rhs):
        if not self.is_square:
            raise NonSquareMatrixError("Matrix must be square.")
        if rhs.rows != self.rows:
            raise TypeError("Matrix size mismatch.")
        if not self.is_upper:
            raise TypeError("Matrix is not upper triangular.")
        return self._upper_triangular_solve(rhs)

    def vech(self, diagonal=True, check_symmetry=True):
        """Return the unique elements of a symmetric Matrix as a one column matrix
        by stacking the elements in the lower triangle.

        Arguments:
        diagonal -- include the diagonal cells of ``self`` or not
        check_symmetry -- checks symmetry of ``self`` but not completely reliably

        Examples
        ========

        >>> from sympy import Matrix
        >>> m=Matrix([[1, 2], [2, 3]])
        >>> m
        Matrix([
        [1, 2],
        [2, 3]])
        >>> m.vech()
        Matrix([
        [1],
        [2],
        [3]])
        >>> m.vech(diagonal=False)
        Matrix([[2]])

        See Also
        ========

        vec
        """
        from sympy.matrices import zeros

        c = self.cols
        if c != self.rows:
            raise ShapeError("Matrix must be square")
        if check_symmetry:
            self.simplify()
            if self != self.transpose():
                raise ValueError(
                    "Matrix appears to be asymmetric; consider check_symmetry=False")
        count = 0
        if diagonal:
            v = zeros(c * (c + 1) // 2, 1)
            for j in range(c):
                for i in range(j, c):
                    v[count] = self[i, j]
                    count += 1
        else:
            v = zeros(c * (c - 1) // 2, 1)
            for j in range(c):
                for i in range(j + 1, c):
                    v[count] = self[i, j]
                    count += 1
        return v

@deprecated(
    issue=15109,
    useinstead="from sympy.matrices.common import classof",
    deprecated_since_version="1.3")
def classof(A, B):
    from sympy.matrices.common import classof as classof_
    return classof_(A, B)

@deprecated(
    issue=15109,
    deprecated_since_version="1.3",
    useinstead="from sympy.matrices.common import a2idx")
def a2idx(j, n=None):
    from sympy.matrices.common import a2idx as a2idx_
    return a2idx_(j, n)


def _find_reasonable_pivot(col, iszerofunc=_iszero, simpfunc=_simplify):

    newly_determined = []
    col = list(col)
    if all(isinstance(x, (Float, Integer)) for x in col) and any(
            isinstance(x, Float) for x in col):
        col_abs = [abs(x) for x in col]
        max_value = max(col_abs)
        if iszerofunc(max_value):
            if max_value != 0:
                newly_determined = [(i, 0) for i, x in enumerate(col) if x != 0]
            return (None, None, False, newly_determined)
        index = col_abs.index(max_value)
        return (index, col[index], False, newly_determined)

    possible_zeros = []
    for i, x in enumerate(col):
        is_zero = iszerofunc(x)
        if is_zero == False:
            return (i, x, False, newly_determined)
        possible_zeros.append(is_zero)

    if all(possible_zeros):
        return (None, None, False, newly_determined)

    for i, x in enumerate(col):
        if possible_zeros[i] is not None:
            continue
        simped = simpfunc(x)
        is_zero = iszerofunc(simped)
        if is_zero == True or is_zero == False:
            newly_determined.append((i, simped))
        if is_zero == False:
            return (i, simped, False, newly_determined)
        possible_zeros[i] = is_zero

    if all(possible_zeros):
        return (None, None, False, newly_determined)

    for i, x in enumerate(col):
        if possible_zeros[i] is not None:
            continue
        if x.equals(S.Zero):
            possible_zeros[i] = True
            newly_determined.append((i, S.Zero))

    if all(possible_zeros):
        return (None, None, False, newly_determined)

    i = possible_zeros.index(None)
    return (i, col[i], True, newly_determined)

def _find_reasonable_pivot_naive(col, iszerofunc=_iszero, simpfunc=None):

    indeterminates = []
    for i, col_val in enumerate(col):
        col_val_is_zero = iszerofunc(col_val)
        if col_val_is_zero == False:
            return i, col_val, False, []
        elif col_val_is_zero is None:
            indeterminates.append((i, col_val))

    if len(indeterminates) == 0:
        return None, None, False, []

    if simpfunc is None:
        return indeterminates[0][0], indeterminates[0][1], True, []

    newly_determined = []
    for i, col_val in indeterminates:
        tmp_col_val = simpfunc(col_val)
        if id(col_val) != id(tmp_col_val):
            newly_determined.append((i, tmp_col_val))
            if iszerofunc(tmp_col_val) == False:
                return i, tmp_col_val, False, newly_determined

    return indeterminates[0][0], indeterminates[0][1], True, newly_determined
