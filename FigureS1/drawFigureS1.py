# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 15:12:24
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:13:09

import matplotlib.pyplot as plt
from matplotlib_scalebar.scalebar import ScaleBar


class Draw_Figure1_Back:
    def __init__(self):
        # Initialize figure with size 12x5 inches
        self.fig = plt.figure(figsize=(12, 5))
        # Define paths to original photo images
        self.photo_img = [
            "Figure1/Figure1a/imgs/0825-2-28-bottom.tif",
            "Figure1/Figure1a/imgs/0825-2-23-bottom.tif",
            "Figure1/Figure1a/imgs/0904-1-13-bottom.tif",
            "Figure1/Figure1a/imgs/0904-1-18-bottom.tif",
            "Figure1/Figure1a/imgs/0904-2-060-bottom.tif",
        ]
        # Define paths to Voronoi diagram images
        self.voronoi_img = [f"Figure1/Figure1a/voronoi_back/{i}.png" for i in range(5)]
        # Define paths to crystalline structure images
        self.crystalline_img = [
            f"Figure1/Figure1a/crystalline/half_back_{i}.png" for i in range(5)
        ]

    def draw_figurea(self):
        # Get the main figure object
        fig1 = self.fig
        # Create a 3x5 subfigure grid
        subfigs = fig1.subfigures(3, 5)
        # Define pixel sizes for scale bars
        pixels = [90, 85, 66, 61, 55]
        # Define lighting adjustment factors
        lights = [1.0, 1.0, 1.0, 1.0, 0.95]
        from matplotlib.colors import LinearSegmentedColormap

        # Define custom colormap: black to green
        colors = [
            (0, "#000000"),  # Black
            (1.0, "#00FF00"),  # Green
        ]
        cmap = LinearSegmentedColormap.from_list("custom_cmap", colors)

        # Process and display original photo images in the first row
        for i in range(5):
            img = plt.imread(self.photo_img[i])

            subfig = subfigs[0][i]
            subfig = subfigs[0][i]

            # Extract green channel and adjust brightness
            tmp = img[:, ::-1, 1]
            tmp = tmp / tmp.mean() * 50 * lights[i]
            ax = subfig.add_subplot(111)
            # Display image with custom colormap
            ax.imshow(tmp, aspect=1.0, cmap=cmap, vmin=0, vmax=128)
            ax.axis("off")
            # Adjust subplot position
            ax.set_position([0.05, 0.05, 0.9, 0.9])
            from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar

            # Function to add scale bar to image
            def add_sizebar(ax, size):
                asb = AnchoredSizeBar(
                    ax.transData,
                    size,
                    label="",
                    loc="lower right",
                    pad=0.3,
                    borderpad=0,
                    sep=0,
                    size_vertical=10,
                    frameon=False,
                    color="lime",
                )
                ax.add_artist(asb)

            # Add scale bar with specific pixel size
            add_sizebar(ax, pixels[i])

        # Display Voronoi diagram images in the second row
        for i in range(5):
            subfig = subfigs[1][i]
            ax = subfig.add_subplot(111)
            # Load and display Voronoi image, with cropping for image index 1
            if i == 1:
                ax.imshow(plt.imread(self.voronoi_img[i])[50:-50, 50:-50], aspect=1.0)
            else:
                ax.imshow(plt.imread(self.voronoi_img[i]), aspect=1.0)
            ax.axis("off")
            # Adjust subplot position to fill entire subfigure
            ax.set_position([0.0, 0.0, 1.0, 1.0])

        # Function to add labeled scale bar
        def add_sizebar(ax, size):
            asb = AnchoredSizeBar(
                ax.transData,
                size,
                label="5$\\mathrm{\\mu m}$",
                loc="lower right",
                pad=0.3,
                borderpad=0,
                sep=5,
                size_vertical=10,
                frameon=False,
                color="black",
            )
            ax.add_artist(asb)

        # Add labeled scale bar to the last Voronoi image
        add_sizebar(subfigs[1][4].gca(), 180)

        # Display crystalline structure images in the third row
        for i in range(5):
            subfig = subfigs[2][i]
            ax = subfig.add_subplot(111)

            # Load and display crystalline image, with cropping for image index 1
            if i == 1:
                ax.imshow(
                    plt.imread(self.crystalline_img[i])[21:-21, 21:-21], aspect=1.0
                )
            else:
                ax.imshow(plt.imread(self.crystalline_img[i]), aspect=1.0)
            ax.axis("off")
            # Adjust subplot position to fill entire subfigure
            ax.set_position([0.0, 0.0, 1.0, 1.0])

    def get_figure(self):
        # Return the figure object
        return self.fig


if __name__ == "__main__":
    # Create instance and generate figure
    draw_figure = Draw_Figure1_Back()
    fig = draw_figure.get_figure()
    draw_figure.draw_figurea()

    # Save figure with high resolution
<<<<<<< HEAD:Figure1/drawFigureS1.py
    plt.savefig("Figure1/figureS1.png", dpi=600)
=======
    plt.savefig("FigureS1/figureS1.png", dpi=600)
>>>>>>> develop:FigureS1/drawFigureS1.py
