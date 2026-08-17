---
style: plain
---

## build_parser#assign:args/item:"-no-visitor" {lead}
for now, not generating these as latex2sympy did not use them

## build_parser#for:path in (glob.glob(os.path.join(output_dir, "LaTeX*.*")) or glob.glob(os.path.join(output_dir, "latex*.*")) {lead}
Handle case insensitive file systems. If the files are already
generated, they will be written to latex* but LaTeX*.* won't match them.

## build_parser#for:path in (glob.glob(os.path.join(output_dir, "LaTeX*.*")) or glob.glob(os.path.join(output_dir, "latex*.*"))/if:not path.endswith(".py") {lead}
Remove files ending in .interp or .tokens as they are not needed.
