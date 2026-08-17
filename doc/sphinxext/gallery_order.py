
from sphinx_gallery.sorting import ExplicitOrder

explicit_order_folders = [
                          '../examples/lines_bars_and_markers',
                          '../examples/images_contours_and_fields',
                          '../examples/subplots_axes_and_figures',
                          '../examples/statistics',
                          '../examples/pie_and_polar_charts',
                          '../examples/text_labels_and_annotations',
                          '../examples/pyplots',
                          '../examples/color',
                          '../examples/shapes_and_collections',
                          '../examples/style_sheets',
                          '../examples/axes_grid1',
                          '../examples/axisartist',
                          '../examples/showcase',
                          '../tutorials/introductory',
                          '../tutorials/intermediate',
                          '../tutorials/advanced',
                          '../plot_types/basic',
                          '../plot_types/arrays',
                          '../plot_types/stats',
                          '../plot_types/unstructured',
                          '../plot_types/3D',
                          'UNSORTED',
                          '../examples/userdemo',
                          '../tutorials/provisional',
                          ]


class MplExplicitOrder(ExplicitOrder):
    def __call__(self, item):
        if item in self.ordered_list:
            return f"{self.ordered_list.index(item):04d}"
        else:
            return f"{self.ordered_list.index('UNSORTED'):04d}{item}"


list_all = [
    "quick_start", "pyplot", "images", "lifecycle", "customizing",
    "artists", "legend_guide", "color_cycle",
    "constrainedlayout_guide", "tight_layout_guide",
    "text_intro", "text_props",
    "colors",

    "color_demo",
    "pie_features", "pie_demo2",

    "plot", "scatter_plot", "bar", "stem", "step", "fill_between",
    "imshow", "pcolormesh", "contour", "contourf",
    "barbs", "quiver", "streamplot",
    "hist_plot", "boxplot_plot", "errorbar_plot", "violin",
    "eventplot", "hist2d", "hexbin", "pie",
    "tricontour", "tricontourf", "tripcolor", "triplot",
    "spines", "spine_placement_demo", "spines_dropped",
    "multiple_yaxis_with_spines", "centered_spines_with_arrows",
    ]
explicit_subsection_order = [item + ".py" for item in list_all]


class MplExplicitSubOrder:
    def __init__(self, src_dir):
        self.src_dir = src_dir
        self.ordered_list = explicit_subsection_order

    def __call__(self, item):
        if item in self.ordered_list:
            return "{:04d}".format(self.ordered_list.index(item))
        else:
            return "zzz" + item


sectionorder = MplExplicitOrder(explicit_order_folders)
subsectionorder = MplExplicitSubOrder
