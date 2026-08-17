---
style: plain
---

## DDM {doc}
Dense matrix based on polys domain elements

    This is a list subclass and is a wrapper for a list of lists that supports
    basic matrix arithmetic +, -, *, **.
    

## DDM.add {doc}
a + b

## DDM.sub {doc}
a - b

## DDM.neg {doc}
-a

## DDM.matmul {doc}
a @ b (matrix product)

## DDM.rref {doc}
Reduced-row echelon form of a and list of pivots

## DDM.det {doc}
Determinant of a

## DDM.inv {doc}
Inverse of a

## DDM.lu {doc}
L, U decomposition of a

## DDM.lu_solve {doc}
x where a*x = b

## DDM.charpoly {doc}
Coefficients of characteristic polynomial of a

## DDM.is_zero_matrix {doc}

        Says whether this matrix has all zero entries.
        

## DDM.is_upper {doc}

        Says whether this matrix is upper-triangular. True can be returned
        even if the matrix is not square.
        

## DDM.is_lower {doc}

        Says whether this matrix is lower-triangular. True can be returned
        even if the matrix is not square.
        
