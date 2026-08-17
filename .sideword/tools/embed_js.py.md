---
style: plain
---

## <module> {doc}

Script to embed JavaScript dependencies in mpl.js.


## Package#arg:[ 'name', 'source', 'license']/item:'name' {lead}
The package to embed, in some form that `npm install` can use.

## Package#arg:[ 'name', 'source', 'license']/item:'source' {lead}
The path to the source file within the package to embed.

## Package#arg:[ 'name', 'source', 'license']/item:'license' {lead}
The path to the license file within the package to embed.

## JAVASCRIPT_PACKAGES {lead}
The list of packages to embed, in some form that `npm install` can use.

## JAVASCRIPT_PACKAGES#item:Package('@jsxtools/resize-observer', 'index.js', 'LICENSE.md') {lead}
Polyfill/ponyfill for ResizeObserver.

## MPLJS_MAGIC_HEADER {lead}
This is the magic line that must exist in mpl.js, after which the embedded
JavaScript will be appended.

## safe_name {doc}

    Make *name* safe to use as a JavaScript variable name.
    

## prep_package#if:not source.exists()~1/try {lead}
Exact version should already be saved in package.json, so we use
--no-save here.

## <module>#if:__name__ == '__main__'/if:len(sys.argv) > 1 {lead}
Write the mpl.js file.
