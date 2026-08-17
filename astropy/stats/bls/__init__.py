

import warnings

from astropy.timeseries.periodograms.bls import (
    BoxLeastSquares as TimeseriesBoxLeastSquares,
)
from astropy.timeseries.periodograms.bls import (
    BoxLeastSquaresResults as TimeseriesBoxLeastSquaresResults,
)
from astropy.utils.exceptions import AstropyDeprecationWarning

__all__ = ["BoxLeastSquares", "BoxLeastSquaresResults"]


class BoxLeastSquares(TimeseriesBoxLeastSquares):

    def __init__(self, *args, **kwargs):
        warnings.warn(
            "Importing BoxLeastSquares from astropy.stats has been "
            "deprecated and will no longer be supported in future. "
            "Please import this class from the astropy.timeseries "
            "module instead",
            AstropyDeprecationWarning,
        )
        super().__init__(*args, **kwargs)


class BoxLeastSquaresResults(TimeseriesBoxLeastSquaresResults):

    def __init__(self, *args, **kwargs):
        warnings.warn(
            "Importing BoxLeastSquaresResults from astropy.stats has been "
            "deprecated and will no longer be supported in future. "
            "Please import this class from the astropy.timeseries "
            "module instead",
            AstropyDeprecationWarning,
        )
        super().__init__(*args, **kwargs)
