---
style: plain
---

## configuration#assign:pyx_templates {lead}
generate files from a template

## configuration#for:pyxfiles in pyx_templates/if:os.path.exists(outfile) and os.stat(pyxfiles).st_mtime < os.stat(outfile).st_mtime {lead}
if .pyx.tp is not updated, no need to output .pyx
