---
style: plain
---

## extras_require#key::sys_platform=="win32" {lead}
Environment Marker works for wheel 0.24 or later

## extras_require#key:test/item:'typed_ast' {trail}
for py35-37

## cmdclass {lead}
Provide a "compile_catalog" command that also creates the translated
JavaScript files if Babel is available.

## compile_catalog_plusjs {doc}

        An extended command that writes all message strings that occur in
        JavaScript files to a JavaScript file along with the .mo file.

        Unfortunately, babel's setup command isn't built very extensible, so
        most of the run() code is duplicated here.
        
