---
style: plain
---

## <module> {doc}

Nothing here but dictionaries for generating LinearSegmentedColormaps,
and a dictionary of these dictionaries.

Documentation for each is in pyplot.colormaps().  Please update this
with the purpose and type of your colormap if you add data for one here.


## _ch_helper {doc}
Helper function for generating picklable cubehelix color maps.

## _ch_helper#assign:xg {lead}
Apply gamma factor to emphasise low or high intensity values

## _ch_helper#assign:a {lead}
Calculate amplitude and angle of deviation from the black to white
diagonal in the plane of constant perceived intensity.

## cubehelix {doc}

    Return custom data dictionary of (r,g,b) conversion functions, which can be
    used with :func:`register_cmap`, for the cubehelix color scheme.

    Unlike most other color schemes cubehelix was designed by D.A. Green to
    be monotonically increasing in terms of perceived brightness.
    Also, when printed on a black and white postscript printer, the scheme
    results in a greyscale with monotonically increasing brightness.
    This color scheme is named cubehelix because the r,g,b values produced
    can be visualised as a squashed helix around the diagonal in the
    r,g,b color cube.

    For a unit color cube (i.e. 3-D coordinates for r,g,b each in the
    range 0 to 1) the color scheme starts at (r,g,b) = (0,0,0), i.e. black,
    and finishes at (r,g,b) = (1,1,1), i.e. white. For some fraction *x*,
    between 0 and 1, the color is the corresponding grey value at that
    fraction along the black to white diagonal (x,x,x) plus a color
    element. This color element is calculated in a plane of constant
    perceived intensity and controlled by the following parameters.

    Optional keyword arguments:

      =========   =======================================================
      Keyword     Description
      =========   =======================================================
      gamma       gamma factor to emphasise either low intensity values
                  (gamma < 1), or high intensity values (gamma > 1);
                  defaults to 1.0.
      s           the start color; defaults to 0.5 (i.e. purple).
      r           the number of r,g,b rotations in color that are made
                  from the start to the end of the color scheme; defaults
                  to -1.5 (i.e. -> B -> G -> R -> B).
      h           the hue parameter which controls how saturated the
                  colors are. If this parameter is zero then the color
                  scheme is purely a greyscale; defaults to 1.0.
      =========   =======================================================
    

## _g0 {lead}
Gnuplot palette functions

## _Blues_data {lead~1}
34 colormaps based on color specifications and designs
developed by Cynthia Brewer (http://colorbrewer.org).
The ColorBrewer palettes have been included under the terms
of an Apache-stype license (for details, see the file
LICENSE_COLORBREWER in the license directory of the matplotlib
source distribution).

## _Blues_data {lead~2}
RGB values taken from Brewer's Excel sheet, divided by 255

## _Accent_data {lead}
ColorBrewer's qualitative maps, implemented using ListedColormap
for use with mpl.colors.NoNorm

## _gist_earth_data {lead}
The next 7 palettes are from the Yorick scientific visualization package,
an evolution of the GIST package, both by David H. Munro.
They are released under a BSD-like license (see LICENSE_YORICK in
the license directory of the matplotlib source distribution).

Most palette functions have been reduced to simple function descriptions
by Reinier Heeres, since the rgb components were mostly straight lines.
gist_earth_data and gist_ncar_data were simplified by a script and some
manual effort.

## _gist_stern_data#key:red/item:(0.250, 0.027, 0.250)/item:0.250~1 {trail}
(0.2500, 0.250, 0.250),

## _coolwarm_data {lead}
This bipolar color map was generated from CoolWarmFloat33.csv of
"Diverging Color Maps for Scientific Visualization" by Kenneth Moreland.
<http://www.kennethmoreland.com/color-maps/>

## _CMRmap_data {lead}
Implementation of Carey Rappaport's CMRmap.
See `A Color Map for Effective Black-and-White Rendering of Color-Scale
Images' by Carey Rappaport
http://www.mathworks.com/matlabcentral/fileexchange/2662-cmrmap-m

## _wistia_data {lead}
An MIT licensed, colorblind-friendly heatmap from Wistia:
  https://github.com/wistia/heatmap-palette
  http://wistia.com/blog/heatmaps-for-colorblindness

>>> import matplotlib.colors as c
>>> colors = ["#e4ff7a", "#ffe81a", "#ffbd00", "#ffa000", "#fc7f00"]
>>> cm = c.LinearSegmentedColormap.from_list('wistia', colors)
>>> _wistia_data = cm._segmentdata
>>> del _wistia_data['alpha']


## _tab10_data {lead}
Categorical palettes from Vega:
https://github.com/vega/vega/wiki/Scales
(divided by 255)


## _tab10_data#item:(0.12156862745098039, 0.4666666666666667, 0.7058823529411765 )/item:0.12156862745098039 {trail}
1f77b4

## _tab10_data#item:(1.0, 0.4980392156862745, 0.054901960784313725)/item:1.0 {trail}
ff7f0e

## _tab10_data#item:(0.17254901960784313, 0.6274509803921569, 0.17254901960784313 )/item:0.17254901960784313~1 {trail}
2ca02c

## _tab10_data#item:(0.8392156862745098, 0.15294117647058825, 0.1568627450980392 )/item:0.8392156862745098 {trail}
d62728

## _tab10_data#item:(0.5803921568627451, 0.403921568627451, 0.7411764705882353 )/item:0.5803921568627451 {trail}
9467bd

## _tab10_data#item:(0.5490196078431373, 0.33725490196078434, 0.29411764705882354 )/item:0.5490196078431373 {trail}
8c564b

## _tab10_data#item:(0.8901960784313725, 0.4666666666666667, 0.7607843137254902 )/item:0.8901960784313725 {trail}
e377c2

## _tab10_data#item:(0.4980392156862745, 0.4980392156862745, 0.4980392156862745 )/item:0.4980392156862745~1 {trail}
7f7f7f

## _tab10_data#item:(0.7372549019607844, 0.7411764705882353, 0.13333333333333333 )/item:0.7372549019607844 {trail}
bcbd22

## _tab10_data#item:(0.09019607843137255, 0.7450980392156863, 0.8117647058823529)/item:0.09019607843137255 {trail}
17becf

## _tab20_data#item:(0.12156862745098039, 0.4666666666666667, 0.7058823529411765 )/item:0.12156862745098039 {trail}
1f77b4

## _tab20_data#item:(0.6823529411764706, 0.7803921568627451, 0.9098039215686274 )/item:0.6823529411764706 {trail}
aec7e8

## _tab20_data#item:(1.0, 0.4980392156862745, 0.054901960784313725)/item:1.0 {trail}
ff7f0e

## _tab20_data#item:(1.0, 0.7333333333333333, 0.47058823529411764 )/item:1.0 {trail}
ffbb78

## _tab20_data#item:(0.17254901960784313, 0.6274509803921569, 0.17254901960784313 )/item:0.17254901960784313~1 {trail}
2ca02c

## _tab20_data#item:(0.596078431372549, 0.8745098039215686, 0.5411764705882353 )/item:0.596078431372549 {trail}
98df8a

## _tab20_data#item:(0.8392156862745098, 0.15294117647058825, 0.1568627450980392 )/item:0.8392156862745098 {trail}
d62728

## _tab20_data#item:(1.0, 0.596078431372549, 0.5882352941176471 )/item:1.0 {trail}
ff9896

## _tab20_data#item:(0.5803921568627451, 0.403921568627451, 0.7411764705882353 )/item:0.5803921568627451 {trail}
9467bd

## _tab20_data#item:(0.7725490196078432, 0.6901960784313725, 0.8352941176470589 )/item:0.7725490196078432 {trail}
c5b0d5

## _tab20_data#item:(0.5490196078431373, 0.33725490196078434, 0.29411764705882354 )/item:0.5490196078431373 {trail}
8c564b

## _tab20_data#item:(0.7686274509803922, 0.611764705882353, 0.5803921568627451 )/item:0.7686274509803922 {trail}
c49c94

## _tab20_data#item:(0.8901960784313725, 0.4666666666666667, 0.7607843137254902 )/item:0.8901960784313725 {trail}
e377c2

## _tab20_data#item:(0.9686274509803922, 0.7137254901960784, 0.8235294117647058 )/item:0.9686274509803922 {trail}
f7b6d2

## _tab20_data#item:(0.4980392156862745, 0.4980392156862745, 0.4980392156862745 )/item:0.4980392156862745~1 {trail}
7f7f7f

## _tab20_data#item:(0.7803921568627451, 0.7803921568627451, 0.7803921568627451 )/item:0.7803921568627451~1 {trail}
c7c7c7

## _tab20_data#item:(0.7372549019607844, 0.7411764705882353, 0.13333333333333333 )/item:0.7372549019607844 {trail}
bcbd22

## _tab20_data#item:(0.8588235294117647, 0.8588235294117647, 0.5529411764705883 )/item:0.8588235294117647~1 {trail}
dbdb8d

## _tab20_data#item:(0.09019607843137255, 0.7450980392156863, 0.8117647058823529 )/item:0.09019607843137255 {trail}
17becf

## _tab20_data#item:(0.6196078431372549, 0.8549019607843137, 0.8980392156862745)/item:0.6196078431372549 {trail}
9edae5

## _tab20b_data#item:(0.2235294117647059, 0.23137254901960785, 0.4745098039215686 )/item:0.2235294117647059 {trail}
393b79

## _tab20b_data#item:(0.3215686274509804, 0.32941176470588235, 0.6392156862745098 )/item:0.3215686274509804 {trail}
5254a3

## _tab20b_data#item:(0.4196078431372549, 0.43137254901960786, 0.8117647058823529 )/item:0.4196078431372549 {trail}
6b6ecf

## _tab20b_data#item:(0.611764705882353, 0.6196078431372549, 0.8705882352941177 )/item:0.611764705882353 {trail}
9c9ede

## _tab20b_data#item:(0.38823529411764707, 0.4745098039215686, 0.2235294117647059 )/item:0.38823529411764707 {trail}
637939

## _tab20b_data#item:(0.5490196078431373, 0.6352941176470588, 0.3215686274509804 )/item:0.5490196078431373 {trail}
8ca252

## _tab20b_data#item:(0.7098039215686275, 0.8117647058823529, 0.4196078431372549 )/item:0.7098039215686275 {trail}
b5cf6b

## _tab20b_data#item:(0.807843137254902, 0.8588235294117647, 0.611764705882353 )/item:0.807843137254902 {trail}
cedb9c

## _tab20b_data#item:(0.5490196078431373, 0.42745098039215684, 0.19215686274509805)/item:0.5490196078431373 {trail}
8c6d31

## _tab20b_data#item:(0.7411764705882353, 0.6196078431372549, 0.2235294117647059 )/item:0.7411764705882353 {trail}
bd9e39

## _tab20b_data#item:(0.9058823529411765, 0.7294117647058823, 0.3215686274509804 )/item:0.9058823529411765 {trail}
e7ba52

## _tab20b_data#item:(0.9058823529411765, 0.796078431372549, 0.5803921568627451 )/item:0.9058823529411765 {trail}
e7cb94

## _tab20b_data#item:(0.5176470588235295, 0.23529411764705882, 0.2235294117647059 )/item:0.5176470588235295 {trail}
843c39

## _tab20b_data#item:(0.6784313725490196, 0.28627450980392155, 0.2901960784313726 )/item:0.6784313725490196 {trail}
ad494a

## _tab20b_data#item:(0.8392156862745098, 0.3803921568627451, 0.4196078431372549 )/item:0.8392156862745098 {trail}
d6616b

## _tab20b_data#item:(0.9058823529411765, 0.5882352941176471, 0.611764705882353 )/item:0.9058823529411765 {trail}
e7969c

## _tab20b_data#item:(0.4823529411764706, 0.2549019607843137, 0.45098039215686275)/item:0.4823529411764706 {trail}
7b4173

## _tab20b_data#item:(0.6470588235294118, 0.3176470588235294, 0.5803921568627451 )/item:0.6470588235294118 {trail}
a55194

## _tab20b_data#item:(0.807843137254902, 0.42745098039215684, 0.7411764705882353 )/item:0.807843137254902 {trail}
ce6dbd

## _tab20b_data#item:(0.8705882352941177, 0.6196078431372549, 0.8392156862745098 )/item:0.8705882352941177 {trail}
de9ed6

## _tab20c_data#item:(0.19215686274509805, 0.5098039215686274, 0.7411764705882353 )/item:0.19215686274509805 {trail}
3182bd

## _tab20c_data#item:(0.4196078431372549, 0.6823529411764706, 0.8392156862745098 )/item:0.4196078431372549 {trail}
6baed6

## _tab20c_data#item:(0.6196078431372549, 0.792156862745098, 0.8823529411764706 )/item:0.6196078431372549 {trail}
9ecae1

## _tab20c_data#item:(0.7764705882352941, 0.8588235294117647, 0.9372549019607843 )/item:0.7764705882352941 {trail}
c6dbef

## _tab20c_data#item:(0.9019607843137255, 0.3333333333333333, 0.050980392156862744)/item:0.9019607843137255 {trail}
e6550d

## _tab20c_data#item:(0.9921568627450981, 0.5529411764705883, 0.23529411764705882 )/item:0.9921568627450981 {trail}
fd8d3c

## _tab20c_data#item:(0.9921568627450981, 0.6823529411764706, 0.4196078431372549 )/item:0.9921568627450981 {trail}
fdae6b

## _tab20c_data#item:(0.9921568627450981, 0.8156862745098039, 0.6352941176470588 )/item:0.9921568627450981 {trail}
fdd0a2

## _tab20c_data#item:(0.19215686274509805, 0.6392156862745098, 0.32941176470588235 )/item:0.19215686274509805 {trail}
31a354

## _tab20c_data#item:(0.4549019607843137, 0.7686274509803922, 0.4627450980392157 )/item:0.4549019607843137 {trail}
74c476

## _tab20c_data#item:(0.6313725490196078, 0.8509803921568627, 0.6078431372549019 )/item:0.6313725490196078 {trail}
a1d99b

## _tab20c_data#item:(0.7803921568627451, 0.9137254901960784, 0.7529411764705882 )/item:0.7803921568627451 {trail}
c7e9c0

## _tab20c_data#item:(0.4588235294117647, 0.4196078431372549, 0.6941176470588235 )/item:0.4588235294117647 {trail}
756bb1

## _tab20c_data#item:(0.6196078431372549, 0.6039215686274509, 0.7843137254901961 )/item:0.6196078431372549 {trail}
9e9ac8

## _tab20c_data#item:(0.7372549019607844, 0.7411764705882353, 0.8627450980392157 )/item:0.7372549019607844 {trail}
bcbddc

## _tab20c_data#item:(0.8549019607843137, 0.8549019607843137, 0.9215686274509803 )/item:0.8549019607843137~1 {trail}
dadaeb

## _tab20c_data#item:(0.38823529411764707, 0.38823529411764707, 0.38823529411764707 )/item:0.38823529411764707~1 {trail}
636363

## _tab20c_data#item:(0.5882352941176471, 0.5882352941176471, 0.5882352941176471 )/item:0.5882352941176471~1 {trail}
969696

## _tab20c_data#item:(0.7411764705882353, 0.7411764705882353, 0.7411764705882353 )/item:0.7411764705882353~1 {trail}
bdbdbd

## _tab20c_data#item:(0.8509803921568627, 0.8509803921568627, 0.8509803921568627 )/item:0.8509803921568627~1 {trail}
d9d9d9

## datad#key:Accent {lead}
Qualitative
