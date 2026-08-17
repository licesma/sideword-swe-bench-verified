---
style: plain
---

## <module>#import:. {lead}
Accessor methods have the same name as plotting methods, so we need a different namespace

## DataArrayPlotAccessor {doc}

    Enables use of xarray.plot functions as attributes on a DataArray.
    For example, DataArray.plot.imshow
    

## DataArrayPlotAccessor.__call__#decorator:functools.wraps {lead}
Should return Any such that the user does not run into problems
with the many possible return values

## DataArrayPlotAccessor.line~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.line~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.line~2#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.line~3#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.step~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.step~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.step~2#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.step~3#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.scatter~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.scatter~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.scatter~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.scatter~3#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.imshow~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.imshow~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.imshow~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.imshow~3#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.contour~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.contour~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.contour~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.contour~3#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.contourf~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.contourf~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.contourf~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.contourf~3#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.pcolormesh~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.pcolormesh~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.pcolormesh~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.pcolormesh~3#param:row {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.surface~1#param:row {trail}
no wrap -> primitive

## DataArrayPlotAccessor.surface~1#param:col {trail}
no wrap -> primitive

## DataArrayPlotAccessor.surface~2#param:col {trail}
wrap -> FacetGrid

## DataArrayPlotAccessor.surface~3#param:row {trail}
wrap -> FacetGrid

## DatasetPlotAccessor {doc}

    Enables use of xarray.plot functions as attributes on a Dataset.
    For example, Dataset.plot.scatter
    

## DatasetPlotAccessor.scatter~1#param:row {trail}
no wrap -> primitive

## DatasetPlotAccessor.scatter~1#param:col {trail}
no wrap -> primitive

## DatasetPlotAccessor.scatter~2#param:col {trail}
wrap -> FacetGrid

## DatasetPlotAccessor.scatter~3#param:row {trail}
wrap -> FacetGrid

## DatasetPlotAccessor.quiver~1#param:col {trail}
no wrap -> primitive

## DatasetPlotAccessor.quiver~1#param:row {trail}
no wrap -> primitive

## DatasetPlotAccessor.quiver~2#param:col {trail}
wrap -> FacetGrid

## DatasetPlotAccessor.quiver~3#param:row {trail}
wrap -> FacetGrid

## DatasetPlotAccessor.streamplot~1#param:col {trail}
no wrap -> primitive

## DatasetPlotAccessor.streamplot~1#param:row {trail}
no wrap -> primitive

## DatasetPlotAccessor.streamplot~2#param:col {trail}
wrap -> FacetGrid

## DatasetPlotAccessor.streamplot~3#param:row {trail}
wrap -> FacetGrid
