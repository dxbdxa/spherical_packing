# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 15:03:42
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:12:50

import matplotlib.pyplot as plt
from Figure1c.geopaircorr import GeoPairCorr
from matplotlib.colors import LinearSegmentedColormap
from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar


class Draw_Figure1:
    def __init__(self):
        self.fig = plt.figure(figsize=(12, 10.5))
        self.subfig = self.fig.subfigures(2, 1, height_ratios=[1.5, 1])
        self.subfig2 = self.subfig[1].subfigures(1, 2)

        self.scheme_img = "Figure1/Figure1b/Figure1b.png"
        self.photo_img = [
            "Figure1/Figure1a/imgs/0825-2-28-top.tif",
            "Figure1/Figure1a/imgs/0825-2-23-top.tif",
            "Figure1/Figure1a/imgs/0904-1-13-top.tif",
            "Figure1/Figure1a/imgs/0904-1-18-top.tif",
            "Figure1/Figure1a/imgs/0904-2-060-top.tif",
        ]
        self.voronoi_img = [f"Figure1/Figure1a/voronoi_front/{i}.png" for i in range(5)]
        self.crystalline_img = [
            f"Figure1/Figure1a/crystalline/half_front_{i}.png" for i in range(5)
        ]
        self.pixels = [90, 85, 66, 61, 55]
        self.lights = [0.9, 1.0, 1.0, 1.0, 1.0]
        self.colors = [
            (0, "#000000"),  # Black
            (1.0, "#00FF00"),  # Green
        ]
        self.cmap = LinearSegmentedColormap.from_list("custom_cmap", self.colors)

    def draw_figurea(self):
        fig1 = self.subfig[0]
        subfigs = fig1.subfigures(3, 5)

        # Draw first row of images
        self._draw_photo_row(subfigs[0])

        # Draw second row of images
        self._draw_voronoi_row(subfigs[1])

        # Draw third row of images
        self._draw_crystalline_row(subfigs[2])

        # Add label "a"
        ax2 = fig1.add_subplot(position=[-0.012, 0.95, 0.05, 0.05])
        ax2.axis("off")
        ax2.text(
            0.5,
            0.5,
            "a",
            fontsize=20,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
            color="k",
            zorder=100,
        )

    def _draw_photo_row(self, subfig_row):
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

        for i in range(5):
            try:
                img = plt.imread(self.photo_img[i])
            except Exception as e:
                print(f"Failed to load image {self.photo_img[i]}: {e}")
                continue

            subfig = subfig_row[i]
            tmp = img[:, ::-1, 1]
            tmp = tmp / tmp.mean() * 50 * self.lights[i]
            ax = subfig.add_subplot(111)
            ax.imshow(tmp, aspect=1.0, cmap=self.cmap, vmin=0, vmax=128)
            ax.axis("off")
            ax.set_position([0.05, 0.05, 0.9, 0.9])
            add_sizebar(ax, self.pixels[i])

    def _draw_voronoi_row(self, subfig_row):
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

        for i in range(5):
            try:
                img = plt.imread(self.voronoi_img[i])
            except Exception as e:
                print(f"Failed to load image {self.voronoi_img[i]}: {e}")
                continue

            subfig = subfig_row[i]
            ax = subfig.add_subplot(111)
            if i == 1:
                ax.imshow(img[50:-50, 50:-50], aspect=1.0)
            else:
                ax.imshow(img, aspect=1.0)
            ax.axis("off")
            ax.set_position([0.0, 0.0, 1.0, 1.0])

        add_sizebar(subfig_row[4].gca(), 180)

    def _draw_crystalline_row(self, subfig_row):
        for i in range(5):
            try:
                img = plt.imread(self.crystalline_img[i])
            except Exception as e:
                print(f"Failed to load image {self.crystalline_img[i]}: {e}")
                continue

            subfig = subfig_row[i]
            ax = subfig.add_subplot(111)
            if i == 1:
                ax.imshow(img[21:-21, 21:-21], aspect=1.0)
            else:
                ax.imshow(img, aspect=1.0)
            ax.axis("off")
            ax.set_position([0.0, 0.0, 1.0, 1.0])

    def draw_figureb(self):
        subfig = self.subfig2[0]
        ax = subfig.add_subplot(111)
        ax.set_position([0.075, 0.15, 0.82, 0.8])
        try:
            ax.imshow(plt.imread(self.scheme_img), aspect=1.0)
        except Exception as e:
            print(f"Failed to load scheme image {self.scheme_img}: {e}")
        ax.axis("off")
        ax2 = self.subfig2[0].add_subplot(position=[0.0, 0.9, 0.05, 0.05])
        ax2.axis("off")
        ax2.text(
            0.5,
            0.5,
            "b",
            fontsize=20,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )

    def draw_figurec(self, xyz_files):
        gpc = GeoPairCorr()
        try:
            r_vals, avg_g_r, std_g_r = gpc.batch_defect_geodesic_pair_correlation(
                xyz_files, bin_count=20
            )
            gpc.plot_defect_geodesic_pair_correlation(
                r_vals, avg_g_r, fig=self.subfig2[1]
            )
        except Exception as e:
            print(f"Failed to process GeoPairCorr: {e}")

        ax2 = self.subfig2[1].add_subplot(position=[-0.05, 0.9, 0.05, 0.05])
        ax2.axis("off")
        ax2.text(
            0.5,
            0.5,
            "c",
            fontsize=20,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )

    def get_figure(self):
        return self.fig


if __name__ == "__main__":
    draw_figure = Draw_Figure1()
    filelist = [f"Figure1/rawdata/{i}.xyz" for i in range(5)]
    fig = draw_figure.get_figure()
    draw_figure.draw_figurea()
    draw_figure.draw_figureb()
    draw_figure.draw_figurec(filelist)
    plt.savefig("Figure1/figure1.png", dpi=600)
    # plt.show()
