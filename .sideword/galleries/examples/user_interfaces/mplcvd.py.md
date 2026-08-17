---
style: numpy
---

## <module> {doc}

mplcvd -- an example of figure hook
===================================

To use this hook, ensure that this module is in your ``PYTHONPATH``, and set
``rcParams["figure.hooks"] = ["mplcvd:setup"]``.  This hook depends on
the ``colorspacious`` third-party module.


## _get_color_filter {doc}

    Given a color filter name, create a color filter function.

    Parameters
    ----------
    name : str
        The color filter name, one of the following:

        - ``"none"``: ...
        - ``"greyscale"``: Convert the input to luminosity.
        - ``"deuteranopia"``: Simulate the most common form of red-green
          colorblindness.
        - ``"protanopia"``: Simulate a rarer form of red-green colorblindness.
        - ``"tritanopia"``: Simulate the rare form of blue-yellow
          colorblindness.

        Color conversions use `colorspacious`_.

    Returns
    -------
    callable
        A color filter function that has the form:

        def filter(input: np.ndarray[M, N, D])-> np.ndarray[M, N, D]

        where (M, N) are the image dimensions, and D is the color depth (3 for
        RGB, 4 for RGBA). Alpha is passed through unchanged and otherwise
        ignored.
    

## _setup_gtk#if:Gtk.check_version(3, 6, 0) is None {lead}
The type of menu is progressively downgraded depending on GTK version.

## _setup_qt#try/assign:QActionGroup {trail}
Qt6

## _setup_qt#try/except:AttributeError/assign:QActionGroup {trail}
Qt5

## _setup_qt#call:button.setIcon {lead}
FIXME: _icon needs public API.

## _setup_tk#call:tb._Spacer {trail}
FIXME: _Spacer needs public API.

## _setup_tk#call:tb._set_image_for_button {lead}
FIXME: _set_image_for_button needs public API (perhaps like _icon).

## _setup_wx#assign:tool/arg:tb._icon(str(Path(__file__).parent / "images/eye.png")) {lead}
FIXME: _icon needs public API.

## _setup_wx#assign:tool/arg:kind {lead}
FIXME: ITEM_DROPDOWN is not supported on macOS.

## <module>#if:__name__ == '__main__'/with:cbook.get_sample_data('grace_hopper.jpg') {lead}
A sample image
