# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-02 15:29:37
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 20:49:10
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import ListedColormap
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter


class Phase_Diagram:
    def __init__(self, data=None):
        """
        初始化相图绘制类

        Parameters:
        data (dict): 包含相图数据的字典
        """

        top = mpl.colormaps["Greens_r"].resampled(128)
        bottom = mpl.colormaps["Blues"].resampled(128)

        newcolors = np.vstack(
            (top(np.linspace(0, 1, 128)), bottom(np.linspace(0, 1, 128)))
        )
        newcmp = ListedColormap(newcolors, name="GreenBlue")
        self.data = data or {}
        self.default_params = {
            "FONT_SIZES": {
                "tick_label": 12,
                "axis_label": 24,
                "bar_label1": 12,
                "bar_label2": 12,
            },
            "scatter_params": {
                "Rs0": {"color": "red"},
                "Rs1": {"color": "blue"},
                "Rs2": {"color": "green"},
                "Rs3": {"color": "orange"},
                "Rs4": {"color": "purple"},
            },
            "cmp_map": newcmp,
            "linewidth": 2.5,
        }

    def init_sub_boundary(self):
        xvalue = np.array(
            [5.0, 6.0, 7.5, 8.5, 10.0, 11.0, 12.0, 13.5, 15.0, 16.0, 17.5, 19.0, 20.0]
        )
        yvalue = np.array(
            [0.77, 0.77, 0.771, 0.772, 0.772, 0.7722]
            + [0.7724, 0.7726, 0.773, 0.7733, 0.7736, 0.7742, 0.7752]
        )
        xyvalue = np.array(
            [
                [2209 / 113, 0.7780580075662042],
                [2176 / 113, 0.777906683480454],
                [2142 / 113, 0.7776040353089534],
                [2114 / 113, 0.7773518284993695],
                [2081 / 113, 0.7770996216897856],
                [2047 / 113, 0.7767465321563682],
                [2013 / 113, 0.7767465321563682],
                [1990 / 113, 0.7765447667087011],
                [1951 / 113, 0.7762421185372005],
                [1915 / 113, 0.7760403530895335],
                [1883 / 113, 0.7758385876418663],
                [1850 / 113, 0.7756872635561161],
                [1820 / 113, 0.7755863808322825],
                [1780 / 113, 0.7754350567465321],
                [1730 / 113, 0.7752837326607819],
                [1678 / 113, 0.7752332912988651],
                [1615 / 113, 0.7749810844892813],
                [1565 / 113, 0.7748802017654477],
                [1507 / 113, 0.7745775535939471],
                [1454 / 113, 0.7744262295081967],
                [1398 / 113, 0.7741740226986129],
                [1344 / 113, 0.7740226986128625],
                [1291 / 113, 0.7737704918032787],
                [1236 / 113, 0.7736191677175284],
                [1181 / 113, 0.7734174022698613],
                [1124 / 113, 0.773266078184111],
                [1071 / 113, 0.7730138713745272],
                [9, 0.7728625472887768],
                [963 / 113, 0.772610340479193],
                [907 / 113, 0.7722572509457756],
                [852 / 113, 0.7720050441361916],
                [794 / 113, 0.7718032786885246],
                [744 / 113, 0.771500630517024],
                [689 / 113, 0.7711475409836066],
                [636 / 113, 0.7708953341740227],
                [592 / 113, 0.7705926860025221],
            ]
        )
        xvalue = xyvalue[:, 0]
        yvalue = xyvalue[:, 1] - 0.001

        p = np.polyfit(xvalue, yvalue, 3)
        self.boundary_func = np.poly1d(p)

    def set_data(self, data):
        """
        设置相图数据

        Parameters:
        data (dict): 包含相图数据的字典
        """
        self.data = data

    def set_font_sizes(self, font_sizes):
        """
        设置字体大小参数

        Parameters:
        font_sizes (dict): 字体大小配置字典
        """
        self.default_params["FONT_SIZES"] = font_sizes

    def set_scatter_params(self, scatter_params):
        """
        设置散点图参数

        Parameters:
        scatter_params (dict): 散点图配置字典
        """
        self.default_params["scatter_params"] = scatter_params

    def update_states(self, boundary_func=None):
        """
        根据给定的边界函数更新散点图states

        Parameters:
        boundary_func (function): 边界函数，如果未提供则使用默认的self.boundary_func

        Returns:
        None
        """
        # 检查数据是否已设置
        if not self.data:
            raise ValueError("No data available. Please set data first.")

        # 检查必要的键是否存在
        if "R" not in self.data or "eta" not in self.data or "states" not in self.data:
            raise KeyError("Required keys (R, eta, states) not found in data.")

        # 使用提供的边界函数或默认边界函数
        func = (
            boundary_func
            if boundary_func is not None
            else getattr(self, "boundary_func", None)
        )
        if func is None:
            raise ValueError(
                "No boundary function provided and no default boundary function found."
            )

        # 获取x和y数据
        x_data = self.data["R"]
        y_data = self.data["eta"]

        # 计算每个点的边界值
        boundary_values = func(x_data)

        # 更新states: 如果y值低于边界值，则将state设置为5
        mask = y_data < boundary_values
        self.data["states"] = np.where(mask, 5, self.data["states"])

    def plot(
        self,
        fig=None,
        x_key="R",
        y_key="eta",
        x_label="$R/a$",
        y_label="$\\eta$",
        state_key="states",
        state_labels=None,
    ):
        """
        绘制相图

        Parameters:
        fig: matplotlib figure对象
        x_key (str): x轴数据键名
        y_key (str): y轴数据键名
        x_label (str): x轴标签
        y_label (str): y轴标签
        state_key (str): 状态数据键名
        state_labels (dict): 状态标签映射字典

        Returns:
        fig: matplotlib figure对象
        """
        if fig is None:
            fig = plt.figure(figsize=(6.0, 6.0))
        ax = fig.add_subplot(111)
        ax.set_position([0.14, 0.14, 0.78, 0.74])

        # 获取数据
        x_data = self.data.get(x_key, [])
        y_data = self.data.get(y_key, [])
        states = self.data.get(state_key, [])

        # 根据状态分类数据并绘制散点图
        unique_states = np.unique(states)
        self.scatter = []
        for state in unique_states:
            mask = states == state
            x_state = np.array(x_data)[mask]
            y_state = np.array(y_data)[mask]

            label = f"Rs{state}"
            if state_labels and state in state_labels:
                label = state_labels[state]

            # 获取散点图参数，包括可选的标记形状
            scatter_kwargs = self.default_params["scatter_params"].get(label, {}).copy()
            if "marker" not in scatter_kwargs:
                scatter_kwargs["marker"] = "o"  # 默认圆形标记

            if label in self.default_params["scatter_params"]:
                self.scatter += [
                    ax.scatter(
                        x_state,
                        y_state,
                        **scatter_kwargs,
                        clip_on=False,
                    )
                ]

        # 设置轴标签和刻度
        FONT_SIZES = self.default_params["FONT_SIZES"]
        ax.xaxis.set_tick_params(labelsize=FONT_SIZES["tick_label"])
        ax.yaxis.set_tick_params(labelsize=FONT_SIZES["tick_label"])
        ax.set_xlabel(x_label, fontsize=FONT_SIZES["axis_label"])
        ax.set_ylabel(y_label, fontsize=FONT_SIZES["axis_label"])

        return fig
