# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-11 22:42:21
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:36:28
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.interpolate import interp1d


class DeltaEntropyPlotter_R15:
    """
    用于绘制 delta entropy 数据的类
    """

    def __init__(self):
        """
        初始化 DeltaEntropyPlotter 类
        """
        color_A = "darkblue"
        color_B = "#ff2020"
        color_ICOS = "steelblue"

        # 可调参数移到初始化部分
        self.plot_params = {
            "figure": {"figsize": (7.5, 4.5)},
            "font_sizes": {
                "axis_label": 20,
                "title": 0,
                "tick_label": 16,
                "legend": 9,
                "text": 12,
            },
            "line_styles": {
                "fit_curve": {"color": color_B, "linestyle": "-", "linewidth": 2},
                "fit_curve2": {"color": color_A, "linestyle": "-", "linewidth": 2},
                "reference": {
                    "color": "k",
                    "linestyle": "--",
                    "linewidth": 1,
                    "alpha": 0.7,
                },
            },
            "marker_styles": {
                "original_data": {
                    "fmt": "bo",
                    "markersize": 8,
                    "marker": "s",
                    "markerfacecolor": "w",
                    "markeredgewidth": 1,
                    "ecolor": color_A,
                    "markeredgecolor": color_A,
                    "capsize": 6,
                    "capthick": 6,
                    "elinewidth": 1.5,
                },
                "original_data2": {
                    "fmt": "bo",
                    "markersize": 8,
                    "marker": "v",
                    "markerfacecolor": "w",
                    "markeredgewidth": 1,
                    "ecolor": color_B,
                    "markeredgecolor": color_B,
                    "capsize": 6,
                    "capthick": 6,
                    "elinewidth": 1.5,
                },
            },
            "marker_styles": {
                "original_data": {
                    "fmt": "bo",
                    "markersize": 8,
                    "marker": "s",
                    "markerfacecolor": "w",
                    "markeredgewidth": 1,
                    "ecolor": color_A,
                    "markeredgecolor": color_A,
                    "capsize": 6,
                    "capthick": 6,
                    "elinewidth": 1.5,
                },
                "original_data2": {
                    "fmt": "bo",
                    "markersize": 8,
                    "marker": "v",
                    "markerfacecolor": "w",
                    "markeredgewidth": 1,
                    "ecolor": color_B,
                    "markeredgecolor": color_B,
                    "capsize": 6,
                    "capthick": 6,
                    "elinewidth": 1.5,
                },
            },
            "fill_colors": {"region1": "green", "region2": "cyan", "region3": "orange"},
            "grid": {"alpha": 0.3},
            "text_box": {"boxstyle": "round", "facecolor": "white", "alpha": 0.8},
            "axis_limits": {"xlim": (5.5, 20.5), "ylim": (-4.5, 2.5)},
        }

    def plot_delta_entropy_comparison(
        self,
        csv_filename_prefix1,
        csv_filename_prefix2,
        data_info="A",
        save_path=None,
        fig=None,
    ):
        """
        读取两个文件的数据并绘制两条曲线进行比较

        Parameters:
        csv_filename_prefix1 (str): 第一个CSV文件名前缀
        csv_filename_prefix2 (str): 第二个CSV文件名前缀
        save_path (str, optional): 保存图片的路径
        """
        # # 读取第一个文件的数据
        # fit_data1 = pd.read_csv(csv_filename_prefix1 + "_fit.csv")
        original_data1 = pd.read_csv(csv_filename_prefix1 + "_origin.csv")

        # # 读取第二个文件的数据
        # fit_data2 = pd.read_csv(csv_filename_prefix2 + "_fit.csv")
        original_data2 = pd.read_csv(csv_filename_prefix2 + "_origin.csv")

        # 修改: 将 R_original 改为 eta_original
        sele1 = original_data1["eta_original"] > 0.775
        x1 = original_data1["eta_original"][sele1]
        y1 = -original_data1["delta_entropy_original"][sele1]

        x2 = original_data2["eta_original"][sele1]
        y2 = -original_data2["delta_entropy_original"][sele1]

        from scipy.interpolate import UnivariateSpline

        spl1 = UnivariateSpline(x1, y1)
        xs1 = np.linspace(x1.min() - 0.005, x1.max() + 0.005, 1000)
        ys1 = spl1(xs1)

        spl2 = UnivariateSpline(x2, y2)
        xs2 = np.linspace(x2.min() - 0.005, x2.max() + 0.005, 1000)
        ys2 = spl2(xs2)

        # 创建图形
        if fig is None:
            fig, ax = plt.subplots(figsize=self.plot_params["figure"]["figsize"])
        else:
            ax = fig.add_subplot(111)
        ax.set_position([0.14, 0.14999999999999999, 0.8, 0.7])

        # 绘制第一条拟合曲线
        ax.plot(
            xs1,
            ys1,
            **self.plot_params["line_styles"]["fit_curve"],
        )

        # 修改: 将 R_original 改为 eta_original
        sele1 = original_data1["eta_original"] > 0.775
        # 绘制第一条原始数据点
        ax.errorbar(
            original_data1["eta_original"][sele1],
            -original_data1["delta_entropy_original"][sele1],
            yerr=original_data1["delta_entropy_std"][sele1],
            **self.plot_params["marker_styles"]["original_data2"],
            label="$s_\\mathrm{A} - s_\\mathrm{I}$",
            clip_on=False,
        )

        # 绘制第二条拟合曲线
        ax.plot(
            xs2,
            ys2,
            **self.plot_params["line_styles"]["fit_curve2"],
        )

        # 修改: 将 R_original 改为 eta_original
        sele2 = original_data2["eta_original"] > 0.775
        # 绘制第二条原始数据点
        ax.errorbar(
            original_data2["eta_original"][sele2],
            -original_data2["delta_entropy_original"][sele2],
            yerr=original_data2["delta_entropy_std"][sele2],
            **self.plot_params["marker_styles"]["original_data"],
            label="$s_\\mathrm{B} - s_\\mathrm{I}$",
            clip_on=False,
        )

        # 添加delta entropy = 0的参考线
        ax.axhline(**self.plot_params["line_styles"]["reference"])

        # 计算交点并填充区域
        # 创建插值函数
        f1 = interp1d(xs1, ys1, kind="linear")
        f2 = interp1d(xs2, ys2, kind="linear")

        # 找到共同的eta范围
        r_min = max(xs1.min(), xs2.min())
        r_max = min(xs1.max(), xs2.max())

        # 在共同范围内生成密集点
        r_common = np.linspace(r_min, r_max, 1000)

        # 计算差值函数
        diff = f1(r_common) - f2(r_common)

        # 找到交点（差值为0的地方）
        intersections = []
        for i in range(len(diff) - 1):
            if diff[i] * diff[i + 1] < 0:  # 符号改变，说明有交点
                # 线性插值计算精确交点
                r_intersect = r_common[i] - diff[i] * (
                    r_common[i + 1] - r_common[i]
                ) / (diff[i + 1] - diff[i])
                intersections.append(r_intersect)

        # 找到与y=0的交点
        zero_crossings_1 = []
        zero_crossings_2 = []
        vals1 = f1(r_common)
        vals2 = f2(r_common)

        for i in range(len(vals1) - 1):
            if vals1[i] * vals1[i + 1] < 0:
                r_zero = r_common[i] - vals1[i] * (r_common[i + 1] - r_common[i]) / (
                    vals1[i + 1] - vals1[i]
                )
                zero_crossings_1.append(r_zero)

            if vals2[i] * vals2[i + 1] < 0:
                r_zero = r_common[i] - vals2[i] * (r_common[i + 1] - r_common[i]) / (
                    vals2[i + 1] - vals2[i]
                )
                zero_crossings_2.append(r_zero)

        ax.scatter(
            [zero_crossings_1[0]],
            [0],
            s=100,
            clip_on=False,
            zorder=100,
            marker="X",
            c="red",
            edgecolors="k",
        )

        ax.scatter(
            [intersections[0]],
            spl2(intersections[0]),
            s=100,
            clip_on=False,
            zorder=100,
            marker="X",
            c="red",
            edgecolors="k",
        )

        # 填充三个区域
        if (
            len(intersections) >= 1
            and len(zero_crossings_1) >= 1
            and len(zero_crossings_2) >= 1
        ):
            # 确定三个区域的边界
            intersection_point = intersections[0]  # 第一个交点
            zero_crossing_1 = zero_crossings_1[0]  # 第一条曲线与0的交点
            zero_crossing_2 = zero_crossings_2[0]  # 第二条曲线与0的交点

            # 确保点的顺序正确
            points = sorted([intersection_point, zero_crossing_1, zero_crossing_2])
            left_point, middle_point, right_point = points[0], points[1], points[2]

            # 填充区域1 (左侧区域)
            r_fill1 = r_common[(r_common <= left_point)]
            if len(r_fill1) > 1:
                fill1_upper = 5
                fill1_lower = -5
                ax.fill_between(
                    r_fill1,
                    fill1_lower,
                    fill1_upper,
                    alpha=0.1,
                    color=self.plot_params["fill_colors"]["region1"],
                )

            # 填充区域2 (中间区域)
            r_fill2 = r_common[(r_common >= left_point) & (r_common <= right_point)]
            if len(r_fill2) > 1:
                fill2_upper = 5
                fill2_lower = -5
                ax.fill_between(
                    r_fill2,
                    fill2_lower,
                    fill2_upper,
                    alpha=0.1,
                    color=self.plot_params["fill_colors"]["region2"],
                )

            # 填充区域3 (右侧区域)
            r_fill3 = r_common[(r_common >= right_point) & (r_common <= r_max)]
            if len(r_fill3) > 1:
                fill3_upper = 5
                fill3_lower = -5
                ax.fill_between(
                    r_fill3,
                    fill3_lower,
                    fill3_upper,
                    alpha=0.1,
                    color=self.plot_params["fill_colors"]["region3"],
                )

        # 设置标签和标题
        # 修改: x轴标签从 R/a 改为 eta
        ax.set_xlabel("$\\eta$", fontsize=self.plot_params["font_sizes"]["axis_label"])
        ax.set_ylabel(
            "$\\Delta S _\\alpha (k_\\mathrm{B})$",
            fontsize=self.plot_params["font_sizes"]["axis_label"],
        )
        # 修改: 标题中将 eta = 0.84 改为 R = 15
        ax.set_title(
            "                    ",
            fontsize=self.plot_params["font_sizes"]["title"],
        )

        # 设置网格
        # ax.grid(True, alpha=self.plot_params["grid"]["alpha"])

        # 设置图例
        # ax.legend(
        #     loc="best", frameon=False, fontsize=self.plot_params["font_sizes"]["legend"]
        # )

        # 设置坐标轴范围
        all_r_values = np.concatenate([xs1, xs2])
        # 修改: 调整 xlim 和 ylim 以适应 eta 值
        ax.set_xlim(0.775, 0.845)
        ax.set_ylim(*self.plot_params["axis_limits"]["ylim"])

        # 设置刻度字体大小
        ax.tick_params(
            axis="both",
            which="major",
            labelsize=self.plot_params["font_sizes"]["tick_label"],
        )

        ax2 = fig.add_subplot(111)
        # 修改: 调整 inset 图的位置和尺寸
        ax2.set_position([0.598, 0.14 + 0.01, 0.41 + 0.543 - 0.615 + 0.004, 0.37])

        # 绘制第一条拟合曲线
        ax2.plot(
            xs1,
            ys1,
            **self.plot_params["line_styles"]["fit_curve"],
        )

        # 修改: 将 R_original 改为 eta_original，并调整筛选范围
        sele1 = (-original_data1["delta_entropy_original"] > 0.3) & (
            -original_data1["delta_entropy_original"] < 0.8
        )

        # 绘制第一条原始数据点
        ax2.errorbar(
            original_data1["eta_original"][sele1],
            -original_data1["delta_entropy_original"][sele1],
            yerr=original_data1["delta_entropy_std"][sele1],
            **self.plot_params["marker_styles"]["original_data2"],
            label="$s_\\mathrm{A} - s_\\mathrm{I}$",
        )

        # 绘制第二条拟合曲线
        ax2.plot(
            xs2,
            ys2,
            **self.plot_params["line_styles"]["fit_curve2"],
        )

        # 修改: 将 R_original 改为 eta_original，并调整筛选范围
        sele2 = (-original_data2["delta_entropy_original"] > -0.3) & (
            -original_data2["delta_entropy_original"] < 0.8
        )
        # 绘制第二条原始数据点
        ax2.errorbar(
            original_data2["eta_original"][sele2],
            -original_data2["delta_entropy_original"][sele2],
            yerr=original_data2["delta_entropy_std"][sele2],
            **self.plot_params["marker_styles"]["original_data"],
            label="$s_\\mathrm{B} - s_\\mathrm{I}$",
        )
        # 修改: 调整 xlim 和 ylim 以适应 eta 值
        ax2.set_xlim([0.80, 0.84])
        ax2.set_ylim([-0.3, 0.8])

        ax2.fill_between(
            r_fill1,
            fill1_lower,
            fill1_upper,
            alpha=0.1,
            color=self.plot_params["fill_colors"]["region1"],
        )

        ax2.fill_between(
            r_fill2,
            fill2_lower,
            fill2_upper,
            alpha=0.1,
            color=self.plot_params["fill_colors"]["region2"],
        )

        ax2.fill_between(
            r_fill3,
            fill3_lower,
            fill3_upper,
            alpha=0.1,
            color=self.plot_params["fill_colors"]["region3"],
        )
        # 添加delta entropy = 0的参考线
        ax2.axhline(**self.plot_params["line_styles"]["reference"])

        ax2.scatter(
            [zero_crossings_1[0]],
            [0],
            s=150,
            clip_on=False,
            zorder=100,
            marker="X",
            c="red",
            edgecolors="k",
        )

        ax2.scatter(
            [intersections[0]],
            spl2(intersections[0]),
            s=150,
            clip_on=False,
            zorder=100,
            marker="X",
            c="red",
            edgecolors="k",
        )
        # 修改: 设置 inset 图的刻度标签
        ax2.set_yticks([])
        ax2.set_xticks([])
        ax2.set_xticklabels([])
        ax2.set_yticklabels([])
        # plt.show()
        # 保存图片（如果指定了保存路径）
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Figure saved to {save_path}")

        return fig


if __name__ == "__main__":
    # 使用示例 - 绘制两条曲线进行比较
    plotting = DeltaEntropyPlotter_R15()
    plotting.plot_delta_entropy_comparison(
        "/home/zhuguolong/data_res/data_entropy/entropyR15_IA",
        "/home/zhuguolong/data_res/data_entropy/entropyR15_IB",
        save_path="/home/zhuguolong/data_res/data_entropy/delta_entropy_comparison_eta_084_inset.png",
    )
