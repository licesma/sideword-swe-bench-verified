
from collections import defaultdict
from functools import partial

import numpy as np
from matplotlib import rcParams
from matplotlib.artist import Artist
from matplotlib.axes import Axes, subplot_class_factory
from matplotlib.transforms import Affine2D, Bbox, Transform

from astropy.coordinates import BaseCoordinateFrame, SkyCoord
from astropy.utils import minversion
from astropy.utils.compat.optional_deps import HAS_PIL
from astropy.wcs import WCS
from astropy.wcs.wcsapi import BaseHighLevelWCS, BaseLowLevelWCS

from .coordinates_map import CoordinatesMap
from .frame import RectangularFrame, RectangularFrame1D
from .transforms import CoordinateTransform
from .utils import get_coord_meta, transform_contour_set_inplace
from .wcsapi import IDENTITY, transform_coord_meta_from_wcs

__all__ = ["WCSAxes", "WCSAxesSubplot"]

VISUAL_PROPERTIES = ["facecolor", "edgecolor", "linewidth", "alpha", "linestyle"]


class _WCSAxesArtist(Artist):

    def draw(self, renderer, *args, **kwargs):
        self.axes.draw_wcsaxes(renderer)


class WCSAxes(Axes):

    def __init__(
        self,
        fig,
        *args,
        wcs=None,
        transform=None,
        coord_meta=None,
        transData=None,
        slices=None,
        frame_class=None,
        **kwargs,
    ):

        super().__init__(fig, *args, **kwargs)
        self._bboxes = []

        if frame_class is not None:
            self.frame_class = frame_class
        elif wcs is not None and (
            wcs.pixel_n_dim == 1 or (slices is not None and "y" not in slices)
        ):
            self.frame_class = RectangularFrame1D
        else:
            self.frame_class = RectangularFrame

        if transData is not None:
            self.transData = transData

        self.reset_wcs(
            wcs=wcs, slices=slices, transform=transform, coord_meta=coord_meta
        )
        self._hide_parent_artists()
        self.format_coord = self._display_world_coords
        self._display_coords_index = 0
        fig.canvas.mpl_connect("key_press_event", self._set_cursor_prefs)
        self.patch = self.coords.frame.patch
        self._wcsaxesartist = _WCSAxesArtist()
        self.add_artist(self._wcsaxesartist)
        self._drawn = False

    def _display_world_coords(self, x, y):
        if not self._drawn:
            return ""

        if self._display_coords_index == -1:
            return f"{x} {y} (pixel)"

        pixel = np.array([x, y])

        coords = self._all_coords[self._display_coords_index]

        world = coords._transform.transform(np.array([pixel]))[0]

        coord_strings = []
        for idx, coord in enumerate(coords):
            if coord.coord_index is not None:
                coord_strings.append(
                    coord.format_coord(world[coord.coord_index], format="ascii")
                )

        coord_string = " ".join(coord_strings)

        if self._display_coords_index == 0:
            system = "world"
        else:
            system = f"world, overlay {self._display_coords_index}"

        coord_string = f"{coord_string} ({system})"

        return coord_string

    def _set_cursor_prefs(self, event, **kwargs):
        if event.key == "w":
            self._display_coords_index += 1
            if self._display_coords_index + 1 > len(self._all_coords):
                self._display_coords_index = -1

    def _hide_parent_artists(self):
        for s in self.spines.values():
            s.set_visible(False)

        self.xaxis.set_visible(False)
        if self.frame_class is not RectangularFrame1D:
            self.yaxis.set_visible(False)

    def imshow(self, X, *args, **kwargs):
        origin = kwargs.pop("origin", "lower")

        if origin is None:
            origin = "lower"
        elif origin == "upper":
            raise ValueError("Cannot use images with origin='upper' in WCSAxes.")

        if HAS_PIL:
            from PIL.Image import Image

            if minversion("PIL", "9.1"):
                from PIL.Image import Transpose

                FLIP_TOP_BOTTOM = Transpose.FLIP_TOP_BOTTOM
            else:
                from PIL.Image import FLIP_TOP_BOTTOM

            if isinstance(X, Image) or hasattr(X, "getpixel"):
                X = X.transpose(FLIP_TOP_BOTTOM)

        return super().imshow(X, *args, origin=origin, **kwargs)

    def contour(self, *args, **kwargs):

        transform = kwargs.pop("transform", None)

        cset = super().contour(*args, **kwargs)

        if transform is not None:
            transform = transform - self.transData
            transform_contour_set_inplace(cset, transform)

        return cset

    def contourf(self, *args, **kwargs):

        transform = kwargs.pop("transform", None)

        cset = super().contourf(*args, **kwargs)

        if transform is not None:
            transform = transform - self.transData
            transform_contour_set_inplace(cset, transform)

        return cset

    def _transform_plot_args(self, *args, **kwargs):
        if isinstance(args[0], (SkyCoord, BaseCoordinateFrame)):
            frame0 = args[0]
            if isinstance(frame0, SkyCoord):
                frame0 = frame0.frame

            native_frame = self._transform_pixel2world.frame_out
            frame0 = frame0.transform_to(native_frame)

            plot_data = []
            for coord in self.coords:
                if coord.coord_type == "longitude":
                    plot_data.append(frame0.spherical.lon.to_value(coord.coord_unit))
                elif coord.coord_type == "latitude":
                    plot_data.append(frame0.spherical.lat.to_value(coord.coord_unit))
                else:
                    raise NotImplementedError(
                        "Coordinates cannot be plotted with this "
                        "method because the WCS does not represent longitude/latitude."
                    )

            if "transform" in kwargs.keys():
                raise TypeError(
                    "The 'transform' keyword argument is not allowed,"
                    " as it is automatically determined by the input coordinate frame."
                )

            transform = self.get_transform(native_frame)
            kwargs.update({"transform": transform})

            args = tuple(plot_data) + args[1:]

        return args, kwargs

    def plot_coord(self, *args, **kwargs):
        args, kwargs = self._transform_plot_args(*args, **kwargs)

        return super().plot(*args, **kwargs)

    def scatter_coord(self, *args, **kwargs):
        args, kwargs = self._transform_plot_args(*args, **kwargs)

        return super().scatter(*args, **kwargs)

    def reset_wcs(self, wcs=None, slices=None, transform=None, coord_meta=None):
        if wcs is None and transform is None:
            self.wcs = IDENTITY

        else:
            if wcs is not None:
                if isinstance(wcs, WCS):
                    wcs.wcs.set()

                if isinstance(wcs, BaseHighLevelWCS):
                    wcs = wcs.low_level_wcs

            self.wcs = wcs

        if hasattr(self, "coords"):
            previous_frame = {
                "path": self.coords.frame._path,
                "color": self.coords.frame.get_color(),
                "linewidth": self.coords.frame.get_linewidth(),
            }
        else:
            previous_frame = {"path": None}

        if self.wcs is not None:
            transform, coord_meta = transform_coord_meta_from_wcs(
                self.wcs, self.frame_class, slices=slices
            )

        self.coords = CoordinatesMap(
            self,
            transform=transform,
            coord_meta=coord_meta,
            frame_class=self.frame_class,
            previous_frame_path=previous_frame["path"],
        )

        self._transform_pixel2world = transform

        if previous_frame["path"] is not None:
            self.coords.frame.set_color(previous_frame["color"])
            self.coords.frame.set_linewidth(previous_frame["linewidth"])

        self._all_coords = [self.coords]

        for ind, pos in enumerate(
            coord_meta.get("default_axislabel_position", ["b", "l"])
        ):
            self.coords[ind].set_axislabel_position(pos)

        for ind, pos in enumerate(
            coord_meta.get("default_ticklabel_position", ["b", "l"])
        ):
            self.coords[ind].set_ticklabel_position(pos)

        for ind, pos in enumerate(
            coord_meta.get("default_ticks_position", ["bltr", "bltr"])
        ):
            self.coords[ind].set_ticks_position(pos)

        if rcParams["axes.grid"]:
            self.grid()

    def draw_wcsaxes(self, renderer):
        if not self.axison:
            return

        self._bboxes = []
        ticklabels_bbox = defaultdict(partial(defaultdict, list))

        visible_ticks = []

        for coords in self._all_coords:
            coords.frame.update()
            for coord in coords:
                coord._draw_grid(renderer)

        for coords in self._all_coords:
            for coord in coords:
                coord._draw_ticks(
                    renderer,
                    bboxes=self._bboxes,
                    ticklabels_bbox=ticklabels_bbox[coord],
                )
                visible_ticks.extend(coord.ticklabels.get_visible_axes())

        for coords in self._all_coords:
            for coord in coords:
                coord._draw_axislabels(
                    renderer,
                    bboxes=self._bboxes,
                    ticklabels_bbox=ticklabels_bbox,
                    visible_ticks=visible_ticks,
                )

        self.coords.frame.draw(renderer)

    def draw(self, renderer, **kwargs):
        for coords in self._all_coords:
            for coord in coords:
                coord._clear_grid_contour()

        locator = self.get_axes_locator()
        if locator:
            pos = locator(self, renderer)
            self.apply_aspect(pos)
        else:
            self.apply_aspect()

        if self._axisbelow is True:
            self._wcsaxesartist.set_zorder(0.5)
        elif self._axisbelow is False:
            self._wcsaxesartist.set_zorder(2.5)
        else:
            self._wcsaxesartist.set_zorder(1.5)

        self.coords.frame._update_patch_path()

        super().draw(renderer, **kwargs)

        self._drawn = True

    def set_xlabel(self, xlabel=None, labelpad=1, loc=None, **kwargs):
        if xlabel is None:
            xlabel = kwargs.pop("label", None)
            if xlabel is None:
                raise TypeError(
                    "set_xlabel() missing 1 required positional argument: 'xlabel'"
                )
        for coord in self.coords:
            if (
                "b" in coord.axislabels.get_visible_axes()
                or "h" in coord.axislabels.get_visible_axes()
            ):
                coord.set_axislabel(xlabel, minpad=labelpad, **kwargs)
                break

    def set_ylabel(self, ylabel=None, labelpad=1, loc=None, **kwargs):
        if ylabel is None:
            ylabel = kwargs.pop("label", None)
            if ylabel is None:
                raise TypeError(
                    "set_ylabel() missing 1 required positional argument: 'ylabel'"
                )

        if self.frame_class is RectangularFrame1D:
            return super().set_ylabel(ylabel, labelpad=labelpad, **kwargs)

        for coord in self.coords:
            if (
                "l" in coord.axislabels.get_visible_axes()
                or "c" in coord.axislabels.get_visible_axes()
            ):
                coord.set_axislabel(ylabel, minpad=labelpad, **kwargs)
                break

    def get_xlabel(self):
        for coord in self.coords:
            if (
                "b" in coord.axislabels.get_visible_axes()
                or "h" in coord.axislabels.get_visible_axes()
            ):
                return coord.get_axislabel()

    def get_ylabel(self):
        if self.frame_class is RectangularFrame1D:
            return super().get_ylabel()

        for coord in self.coords:
            if (
                "l" in coord.axislabels.get_visible_axes()
                or "c" in coord.axislabels.get_visible_axes()
            ):
                return coord.get_axislabel()

    def get_coords_overlay(self, frame, coord_meta=None):
        if isinstance(frame, WCS):
            transform, coord_meta = transform_coord_meta_from_wcs(
                frame, self.frame_class
            )
        else:
            transform = self._get_transform_no_transdata(frame)

        if coord_meta is None:
            coord_meta = get_coord_meta(frame)

        coords = CoordinatesMap(
            self,
            transform=transform,
            coord_meta=coord_meta,
            frame_class=self.frame_class,
        )

        self._all_coords.append(coords)

        coords[0].set_axislabel_position("t")
        coords[1].set_axislabel_position("r")
        coords[0].set_ticklabel_position("t")
        coords[1].set_ticklabel_position("r")

        self.overlay_coords = coords

        return coords

    def get_transform(self, frame):
        return self._get_transform_no_transdata(frame).inverted() + self.transData

    def _get_transform_no_transdata(self, frame):
        if isinstance(frame, (BaseLowLevelWCS, BaseHighLevelWCS)):
            if isinstance(frame, BaseHighLevelWCS):
                frame = frame.low_level_wcs

            transform, coord_meta = transform_coord_meta_from_wcs(
                frame, self.frame_class
            )
            transform_world2pixel = transform.inverted()

            if self._transform_pixel2world.frame_out == transform_world2pixel.frame_in:
                return self._transform_pixel2world + transform_world2pixel

            else:
                return (
                    self._transform_pixel2world
                    + CoordinateTransform(
                        self._transform_pixel2world.frame_out,
                        transform_world2pixel.frame_in,
                    )
                    + transform_world2pixel
                )

        elif isinstance(frame, str) and frame == "pixel":
            return Affine2D()

        elif isinstance(frame, Transform):
            return self._transform_pixel2world + frame

        else:
            if isinstance(frame, str) and frame == "world":
                return self._transform_pixel2world

            else:
                coordinate_transform = CoordinateTransform(
                    self._transform_pixel2world.frame_out, frame
                )

                if coordinate_transform.same_frames:
                    return self._transform_pixel2world
                else:
                    return self._transform_pixel2world + coordinate_transform

    def get_tightbbox(self, renderer, *args, **kwargs):

        if not self.get_visible():
            return

        self.draw_wcsaxes(renderer)
        bb = [b for b in self._bboxes if b and (b.width != 0 or b.height != 0)]
        bb.append(super().get_tightbbox(renderer, *args, **kwargs))

        if bb:
            _bbox = Bbox.union(bb)
            return _bbox
        else:
            return self.get_window_extent(renderer)

    def grid(self, b=None, axis="both", *, which="major", **kwargs):
        if not hasattr(self, "coords"):
            return

        if which != "major":
            raise NotImplementedError(
                "Plotting the grid for the minor ticks is not supported."
            )

        if axis == "both":
            self.coords.grid(draw_grid=b, **kwargs)
        elif axis == "x":
            self.coords[0].grid(draw_grid=b, **kwargs)
        elif axis == "y":
            self.coords[1].grid(draw_grid=b, **kwargs)
        else:
            raise ValueError("axis should be one of x/y/both")

    def tick_params(self, axis="both", **kwargs):
        if not hasattr(self, "coords"):
            return

        if axis == "both":
            for pos in ("bottom", "left", "top", "right"):
                if pos in kwargs:
                    raise ValueError(f"Cannot specify {pos}= when axis='both'")
                if "label" + pos in kwargs:
                    raise ValueError(f"Cannot specify label{pos}= when axis='both'")

            for coord in self.coords:
                coord.tick_params(**kwargs)

        elif axis in self.coords:
            self.coords[axis].tick_params(**kwargs)

        elif axis in ("x", "y") and self.frame_class is RectangularFrame:
            spine = "b" if axis == "x" else "l"

            for coord in self.coords:
                if spine in coord.axislabels.get_visible_axes():
                    coord.tick_params(**kwargs)




class WCSAxesSubplot(subplot_class_factory(WCSAxes)):

    pass
