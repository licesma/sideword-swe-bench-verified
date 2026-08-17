---
style: plain
---

## <module> {doc}
Utility for testing presence and usability of .pxd files in the installation

Usage:
------
python check_pxd_in_installation.py path/to/install_dir/of/scikit-learn


## <module>#with:tempfile.TemporaryDirectory()/with:open(tmpdir / "tst.pyx", "w") {lead}
A cython test file which cimports all modules corresponding to found
pxd files.
e.g. sklearn/tree/_utils.pxd becomes `cimport sklearn.tree._utils`

## <module>#with:tempfile.TemporaryDirectory()/with:open(tmpdir / "setup_tst.py", "w") {lead}
A basic setup file to build the test file.
We set the language to c++ and we use numpy.get_include() because
some modules require it.
