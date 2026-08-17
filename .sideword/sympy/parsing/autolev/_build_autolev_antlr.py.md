---
style: plain
---

## build_parser#for:path in (glob.glob(os.path.join(output_dir, "Autolev*.*")) or glob.glob(os.path.join(output_dir, "autolev*.*")) {lead}
Handle case insensitive file systems. If the files are already
generated, they will be written to autolev* but Autolev*.* won't match them.

## build_parser#for:path in (glob.glob(os.path.join(output_dir, "Autolev*.*")) or glob.glob(os.path.join(output_dir, "autolev*.*"))/if:not path.endswith(".py") {lead}
Remove files ending in .interp or .tokens as they are not needed.
