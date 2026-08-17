---
style: plain
---

## <module> {doc}

=======================================
Custom hillshading in a 3D surface plot
=======================================

Demonstrates using custom hillshading in a 3D surface plot.


## <module>#import:mpl_toolkits.mplot3d {lead}
This import registers the 3D projection, but is otherwise unused.

## <module>#with:cbook.get_sample_data('jacksboro_fault_dem.npz') as file, np.load(file) {lead}
Load and format data

## <module>#assign:fig, ax {lead}
Set up plot

## rgb {lead}
To use a custom hillshading mode, override the built-in shading and pass
in the rgb colors of the shaded surface calculated from "shade".
