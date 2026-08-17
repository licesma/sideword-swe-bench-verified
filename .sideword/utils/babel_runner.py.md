---
style: plain
---

## <module> {doc}
Run babel for translations.

Usage:

babel_runner.py extract
    Extract messages from the source code and update the ".pot" template file.

babel_runner.py update
    Update all language catalogues in "sphinx/locale/<language>/LC_MESSAGES"
    with the current messages in the template file.

babel_runner.py compile
    Compile the ".po" catalogue files to ".mo" and ".js" files.


## METHOD_MAP#item:('**.py', extract_python) {lead}
Extraction from Python source files

## METHOD_MAP#item:('**/templates/latex/**.tex_t', extract_jinja2) {lead}
Extraction from Jinja2 template files

## METHOD_MAP#item:('**/themes/**.html', extract_jinja2) {lead}
Extraction from Jinja2 HTML templates

## METHOD_MAP#item:('**/themes/**.xml', extract_jinja2) {lead}
Extraction from Jinja2 XML templates

## METHOD_MAP#item:('**.js', extract_javascript) {lead}
Extraction from JavaScript files

## OPTIONS_MAP#key:**.py {lead}
Extraction from Python source files

## OPTIONS_MAP#key:**/templates/latex/**.tex_t {lead}
Extraction from Jinja2 template files

## OPTIONS_MAP#key:**/themes/**.html {lead}
Extraction from Jinja2 HTML templates

## run_extract {doc}
Message extraction function.

## run_extract#with:open('sphinx/__init__.py', encoding='utf-8')/for:line in f.read().splitlines()/if:line.startswith('__version__ = ')/assign:sphinx_version {lead}
remove prefix; strip whitespace; remove quotation marks

## run_update {doc}
Catalog merging command.

## run_compile {doc}

    Catalog compilation command.

    An extended command that writes all message strings that occur in
    JavaScript files to a JavaScript file along with the .mo file.

    Unfortunately, babel's setup command isn't built very extensible, so
    most of the run() code is duplicated here.
    

## run_compile#for:locale in os.listdir(directory)/with:open(js_file, 'wb')/call:outfile.write {lead}
to ensure lines end with ``\n`` rather than ``\r\n``:
