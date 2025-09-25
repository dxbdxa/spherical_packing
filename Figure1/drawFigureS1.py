import matplotlib.pyplot as plt
from matplotlib_scalebar.scalebar import ScaleBar


class Draw_Figure1_Back:
    def __init__(self):
        self.fig = plt.figure(figsize=(12, 5))
        self.photo_img = [
            "Figure1/Figure1a/imgs/0825-2-28-bottom.tif",
            "Figure1/Figure1a/imgs/0825-2-23-bottom.tif",
            "Figure1/Figure1a/imgs/0904-1-13-bottom.tif",
            "Figure1/Figure1a/imgs/0904-1-18-bottom.tif",
            "Figure1/Figure1a/imgs/0904-2-060-bottom.tif",
        ]
        self.voronoi_img = [f"Figure1/Figure1a/voronoi_back/{i}.png" for i in range(5)]

        self.crystalline_img = [
            f"Figure1/Figure1a/crystalline/half_back_{i}.png" for i in range(5)
        ]

    def draw_figurea(self):
        fig1 = self.fig
        subfigs = fig1.subfigures(3, 5)
        pixels = [90, 85, 66, 61, 55]
        lights = [1.0, 1.0, 1.0, 1.0, 0.95]
        from matplotlib.colors import LinearSegmentedColormap

        colors = [
            (0, "#000000"),  # 红色
            (1.0, "#00FF00"),  # 绿色
        ]  # 蓝色
        cmap = LinearSegmentedColormap.from_list("custom_cmap", colors)
        for i in range(5):
            img = plt.imread(self.photo_img[i])

            subfig = subfigs[0][i]
            subfig = subfigs[0][i]

            tmp = img[:, ::-1, 1]
            tmp = tmp / tmp.mean() * 50 * lights[i]
            ax = subfig.add_subplot(111)
            ax.imshow(tmp, aspect=1.0, cmap=cmap, vmin=0, vmax=128)
            ax.axis("off")
            ax.set_position([0.05, 0.05, 0.9, 0.9])
            from mpl_toolkits.axes_grid1.anchored_artists import AnchoredSizeBar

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

            add_sizebar(ax, pixels[i])

        for i in range(5):
            subfig = subfigs[1][i]
            ax = subfig.add_subplot(111)
            if i == 1:
                ax.imshow(plt.imread(self.voronoi_img[i])[50:-50, 50:-50], aspect=1.0)
            else:
                ax.imshow(plt.imread(self.voronoi_img[i]), aspect=1.0)
            ax.axis("off")
            ax.set_position([0.0, 0.0, 1.0, 1.0])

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

        add_sizebar(subfigs[1][4].gca(), 180)

        for i in range(5):
            subfig = subfigs[2][i]
            ax = subfig.add_subplot(111)

            if i == 1:
                ax.imshow(
                    plt.imread(self.crystalline_img[i])[21:-21, 21:-21], aspect=1.0
                )
            else:
                ax.imshow(plt.imread(self.crystalline_img[i]), aspect=1.0)
            ax.axis("off")
            ax.set_position([0.0, 0.0, 1.0, 1.0])

    def get_figure(self):
        return self.fig


if __name__ == "__main__":
    draw_figure = Draw_Figure1_Back()
    fig = draw_figure.get_figure()
    draw_figure.draw_figurea()

    plt.savefig("Figure1/figureS1.png", dpi=600)
