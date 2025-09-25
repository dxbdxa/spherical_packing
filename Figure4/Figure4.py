# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-12 19:55:16
# @Last Modified by:   Xiaobin Dai
<<<<<<< HEAD
# @Last Modified time: 2025-09-25 16:41:47
=======
# @Last Modified time: 2025-09-25 16:59:49
>>>>>>> develop
import json
import sys

import matplotlib.pyplot as plt
import numpy as np
from Figure4b.plot_log_kappa_histogram import LogKappaHistogramPlotter
from Figure4d.figure4d import DeltaEntropyPlotter_eta
from Figure4e.figure4e import DeltaEntropyPlotter_R15
from Figure4f.figure4f import EntropyContributionPlotter_R10
from Figure4g.figure4g import EntropyContributionPlotter_R15
from Figure4h.figure4h import EntropyContributionPlotter_R16
from Figure4i.figure4i import EntropyContributionPlotter_R20


class Figure4:
    def __init__(self):
        self.fig = plt.figure(figsize=(16.3, 15.0))
        self.subfigs = self.fig.subfigures(nrows=3, height_ratios=[1.0, 1.2, 1.0])
        self.subfigs1 = self.subfigs[0]
        self.subfigs2 = self.subfigs[1].subfigures(ncols=2, wspace=0)
        self.subfigs3 = self.subfigs[2].subfigures(
            ncols=6, width_ratios=[0.48, 1.0, 1.0, 1.0, 1.0, 0.16], wspace=0
        )

        self.figure4a_img_path = "Figure4/Figure4a/Figure4a.png"
        self.figure4label_img_path = "Figure4/Figure4f/Figure4label.png"

    def draw_figure4a(self):
        self.figure4a_img = plt.imread(self.figure4a_img_path)

        axes = self.subfigs1.subplots(1, 3, width_ratios=[3, 1, 1])
        ax = axes[0]
        ax.imshow(self.figure4a_img, aspect=1.0)
        ax.axis("off")
        ax.set_position([-0.02, -0.05, 0.653, 1.0])
        axes[1].set_position([0.65, 0.04, 0.130, 0.88])
        axes[2].set_position([0.80, 0.04, 0.130, 0.88])
        ax2 = self.subfigs1.add_subplot(111, position=[0.458, -0.108, 0.05, 0.05])
        ax2.text(0.5, 0.5, "Phonon modes", fontsize=18)
        ax2.axis("off")
        pass

    def draw_figure4b(self):
        pass
        fig = self.subfigs1
        edp = {}
        # 创建绘图器实例
        plotter = LogKappaHistogramPlotter()

        raw_data = json.load(open("Figure4/Figure4b/entropies_data.txt"))
        percentage = np.loadtxt("Figure4/Figure4b/10_1344.txt")
        R = 10.0
        i = 0
        dos = np.zeros(101)
        for Types in ["Icos", "Asym-A1", "Asym-A2", "Asym-B1", "Asym-B2"]:
            log_values = np.array(raw_data[Types][str(R)]["log_values"])
            histo = np.histogram(log_values, bins=101, range=(-6.0, 4.0))
            i += 1
            dos += histo[0] / histo[0].sum() * 1344 * percentage[i]
            pass
        first_key = "1344"
        edp = {
            first_key: {"json_info": {"R": 10.0, "N": 1344}, "log_kappa_histogram": dos}
        }

        second_key = None
        # 绘制曲线
        plotter.plot_log_kappa_histogram(
            edp,
            first_key,
            key2=second_key,  # 添加第二个key
            log_kappa_edge=None,  # 使用默认边缘值
            fig=fig,
        )

    def draw_figure4d(self):
        fig = self.subfigs2[0]
        plotting = DeltaEntropyPlotter_eta()

        plotting.plot_delta_entropy_comparison(
            "Figure4/Figure4d/entropy_IA",
            "Figure4/Figure4d/entropy_IB",
            fig=fig,
        )

    def draw_figure4e(self):
        fig = self.subfigs2[1]
        plotting = DeltaEntropyPlotter_R15()

        plotting.plot_delta_entropy_comparison(
            "/home/zhuguolong/data_res/data_entropy/entropyR15_IA",
            "/home/zhuguolong/data_res/data_entropy/entropyR15_IB",
            fig=fig,
        )

    def draw_figure4f(self):
        fig = self.subfigs3[1]
        # 使用示例
<<<<<<< HEAD
        plotter = EntropyContributionPlotter_R10(
            "~/spherical-packing/dataproc/draw/release/entropy_contribution"
        )

        # 加载数据
        if plotter.load_data():
            # 打印统计信息
            plotter.print_statistics()
            plotter.plot_entropy_bars_per_index("entropy_contribution.png", fig=fig)
=======
        plotter = EntropyContributionPlotter_R10()

        # 加载数据
        if plotter.load_data():
            plotter.plot_entropy_bars_per_index(fig=fig)
>>>>>>> develop

    def draw_figure4g(self):
        fig = self.subfigs3[2]
        # 使用示例
<<<<<<< HEAD
        plotter = EntropyContributionPlotter_R15(
            "~/spherical-packing/dataproc/draw/release/entropy_contribution"
        )

        # 加载数据
        if plotter.load_data():
            # 打印统计信息
            plotter.print_statistics()
            plotter.plot_entropy_bars_per_index("entropy_contribution.png", fig=fig)
=======
        plotter = EntropyContributionPlotter_R15()

        # 加载数据
        if plotter.load_data():
            plotter.plot_entropy_bars_per_index(fig=fig)
>>>>>>> develop

    def draw_figure4h(self):
        fig = self.subfigs3[3]
        # 使用示例
<<<<<<< HEAD
        plotter = EntropyContributionPlotter_R16(
            "~/spherical-packing/dataproc/draw/release/entropy_contribution"
        )

        # 加载数据
        if plotter.load_data():
            # 打印统计信息
            plotter.print_statistics()
            plotter.plot_entropy_bars_per_index("entropy_contribution.png", fig=fig)
=======
        plotter = EntropyContributionPlotter_R16()

        # 加载数据
        if plotter.load_data():
            plotter.plot_entropy_bars_per_index(fig=fig)
>>>>>>> develop

    def draw_figure4i(self):
        fig = self.subfigs3[4]
        # 使用示例
<<<<<<< HEAD
        plotter = EntropyContributionPlotter_R20(
            "~/spherical-packing/dataproc/draw/release/entropy_contribution"
        )

        # 加载数据
        if plotter.load_data():
            # 打印统计信息
            plotter.print_statistics()
            plotter.plot_entropy_bars_per_index("entropy_contribution.png", fig=fig)

    # def draw_legend(self):
    #     fig = self.subfigs3[4]
    #     ax = fig.add_subplot(111, position=[0.977, 0.98, 0.1, 0.1])

    #     rg1 = ax.fill_between(
    #         [],
    #         [],
    #         [],
    #         label="Global defect entropy",
    #         color="red",
    #         alpha=0.1,
    #         edgecolor="none",
    #     )
    #     rg2 = ax.fill_between(
    #         [],
    #         [],
    #         [],
    #         label="Local defect entropy",
    #         color="green",
    #         alpha=0.1,
    #         edgecolor="none",
    #     )
    #     rg3 = ax.fill_between(
    #         [],
    #         [],
    #         [],
    #         label="Vibrational entropy",
    #         color="blue",
    #         alpha=0.1,
    #         edgecolor="none",
    #     )

    #     legend2 = ax.legend(
    #         handles=[rg3, rg2, rg1],
    #         ncol=3,
    #         loc=1,
    #         fontsize=18,
    #         frameon=False,
    #         bbox_to_anchor=(0.5, 0.47, 0.5, 0.5),
    #     )
    #     ax.add_artist(legend2)
    #     ax.axis("off")

    # def draw_figure_label(self):
    #     self.figure4a_img = plt.imread(self.figure4label_img_path)

    #     ax = self.subfigs3[0].add_subplot(111)
    #     ax.imshow(self.figure4a_img)
    #     ax.axis("off")
    #     ax.set_aspect(1.0)
    #     ax.set_position([0.66, 0.04, 0.38, 1])

    #     ax2 = self.subfigs3[0].add_subplot(111)
    #     ax2.set_position([0.60, 0.73, 0.4, 0.2])
    #     ax2.text(0.0, 0.0, "Asym-B2", fontdict={"fontsize": 14})
    #     ax2.axis("off")

    #     ax3 = self.subfigs3[0].add_subplot(111)
    #     ax3.set_position([0.600, 0.54, 0.4, 0.2])
    #     ax3.text(0.0, 0.0, "Asym-B1", fontdict={"fontsize": 14})
    #     ax3.axis("off")

    #     ax3 = self.subfigs3[0].add_subplot(111)
    #     ax3.set_position([0.60, 0.35, 0.4, 0.2])
    #     ax3.text(0.0, 0.0, "Asym-A2", fontdict={"fontsize": 14})
    #     ax3.axis("off")

    #     ax3 = self.subfigs3[0].add_subplot(111)
    #     ax3.set_position([0.60, 0.16, 0.4, 0.2])
    #     ax3.text(0.0, 0.0, "Asym-A1", fontdict={"fontsize": 14})
    #     ax3.axis("off")
    #     pass

    # def draw_labels(self):
    #     fontsize = 36
    #     position1 = [0.029, 0.92, 0.0, 0.05]
    #     ax = self.subfigs1.add_subplot(position=position1)
    #     ax.axis("off")
    #     ax.text(
    #         0.5,
    #         0.5,
    #         "a",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )

    #     position2l = [0.47, 0.92, 0.0, 0.05]
    #     ax2a = self.subfigs1.add_subplot(position=position2l)
    #     ax2a.axis("off")
    #     ax2a.text(
    #         0.5,
    #         0.5,
    #         "b",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )
    #     position2 = [0.605, 0.92, 0.0, 0.05]
    #     ax2 = self.subfigs1.add_subplot(position=position2)
    #     ax2.axis("off")
    #     ax2.text(
    #         0.5,
    #         0.5,
    #         "c",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )
    #     position3 = [0.06, 0.85, 0.0, 0.05]
    #     ax3 = self.subfigs2[0].add_subplot(position=position3)
    #     ax3.axis("off")
    #     ax3.text(
    #         0.5,
    #         0.5,
    #         "d",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )
    #     position4 = [0.04, 0.85, 0.0, 0.05]
    #     ax4 = self.subfigs2[1].add_subplot(position=position4)
    #     ax4.axis("off")
    #     ax4.text(
    #         0.5,
    #         0.5,
    #         "e",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )

    #     position5 = [0.25, 1.0, 0.0, 0.05]
    #     ax5 = self.subfigs3[0].add_subplot(position=position5)
    #     ax5.axis("off")
    #     ax5.text(
    #         0.5,
    #         0.5,
    #         "f",
    #         fontsize=fontsize,
    #         fontdict={"weight": "bold"},
    #         ha="center",
    #         va="center",
    #     )
=======
        plotter = EntropyContributionPlotter_R20()

        # 加载数据
        if plotter.load_data():
            plotter.plot_entropy_bars_per_index(fig=fig)

    def draw_legend(self):
        fig = self.subfigs3[4]
        ax = fig.add_subplot(111, position=[0.977, 0.98, 0.1, 0.1])

        rg1 = ax.fill_between(
            [],
            [],
            [],
            label="Global defect entropy",
            color="red",
            alpha=0.1,
            edgecolor="none",
        )
        rg2 = ax.fill_between(
            [],
            [],
            [],
            label="Local defect entropy",
            color="green",
            alpha=0.1,
            edgecolor="none",
        )
        rg3 = ax.fill_between(
            [],
            [],
            [],
            label="Vibrational entropy",
            color="blue",
            alpha=0.1,
            edgecolor="none",
        )

        legend2 = ax.legend(
            handles=[rg3, rg2, rg1],
            ncol=3,
            loc=1,
            fontsize=18,
            frameon=False,
            bbox_to_anchor=(0.5, 0.47, 0.5, 0.5),
        )
        ax.add_artist(legend2)
        ax.axis("off")

    def draw_figure_label(self):
        self.figure4a_img = plt.imread(self.figure4label_img_path)

        ax = self.subfigs3[0].add_subplot(111)
        ax.imshow(self.figure4a_img)
        ax.axis("off")
        ax.set_aspect(1.0)
        ax.set_position([0.66, 0.04, 0.38, 1])

        ax2 = self.subfigs3[0].add_subplot(111)
        ax2.set_position([0.60, 0.73, 0.4, 0.2])
        ax2.text(0.0, 0.0, "Asym-B2", fontdict={"fontsize": 14})
        ax2.axis("off")

        ax3 = self.subfigs3[0].add_subplot(111)
        ax3.set_position([0.600, 0.54, 0.4, 0.2])
        ax3.text(0.0, 0.0, "Asym-B1", fontdict={"fontsize": 14})
        ax3.axis("off")

        ax3 = self.subfigs3[0].add_subplot(111)
        ax3.set_position([0.60, 0.35, 0.4, 0.2])
        ax3.text(0.0, 0.0, "Asym-A2", fontdict={"fontsize": 14})
        ax3.axis("off")

        ax3 = self.subfigs3[0].add_subplot(111)
        ax3.set_position([0.60, 0.16, 0.4, 0.2])
        ax3.text(0.0, 0.0, "Asym-A1", fontdict={"fontsize": 14})
        ax3.axis("off")
        pass

    def draw_labels(self):
        fontsize = 36
        position1 = [0.029, 0.92, 0.0, 0.05]
        ax = self.subfigs1.add_subplot(position=position1)
        ax.axis("off")
        ax.text(
            0.5,
            0.5,
            "a",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )

        position2l = [0.47, 0.92, 0.0, 0.05]
        ax2a = self.subfigs1.add_subplot(position=position2l)
        ax2a.axis("off")
        ax2a.text(
            0.5,
            0.5,
            "b",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )
        position2 = [0.605, 0.92, 0.0, 0.05]
        ax2 = self.subfigs1.add_subplot(position=position2)
        ax2.axis("off")
        ax2.text(
            0.5,
            0.5,
            "c",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )
        position3 = [0.06, 0.85, 0.0, 0.05]
        ax3 = self.subfigs2[0].add_subplot(position=position3)
        ax3.axis("off")
        ax3.text(
            0.5,
            0.5,
            "d",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )
        position4 = [0.04, 0.85, 0.0, 0.05]
        ax4 = self.subfigs2[1].add_subplot(position=position4)
        ax4.axis("off")
        ax4.text(
            0.5,
            0.5,
            "e",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )

        position5 = [0.25, 1.0, 0.0, 0.05]
        ax5 = self.subfigs3[0].add_subplot(position=position5)
        ax5.axis("off")
        ax5.text(
            0.5,
            0.5,
            "f",
            fontsize=fontsize,
            fontdict={"weight": "bold"},
            ha="center",
            va="center",
        )
>>>>>>> develop


if __name__ == "__main__":
    figure4 = Figure4()
    figure4.draw_figure4a()
    figure4.draw_figure4b()
    figure4.draw_figure4d()
    figure4.draw_figure4e()
    figure4.draw_figure4f()
    figure4.draw_figure4g()
    figure4.draw_figure4h()
    figure4.draw_figure4i()
<<<<<<< HEAD
    # figure4.draw_figure_label()
    # figure4.draw_labels()
    # figure4.draw_legend()
    # plt.savefig("Figure4/figure4.png", dpi=600)
    plt.show()
=======
    figure4.draw_figure_label()
    figure4.draw_labels()
    figure4.draw_legend()
    plt.savefig("Figure4/figure4.png", dpi=600)
>>>>>>> develop
