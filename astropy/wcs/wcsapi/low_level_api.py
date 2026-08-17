import abc
import os

import numpy as np

__all__ = ["BaseLowLevelWCS", "validate_physical_types"]


class BaseLowLevelWCS(metaclass=abc.ABCMeta):

    @property
    @abc.abstractmethod
    def pixel_n_dim(self):
        pass

    @property
    @abc.abstractmethod
    def world_n_dim(self):
        pass

    @property
    @abc.abstractmethod
    def world_axis_physical_types(self):
        pass

    @property
    @abc.abstractmethod
    def world_axis_units(self):
        pass

    @abc.abstractmethod
    def pixel_to_world_values(self, *pixel_arrays):
        pass

    def array_index_to_world_values(self, *index_arrays):
        return self.pixel_to_world_values(*index_arrays[::-1])

    @abc.abstractmethod
    def world_to_pixel_values(self, *world_arrays):
        pass

    def world_to_array_index_values(self, *world_arrays):
        pixel_arrays = self.world_to_pixel_values(*world_arrays)
        if self.pixel_n_dim == 1:
            pixel_arrays = (pixel_arrays,)
        else:
            pixel_arrays = pixel_arrays[::-1]
        array_indices = tuple(
            np.asarray(np.floor(pixel + 0.5), dtype=np.int_) for pixel in pixel_arrays
        )
        return array_indices[0] if self.pixel_n_dim == 1 else array_indices

    @property
    @abc.abstractmethod
    def world_axis_object_components(self):
        pass

    @property
    @abc.abstractmethod
    def world_axis_object_classes(self):
        pass


    @property
    def array_shape(self):
        if self.pixel_shape is None:
            return None
        else:
            return self.pixel_shape[::-1]

    @property
    def pixel_shape(self):
        return None

    @property
    def pixel_bounds(self):
        return None

    @property
    def pixel_axis_names(self):
        return [""] * self.pixel_n_dim

    @property
    def world_axis_names(self):
        return [""] * self.world_n_dim

    @property
    def axis_correlation_matrix(self):
        return np.ones((self.world_n_dim, self.pixel_n_dim), dtype=bool)

    @property
    def serialized_classes(self):
        return False

    def _as_mpl_axes(self):
        from astropy.visualization.wcsaxes import WCSAxes

        return WCSAxes, {"wcs": self}


UCDS_FILE = os.path.join(os.path.dirname(__file__), "data", "ucds.txt")
with open(UCDS_FILE) as f:
    VALID_UCDS = {x.strip() for x in f.read().splitlines()[1:]}


def validate_physical_types(physical_types):
    for physical_type in physical_types:
        if (
            physical_type is not None
            and physical_type not in VALID_UCDS
            and not physical_type.startswith("custom:")
        ):
            raise ValueError(
                f"'{physical_type}' is not a valid IOVA UCD1+ physical type. It must be"
                " a string specified in the list"
                " (http://www.ivoa.net/documents/latest/UCDlist.html) or if no"
                " matching type exists it can be any string prepended with 'custom:'."
            )
