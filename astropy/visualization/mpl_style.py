

from ..utils import minversion

MATPLOTLIB_GE_1_5 = minversion('matplotlib', '1.5')

__all__ = ['astropy_mpl_style_1', 'astropy_mpl_style']

astropy_mpl_style_1 = {
    'lines.linewidth': 1.7,
    'lines.antialiased': True,

    'patch.linewidth': 1.0,
    'patch.facecolor': '#348ABD',
    'patch.edgecolor': '#CCCCCC',
    'patch.antialiased': True,

    'image.cmap': 'gist_heat',
    'image.origin': 'upper',

    'font.size': 12.0,

    'axes.facecolor': '#FFFFFF',
    'axes.edgecolor': '#AAAAAA',
    'axes.linewidth': 1.0,
    'axes.grid': True,
    'axes.titlesize': 'x-large',
    'axes.labelsize': 'large',
    'axes.labelcolor': 'k',
    'axes.axisbelow': True,

    'xtick.major.size': 0,
    'xtick.minor.size': 0,
    'xtick.major.pad': 6,
    'xtick.minor.pad': 6,
    'xtick.color': '#565656',
    'xtick.direction': 'in',
    'ytick.major.size': 0,
    'ytick.minor.size': 0,
    'ytick.major.pad': 6,
    'ytick.minor.pad': 6,
    'ytick.color': '#565656',
    'ytick.direction': 'in',

    'legend.fancybox': True,
    'legend.loc': 'best',

    'figure.figsize': [8, 6],
    'figure.facecolor': '1.0',
    'figure.edgecolor': '0.50',
    'figure.subplot.hspace': 0.5,

    'savefig.dpi': 72,
}
color_cycle = ['#348ABD',
               '#7A68A6',
               '#A60628',
               '#467821',
               '#CF4457',
               '#188487',
               '#E24A33']

if MATPLOTLIB_GE_1_5:
    from cycler import cycler
    astropy_mpl_style_1['axes.prop_cycle'] = cycler('color', color_cycle)
else:
    astropy_mpl_style_1['axes.color_cycle'] = color_cycle

astropy_mpl_style = astropy_mpl_style_1
"""The most recent version of the astropy plotting style."""
