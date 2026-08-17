---
style: plain
---

## <module>#if:len(sys.argv) == 3 and sys.argv[1] == '--astropy-root'/else/if:len(sys.argv) > 1 {lead}
Make sure we don't allow any arguments to be passed - some tests call
sys.executable which becomes this script when producing a pyinstaller
bundle, but we should just error in this case since this is not the
regular Python interpreter.

## pos {lead}
NOTE: we can't simply use
test_root = root.replace('astropy', 'astropy_tests')
as we only want to change the one which is for the module, so instead
we search for the last occurrence and replace that.

## <module>#for:root, dirnames, files in os.walk(os.path.join(ROOT, 'astropy'))/for:dirname in dirnames {lead}
Copy over the astropy 'tests' directories and their contents

## <module>#for:root, dirnames, files in os.walk(os.path.join(ROOT, 'astropy'))/for:dirname in dirnames/if:dirname == 'tests' and not root.endswith('astropy') {lead}
We only copy over 'tests' directories, but not astropy/tests (only
astropy/tests/tests) since that is not just a directory with tests.

## init_filename {lead}
Create empty __init__.py files so that 'astropy_tests' still
behaves like a single package, otherwise pytest gets confused
by the different conftest.py files.

## <module>#for:root, dirnames, files in os.walk(os.path.join(ROOT, 'astropy'))/for:file in files {lead}
Copy over all conftest.py files

## <module>#with:open(os.path.join('astropy_tests', '__init__.py'), 'w') {lead}
Add the top-level __init__.py file

## <module>#call:os.remove~1 {lead}
Remove test file that tries to import all sub-packages at collection time

## <module>#call:shutil.rmtree {lead}
Remove convolution tests for now as there are issues with the loading of the C extension.
FIXME: one way to fix this would be to migrate the convolution C extension away from using
ctypes and using the regular extension mechanism instead.

## <module>#call:os.remove~5 {lead}
FIXME: PIL minversion check does not work

## <module>#call:os.remove~7 {lead}
FIXME: The following tests rely on the fully qualified name of classes which
don't seem to be the same.

## <module>#call:shutil.copy2 {lead}
Copy the top-level conftest.py

## <module>#call:matplotlib.use {lead}
matplotlib hook in pyinstaller 5.0 and later no longer collects every backend, see
https://github.com/pyinstaller/pyinstaller/issues/6760

## SKIP_TESTS {lead}
We skip a few tests, which are generally ones that rely on explicitly
checking the name of the current module (which ends up starting with
astropy_tests rather than astropy).

## <module>#call:sys.exit {lead}
Run the tests!
