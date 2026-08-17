---
style: plain
---

## <module> {doc}
Script to update CI environment files and associated lock files.

To run it you need to be in the root folder of the scikit-learn repo:
python build_tools/update_environments_and_lock_files.py

Two scenarios where this script can be useful:
- make sure that the latest versions of all the dependencies are used in the CI.
  We can run this script regularly and open a PR with the changes to the lock
  files. This workflow will eventually be automated with a bot in the future.
- bump minimum dependencies in sklearn/_min_dependencies.py. Running this
  script will update both the CI environment files and associated lock files.
  You can then open a PR with the changes.
- pin some packages to an older version by adding them to the
  default_package_constraints variable. This is useful when regressions are
  introduced in our dependencies, this has happened for example with pytest 7
  and coverage 6.3.

Environments are conda environment.yml or pip requirements.txt. Lock files are
conda-lock lock files or pip-compile requirements.txt.

pip requirements.txt are used when we install some dependencies (e.g. numpy and
scipy) with apt-get and the rest of the dependencies (e.g. pytest and joblib)
with pip.

To run this script you need:
- conda-lock. The version should match the one used in the CI in
  sklearn/_min_dependencies.py
- pip-tools



## default_package_constraints#key:pytest-xdist {lead}
XXX: pin pytest-xdist to workaround:
https://github.com/pytest-dev/pytest-xdist/issues/840

## conda_build_metadata_list#item:{ "build_name": "pylatest_conda_mkl_no_openmp", "folder": "build_tools/azure", "platform": "osx-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "blas": "[build=mkl]", "numpy": "1.22", "coverage": "6.2", }, }/key:conda_dependencies {lead}
TODO work-around to get cython>=0.29.33 via PyPi until it is in conda defaults
See: https://github.com/ContinuumIO/anaconda-issues/issues/13120

## conda_build_metadata_list#item:{ "build_name": "pylatest_conda_mkl_no_openmp", "folder": "build_tools/azure", "platform": "osx-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "blas": "[build=mkl]", "numpy": "1.22", "coverage": "6.2", }, }/key:pip_dependencies {lead}
TODO work-around to get cython>=0.29.33 via PyPi until it is in conda defaults
See: https://github.com/ContinuumIO/anaconda-issues/issues/13120

## conda_build_metadata_list#item:{ "build_name": "pylatest_conda_mkl_no_openmp", "folder": "build_tools/azure", "platform": "osx-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "blas": "[build=mkl]", "numpy": "1.22", "coverage": "6.2", }, }/key:package_constraints/key:numpy {lead}
2022-06-09 currently mamba install 1.23 and scipy 1.7 which
should be compatible but actually are not. This pin can be
removed when scipy 1.8 is available in conda defaults channel.
For more details, see
https://github.com/scikit-learn/scikit-learn/pull/24363#issuecomment-1236927660
and https://github.com/scipy/scipy/issues/16964

## conda_build_metadata_list#item:{ "build_name": "pylatest_conda_mkl_no_openmp", "folder": "build_tools/azure", "platform": "osx-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "blas": "[build=mkl]", "numpy": "1.22", "coverage": "6.2", }, }/key:package_constraints/key:coverage {lead}
XXX: coverage is temporary pinned to 6.2 because 6.3 is not
fork-safe and 6.4 is not available yet (July 2022) in conda
defaults channel. For more details, see:
https://github.com/nedbat/coveragepy/issues/1310

## conda_build_metadata_list#item:{ "build_name": "py38_conda_defaults_openblas", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "python": "3.8", "blas": "[build=openblas]", "numpy": "min", "scipy": "min", "matplotlib": "min", "threadpoolctl": "2.2.0", "coverage": "6.2", }, }/key:conda_dependencies {lead}
TODO work-around to get cython>=0.29.33 via PyPi until it is in conda defaults
See: https://github.com/ContinuumIO/anaconda-issues/issues/13120

## conda_build_metadata_list#item:{ "build_name": "py38_conda_defaults_openblas", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "python": "3.8", "blas": "[build=openblas]", "numpy": "min", "scipy": "min", "matplotlib": "min", "threadpoolctl": "2.2.0", "coverage": "6.2", }, }/key:pip_dependencies {lead}
TODO work-around to get cython>=0.29.33 via PyPi until it is in conda defaults
See: https://github.com/ContinuumIO/anaconda-issues/issues/13120

## conda_build_metadata_list#item:{ "build_name": "py38_conda_defaults_openblas", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": remove_from(common_dependencies, ["cython"]) + ["ccache"], "pip_dependencies": ["cython"], "package_constraints": { "python": "3.8", "blas": "[build=openblas]", "numpy": "min", "scipy": "min", "matplotlib": "min", "threadpoolctl": "2.2.0", "coverage": "6.2", }, }/key:package_constraints/key:coverage {lead}
XXX: coverage is temporary pinned to 6.2 because 6.3 is not
fork-safe and 6.4 is not available yet (July 2022) in conda
defaults channel. For more details, see:
https://github.com/nedbat/coveragepy/issues/1310

## conda_build_metadata_list#item:{ "build_name": "pylatest_pip_openblas_pandas", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": ["python", "ccache", "sphinx"], "pip_dependencies": remove_from(common_dependencies, ["python", "blas"]) + remove_from(docstring_test_dependencies, ["sphinx"]) + ["lightgbm", "scikit-image"], "package_constraints": { "python": "3.9", }, }/key:conda_dependencies {lead}
sphinx in conda_dependencies as a temporary work-around for
https://github.com/conda-incubator/conda-lock/issues/309

## conda_build_metadata_list#item:{ "build_name": "pylatest_pip_scipy_dev", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": ["python", "ccache", "sphinx"], "pip_dependencies": remove_from( common_dependencies, [ "python", "blas", "matplotlib", "pyamg", "numpy", "scipy", "pandas", "cython", "joblib", "pillow", ], ) + ["pooch"] + remove_from(docstring_test_dependencies, ["sphinx"]) + ["python-dateutil"], }/key:conda_dependencies {lead}
sphinx in conda_dependencies as a temporary work-around for
https://github.com/conda-incubator/conda-lock/issues/309

## conda_build_metadata_list#item:{ "build_name": "pylatest_pip_scipy_dev", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": ["python", "ccache", "sphinx"], "pip_dependencies": remove_from( common_dependencies, [ "python", "blas", "matplotlib", "pyamg", "numpy", "scipy", "pandas", "cython", "joblib", "pillow", ], ) + ["pooch"] + remove_from(docstring_test_dependencies, ["sphinx"]) + ["python-dateutil"], } {lead~1}
all the dependencies below have a development version
installed in the CI, so they can be removed from the
environment.yml

## conda_build_metadata_list#item:{ "build_name": "pylatest_pip_scipy_dev", "folder": "build_tools/azure", "platform": "linux-64", "channel": "defaults", "conda_dependencies": ["python", "ccache", "sphinx"], "pip_dependencies": remove_from( common_dependencies, [ "python", "blas", "matplotlib", "pyamg", "numpy", "scipy", "pandas", "cython", "joblib", "pillow", ], ) + ["pooch"] + remove_from(docstring_test_dependencies, ["sphinx"]) + ["python-dateutil"], } {lead~2}
python-dateutil is a dependency of pandas and pandas is removed from
the environment.yml. Adding python-dateutil so it is pinned

## conda_build_metadata_list#item:{ "build_name": "doc", "folder": "build_tools/circle", "platform": "linux-64", "channel": "conda-forge", "conda_dependencies": common_dependencies_without_coverage + [ "scikit-image", "seaborn", "memory_profiler", "compilers", "sphinx", "sphinx-gallery", "numpydoc", "sphinx-prompt", "plotly", "pooch", ], "pip_dependencies": ["sphinxext-opengraph"], "package_constraints": { "python": "3.9", "sphinx": "6.0.0", }, }/key:package_constraints/key:sphinx {lead}
XXX: sphinx > 6.0 does not correctly generate searchindex.js

## pip_build_metadata_list#item:{ "build_name": "debian_atlas_32bit", "folder": "build_tools/azure", "pip_dependencies": ["cython", "joblib", "threadpoolctl", "pytest"], "package_constraints": { "joblib": "min", "threadpoolctl": "2.2.0", "pytest": "min", }, "python_version": "3.9.2", }/key:package_constraints/key:pytest {post}
no pytest-xdist because it causes issue on 32bit

## pip_build_metadata_list#item:{ "build_name": "debian_atlas_32bit", "folder": "build_tools/azure", "pip_dependencies": ["cython", "joblib", "threadpoolctl", "pytest"], "package_constraints": { "joblib": "min", "threadpoolctl": "2.2.0", "pytest": "min", }, "python_version": "3.9.2", }/key:python_version {lead}
same Python version as in debian-32 build

## pip_build_metadata_list#item:{ "build_name": "ubuntu_atlas", "folder": "build_tools/azure", "pip_dependencies": [ "cython", "joblib", "threadpoolctl", "pytest", "pytest-xdist", ], "package_constraints": {"joblib": "min", "threadpoolctl": "min"}, "python_version": "3.8.5", }/key:python_version {lead}
Ubuntu 20.04 has 3.8.2 but only 3.8.5 is available for osx-arm64 on
conda-forge. Chosing 3.8.5 so that this script can be run locally on
osx-arm64 machines. This should not matter for pining versions with
pip-compile

## write_pip_lock_file#assign:environment_name {post}
To make sure that the Python used to create the pip lock file is the same
as the one used during the CI build where the lock file is used, we first
create a conda environment with the correct Python version and
pip-compile and run pip-compile in this environment

## check_conda_lock_version#assign:expected_conda_lock_version {lead}
Check that the installed conda-lock version is consistent with _min_dependencies.
