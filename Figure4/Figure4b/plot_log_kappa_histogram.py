# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-03 17:20:26
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:25:48
import os
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.append("/home/zhuguolong/spherical-packing")


class LogKappaHistogramPlotter:
    """
    用于绘制log_kappa直方图数据的类
    """

    def __init__(self):
        """
        初始化 LogKappaHistogramPlotter 类
        """
        # 可调参数移到初始化部分
        self.plot_params = {
            "figure": {"figsize": (5, 5)},  # 修改图形尺寸为更适合水平排列的比例
            "font_sizes": {
                "axis_label": 18,
                "title": 18,
                "tick_label": 16,
                "legend": 14,
            },
            "line_styles": {
                "histogram": {"color": "red", "linewidth": 2},
                "histogram2": {"color": "red", "linewidth": 2},  # 添加第二个曲线样式
                "reference": {
                    "color": "k",
                    "linestyle": "--",
                    "linewidth": 1,
                    "alpha": 0.7,
                },
            },
            "grid": {"alpha": 0.3},
            "fill_regions": {
                "region1": {"alpha": 0.1, "color": "r"},
                "region2": {"alpha": 0.1, "color": "g"},
                "region3": {"alpha": 0.1, "color": "b"},
            },
            "axis_limits": {
                "histogram": {"xlim": (0, 100), "ylim": (-4.5, 4.0)},
                "cumulative": {"xlim": (-0.5, 0), "ylim": (-4.5, 4.0)},
            },
        }

    def plot_log_kappa_histogram(
        self, proc_data, key, key2=None, log_kappa_edge=None, save_path=None, fig=None
    ):
        """
        绘制指定proc_data中指定key和log_kappa_edge,log_kappa_histogram的曲线

        Parameters:
        proc_data (dict): 处理后的数据字典
        key (str): 要绘制的键名
        key2 (str, optional): 要绘制的第二个键名
        log_kappa_edge (array, optional): log_kappa边缘值
        save_path (str, optional): 保存图片的路径
        """

        # 获取指定key的数据
        if key not in proc_data:
            raise KeyError(f"Key '{key}' not found in proc_data")

        data = proc_data[key]

        # 检查是否有log_kappa_histogram数据
        if "log_kappa_histogram" not in data or data["log_kappa_histogram"] is None:
            raise ValueError(f"No log_kappa_histogram data found for key '{key}'")

        log_kappa_histogram = data["log_kappa_histogram"]

        # 如果没有提供log_kappa_edge，则创建默认的边缘值
        if log_kappa_edge is None:
            log_kappa_edge = np.linspace(-6.0, 4.0, len(log_kappa_histogram) + 1)

        # 计算bin中心点用于绘图
        log_kappa_centers = (log_kappa_edge[:-1] + log_kappa_edge[1:]) / 2

        # 对直方图数据进行平滑处理
        def smooth_histogram(hist, window_size=5):
            """使用移动平均对直方图进行平滑"""
            if window_size < 2:
                return hist
            padded_hist = np.pad(
                hist, (window_size // 2, window_size // 2), mode="edge"
            )
            smoothed = np.convolve(
                padded_hist, np.ones(window_size) / window_size, mode="valid"
            )
            return smoothed

        # 对第一个直方图数据进行平滑处理
        log_kappa_histogram = smooth_histogram(log_kappa_histogram)

        # 计算累积分布
        cumulative_histogram = (log_kappa_histogram * log_kappa_centers)[::-1].cumsum()

        # 处理第二个key（如果提供）
        if key2 is not None:
            if key2 not in proc_data:
                raise KeyError(f"Key '{key2}' not found in proc_data")

            data2 = proc_data[key2]

            if (
                "log_kappa_histogram" not in data2
                or data2["log_kappa_histogram"] is None
            ):
                raise ValueError(f"No log_kappa_histogram data found for key '{key2}'")

            log_kappa_histogram2 = data2["log_kappa_histogram"]
            # 对第二个直方图数据进行平滑处理
            log_kappa_histogram2 = smooth_histogram(log_kappa_histogram2)
            cumulative_histogram2 = (log_kappa_histogram2 * log_kappa_centers)[
                ::-1
            ].cumsum()

        if fig is None:
            # 创建图形和两个子图，水平排列
            fig, (ax1, ax2) = plt.subplots(
                1, 2, figsize=self.plot_params["figure"]["figsize"]
            )
            fig.subplots_adjust(wspace=0)  # 减小子图间距

        else:
            ax1 = fig.axes[1]
            ax2 = fig.axes[2]
            # fig.subplots_adjust(wspace=0.25)  # 减小子图间距

        # 获取R和N值作为标签
        R1 = proc_data[key]["json_info"]["R"]
        N1 = proc_data[key]["json_info"]["N"]
        label1 = f"$\\ R/a={R1}$ \n $\\ \\eta={round(N1 / 16 / R1**2, 3):.3f}$"

        # 在第一个子图中绘制直方图（交换x和y轴）
        ax1.plot(
            log_kappa_histogram,
            log_kappa_centers,
            **self.plot_params["line_styles"]["histogram"],
            label=label1,
        )

        # 如果提供了第二个key，则绘制第二条曲线
        if key2 is not None:
            R2 = proc_data[key2]["json_info"]["R"]
            N2 = proc_data[key2]["json_info"]["N"]
            label2 = f"$R/a={R2}, \\eta={round(N2 / 16 / R2**2, 3)}$"
            ax1.plot(
                log_kappa_histogram2,
                log_kappa_centers,
                **self.plot_params["line_styles"]["histogram2"],
                label=label2,
            )

        # 设置第一个子图的标签和标题
        ax1.set_ylabel(
            "$ \log(\kappa)$",
            fontsize=self.plot_params["font_sizes"]["axis_label"],
        )
        ax1.set_xlabel(
            "Density of states", fontsize=self.plot_params["font_sizes"]["axis_label"]
        )
        # ax1.set_title(
        #     f"Log Kappa Histogram for {key}",
        #     fontsize=self.plot_params["font_sizes"]["title"],
        # )

        # 设置第一个子图的网格
        # ax1.grid(True, alpha=self.plot_params["grid"]["alpha"])

        # 设置第一个子图的图例
        # ax1.legend(loc="best", fontsize=self.plot_params["font_sizes"]["legend"])
        ax1.set_yticks([1.4, -1.96], labels=["$3.0$", " "])
        ax1.set_ylabel("Wavelength  $\\lambda (a)$")
        ax1.text(123, -2.07, "$\\frac{L_\\mathrm{scar}}{a}$", fontsize=20)
        # 设置第一个子图的刻度字体大小
        ax1.tick_params(
            axis="both",
            which="major",
            labelsize=self.plot_params["font_sizes"]["tick_label"],
        )
        ax1.fill_betweenx(
            [-6, -1.965],
            [0, 0],
            [1000, 1000],
            alpha=self.plot_params["fill_regions"]["region1"]["alpha"],
            color=self.plot_params["fill_regions"]["region1"]["color"],
        )
        ax1.fill_betweenx(
            [-1.965, 1.4],
            [0, 0],
            [1000, 1000],
            alpha=self.plot_params["fill_regions"]["region2"]["alpha"],
            color=self.plot_params["fill_regions"]["region2"]["color"],
        )
        ax1.fill_betweenx(
            [1.4, 4.0],
            [0, 0],
            [1000, 1000],
            alpha=self.plot_params["fill_regions"]["region3"]["alpha"],
            color=self.plot_params["fill_regions"]["region3"]["color"],
        )
        ax1.set_ylim(*self.plot_params["axis_limits"]["histogram"]["ylim"])
        ax1.set_xlim(*self.plot_params["axis_limits"]["histogram"]["xlim"])

        s1 = cumulative_histogram * -0.5
        # 在第二个子图中绘制累积分布（交换x和y轴）
        ax2.plot(
            s1 / N1,
            log_kappa_centers[::-1],
            **self.plot_params["line_styles"]["histogram"],
        )
        if key2 is not None:
            s2 = -0.5 * cumulative_histogram2
            # 如果提供了第二个key，则绘制第二条累积分布曲线
            if key2 is not None:
                ax2.plot(
                    s2 / N2,
                    log_kappa_centers[::-1],
                    **self.plot_params["line_styles"]["histogram2"],
                    label=f"{label2}",
                )

        # 设置第二个子图的标签和标题
        ax2.set_ylabel(
            "Stiffness of modes $\\ln k$",
            fontsize=self.plot_params["font_sizes"]["axis_label"],
        )
        ax2.set_xlabel(
            "$ [s(k) - s(\\infty )](k_\\mathrm{B})$",
            fontsize=self.plot_params["font_sizes"]["axis_label"],
        )
        ax2.fill_betweenx(
            [-6, -2],
            [-2, -2],
            [0, 0],
            alpha=self.plot_params["fill_regions"]["region1"]["alpha"],
            color=self.plot_params["fill_regions"]["region1"]["color"],
        )
        ax2.fill_betweenx(
            [-2, 1.4],
            [-2, -2],
            [0, 0],
            alpha=self.plot_params["fill_regions"]["region2"]["alpha"],
            color=self.plot_params["fill_regions"]["region2"]["color"],
        )
        ax2.fill_betweenx(
            [1.4, 4.0],
            [-2, -2],
            [0, 0],
            alpha=self.plot_params["fill_regions"]["region3"]["alpha"],
            color=self.plot_params["fill_regions"]["region3"]["color"],
        )
        ax2.set_ylim(*self.plot_params["axis_limits"]["cumulative"]["ylim"])
        ax2.set_xlim(*self.plot_params["axis_limits"]["cumulative"]["xlim"])
        # ax2.set_title(
        #     f"Cumulative Log Kappa Histogram for {key}",
        #     fontsize=self.plot_params["font_sizes"]["title"],
        # )

        # 设置第二个子图的网格
        # ax2.grid(True, alpha=self.plot_params["grid"]["alpha"])

        # 设置第二个子图的图例
        ax2.legend(
            loc=2,
            bbox_to_anchor=(0.145, 0.97),
            fontsize=self.plot_params["font_sizes"]["legend"],
            frameon=False,
        )

        ax2.text(
            -0.21,
            2.81,
            f"$\\ R/a={R1}$ \n",
            fontsize=self.plot_params["font_sizes"]["legend"] + 1,
        )
        ax2.text(
            -0.21,
            2.80,
            f" $\\eta={round(N1 / 16 / R1**2, 3):.3f}$",
            fontsize=self.plot_params["font_sizes"]["legend"] + 1,
        )
        ax2.set_xticks([-0.5, 0])
        ax2.set_xticklabels(["-0.5", "0"])
        # 设置第二个子图的刻度字体大小
        ax2.tick_params(
            axis="both",
            which="major",
            labelsize=self.plot_params["font_sizes"]["tick_label"],
        )

        # 设置x轴方向向左为正方向
        ax1.invert_xaxis()
        ax2.invert_xaxis()

        ax2.yaxis.tick_right()
        ax2.yaxis.set_label_position("right")

        # 保存图片（如果指定了保存路径）
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Figure saved to {save_path}")

        return fig
