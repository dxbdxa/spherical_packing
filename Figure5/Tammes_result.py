# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-03 20:54:50
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 19:49:54
import json
import os
from typing import Any, Dict, List

import matplotlib.cm as cm
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


class TammesResultProcessor:
    """
    处理Tammes问题结果的类，用于读取和分析JSON格式的结果文件
    """

    def __init__(self, data_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2"):
        """
        初始化Tammes结果处理器

        Parameters:
        data_directory (str): 包含JSON文件的目录路径
        """
        self.data_directory = data_directory
        self.json_files: List[str] = []
        self.data_collection: List[Dict[str, Any]] = []

        # 可调绘图参数
        self.plot_params = {
            "figure": {"figsize": (6.4, 4.8)},
            "font_sizes": {
                "axis_label": 22,
                "title": 14,
                "legend": 14,
            },
            "line_styles": {
                "fit_curve": {
                    "linewidth": 1,
                },
                "data_points": {"marker": "o", "markersize": 8},
            },
            "error_bar": {
                "yerr": 0.0001,
                "fmt": "none",
                "elinewidth": 0.5,
                "capsize": 1,
                "alpha": 0.7,
            },
            "grid": {"alpha": 0.3},
            "separate_plot": {
                "figsize": (10, 6),
                "marker": "o",
                "markersize": 4,
                "color": "blue",
                "linewidth": 2,
            },
            "max_density_plot": {
                "figsize": (6.4, 4.8),
                "marker": "o",
                "markersize": 10,
                "color": "blue",
                "linewidth": 2,
                "errorbar": {
                    "marker": "o",
                    "markersize": 4,
                    "linewidth": 2,
                    "color": "blue",
                    "ecolor": "red",
                    "elinewidth": 1,
                    "capsize": 3,
                    "capthick": 1,
                    "linestyle": "-",
                },
            },
            "tick_params": {
                "labelsize": 19,
            },
            "all_max_density_plot": {
                "figsize": (6.4, 4.8),
                "axis_label_fontsize": 22,
                "title_fontsize": 16,
            },
        }

    def find_json_files(self) -> List[str]:
        """
        查找目录下所有JSON文件

        Returns:
        List[str]: JSON文件路径列表
        """
        self.json_files = []
        if not os.path.exists(self.data_directory):
            raise FileNotFoundError(f"Directory {self.data_directory} does not exist")

        for root, _, files in os.walk(self.data_directory):
            for file in files:
                if file.endswith(".json"):
                    self.json_files.append(os.path.join(root, file))

        return self.json_files

    def load_json_files(self) -> List[Dict[str, Any]]:
        """
        读取所有JSON文件并存储数据

        Returns:
        List[Dict[str, Any]]: 包含所有JSON数据的列表
        """
        if not self.json_files:
            self.find_json_files()

        self.data_collection = []
        for file_path in self.json_files:
            try:
                with open(file_path, "r") as f:
                    data = json.load(f)
                    # 添加文件路径信息
                    data["_file_path"] = file_path
                    self.data_collection.append(data)
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON from file {file_path}: {e}")
            except Exception as e:
                print(f"Error reading file {file_path}: {e}")

        return self.data_collection

    def get_data_summary(self) -> pd.DataFrame:
        """
        获取数据摘要信息

        Returns:
        pd.DataFrame: 包含每个JSON文件关键信息的DataFrame
        """
        if not self.data_collection:
            self.load_json_files()

        summary_data = []
        for data in self.data_collection:
            summary_entry = {
                "file_path": data.get("_file_path", "Unknown"),
                "N": data.get("N", None),
                "R": data.get("R", None),
                "energy": data.get("energy", None),
                "iterations": data.get("iterations", None),
            }
            summary_data.append(summary_entry)

        return pd.DataFrame(summary_data)

    def filter_data_by_parameter(
        self, param_name: str, param_value: Any
    ) -> List[Dict[str, Any]]:
        """
        根据参数过滤数据

        Parameters:
        param_name (str): 参数名
        param_value (Any): 参数值

        Returns:
        List[Dict[str, Any]]: 过滤后的数据列表
        """
        if not self.data_collection:
            self.load_json_files()

        filtered_data = [
            data for data in self.data_collection if data.get(param_name) == param_value
        ]

        return filtered_data

    def load_raw_tammes_data(
        self,
        data_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2",
    ) -> Dict[str, Any]:
        """
        从tar文件中读取原始Tammes数据，包括minDistance.txt、isomorph_type和isomer_type

        Parameters:
        data_directory (str): 包含tar文件的目录路径

        Returns:
        Dict[str, Any]: 包含所有读取数据的字典
        """
        import json
        import os
        import subprocess
        import tempfile
        from typing import Any, Dict

        import numpy as np

        if not os.path.exists(data_directory):
            raise FileNotFoundError(f"Directory {data_directory} does not exist")

        result_data = {}

        # 遍历目录中的所有tar文件
        for root, _, files in os.walk(data_directory):
            for file in files:
                if file.endswith(".tar.gz"):
                    tar_path = os.path.join(root, file)
                    hash_value = os.path.basename(tar_path).replace(".tar.gz", "")

                    # 创建临时目录用于解压
                    with tempfile.TemporaryDirectory() as temp_dir:
                        extract_path = os.path.join(temp_dir, hash_value)

                        # 检查是否已经解压过，如果存在则直接读取，否则解压
                        if not os.path.exists(extract_path):
                            try:
                                # 使用tar命令解压文件
                                subprocess.run(
                                    ["tar", "-xzf", tar_path, "-C", temp_dir],
                                    check=True,
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL,
                                )
                            except subprocess.CalledProcessError as e:
                                print(f"Error extracting tar file {tar_path}: {e}")
                                continue
                            except Exception as e:
                                print(f"Error processing tar file {tar_path}: {e}")
                                continue

                        # 提取signac_statepoint.json获取N值
                        statepoint_path = os.path.join(
                            extract_path, "signac_statepoint.json"
                        )
                        if os.path.exists(statepoint_path):
                            with open(statepoint_path, "r") as f:
                                statepoint_data = json.load(f)
                                N = statepoint_data.get("N")
                                # 初始化当前N的字典
                                result_data[N] = {"N": N}

                        # 提取minDistance.txt
                        min_distance_path = os.path.join(
                            extract_path, "minDistance.txt"
                        )
                        if os.path.exists(min_distance_path):
                            # 读取minDistance.txt内容
                            min_distance_content = np.loadtxt(min_distance_path)
                            # 将内容保存为字符串或进行进一步处理
                            result_data[N]["min_distance"] = (
                                min_distance_content.tolist()
                            )

                        # 合并所有isomorph_type_{i}.txt文件
                        isomorph_data = []
                        for root_dir, _, filenames in os.walk(extract_path):
                            for filename in filenames:
                                if filename.startswith(
                                    "isomorph_type"
                                ) and filename.endswith(".txt"):
                                    isomorph_path = os.path.join(root_dir, filename)
                                    print(os.path.relpath(isomorph_path, temp_dir))
                                    content = np.loadtxt(isomorph_path)
                                    isomorph_data.append(content)

                        if isomorph_data:
                            result_data[N]["isomorph_type"] = np.array(
                                isomorph_data
                            ).tolist()

                        # 合并所有isomer_type_{i}.txt文件
                        isomer_data = []
                        for root_dir, _, filenames in os.walk(extract_path):
                            for filename in filenames:
                                if filename.startswith(
                                    "isomer_type"
                                ) and filename.endswith(".txt"):
                                    isomer_path = os.path.join(root_dir, filename)
                                    print(os.path.relpath(isomer_path, temp_dir))
                                    content = np.loadtxt(isomer_path)
                                    isomer_data.append(content)

                        if isomer_data:
                            result_data[N]["isomer_type"] = np.array(
                                isomer_data
                            ).tolist()
                    result_data[N]["max_density"] = (
                        np.array(min_distance_content)[
                            np.array(min_distance_content) != 0
                        ].min()
                        * N**2
                        / 16
                    )

                # 保存到JSON文件
        with open(data_directory + "/data.json", "w") as f:
            json.dump(result_data, f, indent=2)
        return result_data

    def load_tammes_data(
        self,
        data_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2",
    ) -> Dict[str, Any]:
        """
        读取指定目录下的Tammes数据文件，包括JSON和txt文件

        Parameters:
        data_directory (str): 包含数据文件的目录路径

        Returns:
        Dict[str, Any]: 包含所有读取数据的字典
        """
        if not os.path.exists(data_directory):
            raise FileNotFoundError(f"Directory {data_directory} does not exist")

        result_data = {}

        # 遍历目录中的所有文件
        for root, _, files in os.walk(data_directory):
            for file in files:
                if file.endswith("_output.json"):
                    # 提取N值
                    N = int(file.split("_output.json")[0])

                    # 构建文件路径
                    json_path = os.path.join(root, file)
                    isomer_type_path = os.path.join(root, f"{N}isomer_type.txt")
                    isomorph_type_path = os.path.join(root, f"{N}isomorph_type.txt")
                    min_distance_path = os.path.join(root, f"{N}minDistance.txt")

                    # 读取JSON文件
                    try:
                        with open(json_path, "r") as f:
                            json_data = json.load(f)

                        # 获取N和max_density
                        N_value = json_data.get("N")
                        max_density = json_data.get("max_density")

                        # 初始化当前N的字典
                        result_data[N] = {"N": N_value, "max_density": max_density}

                        if os.path.exists(min_distance_path):
                            result_data[N]["min_distance"] = np.loadtxt(
                                min_distance_path
                            )

                        # 读取txt文件
                        if os.path.exists(isomer_type_path):
                            result_data[N]["isomer_type"] = np.loadtxt(isomer_type_path)
                            if not os.path.exists(result_data[N]["min_distance"]):
                                result_data[N]["min_distance"] = np.loadtxt(
                                    min_distance_path
                                )

                        if os.path.exists(isomorph_type_path):
                            result_data[N]["isomorph_type"] = np.loadtxt(
                                isomorph_type_path
                            )
                        print(f"Loaded  processing files for N={N}")

                    except Exception as e:
                        print(f"Error processing files for N={N}: {e}")

        return result_data

    def calculate_result_data(
        self, data_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2"
    ) -> Dict[str, Any]:
        """
        计算result数据，包含每个N值对应的eta和percentage信息

        Parameters:
        data_directory (str): 包含数据文件的目录路径

        Returns:
        Dict[str, Any]: 包含计算结果的字典
        """
        if os.path.exists(data_directory + "/data.json"):
            with open(data_directory + "/data.json", "r") as f:
                tammes_data = json.load(f)
        else:
            # 读取Tammes数据
            tammes_data = self.load_raw_tammes_data(data_directory)

        result = {}

        for key, df in tammes_data.items():
            if "isomer_type" in df:
                N = df["N"]
                isomer_types = np.array(df["isomer_type"])[0]
                min_distance = np.array(df["min_distance"])

                sele = (min_distance != 0).any(axis=1)
                isomer_types_new = isomer_types.T[sele]
                computed_eta_new = N * min_distance[sele] ** 2 / 16

                max_eta = computed_eta_new.max()
                tammes_res = []
                eta_res = []
                span = 0.00001
                for k in range(0, int((computed_eta_new.max() - 0.84) / span) - 2):
                    eta_lower_bound = 0.84 + (k - 2) * span
                    eta_upper_bound = 0.84 + (k + 2) * span
                    eta_middle = 0.840 + k * span
                    num = []
                    for i in range(6):
                        num += [
                            (
                                (isomer_types_new == i)
                                & (computed_eta_new >= eta_lower_bound)
                                & (computed_eta_new < eta_upper_bound)
                            ).sum()
                        ]
                    percentage = np.array(num) / np.array(num).sum()
                    eta_res += [eta_middle]
                    tammes_res += [percentage]
                tmp = {
                    "N": N,
                    "max_eta": max_eta,
                    "eta": eta_res,
                    "percentage": tammes_res,
                }
                result[N] = tmp

        return result

    def plot_percentage_vs_eta(
        self,
        ax=None,
        result_data: Dict[str, Any] = None,
        N_list: List[int] = None,
        save_path: str = "/mnt/h/gaolijuan_data/data/tammes_res2/percentage_vs_eta.png",
    ) -> plt.Figure:
        """
        绘制不同N条件下percentage[0]关于eta_middle的变化关系

        Parameters:
        result_data (Dict[str, Any]): 计算结果数据，如果为None则自动计算
        N_list (List[int]): 要绘制的特定N值列表，如果为None则绘制所有N值

        Returns:
        plt.Figure: matplotlib图形对象
        """
        if result_data is None:
            result_data = self.calculate_result_data()

        # 创建图形
        if ax is None:
            fig, ax = plt.subplots(figsize=self.plot_params["figure"]["figsize"])
            from matplotlib.transforms import Bbox

            ax.set_position(
                Bbox(
                    [
                        [0.125, 0.14999999999999999],
                        [0.9, 0.9],
                    ]
                )
            )
        # 确定要绘制的N值
        if N_list is not None:
            # 只绘制指定的N值（如果存在的话）
            N_values_to_plot = [N for N in N_list if N in result_data]
            N_values_to_plot = [str(N) for N in N_list if str(N) in result_data]
        else:
            # 绘制所有N值
            N_values_to_plot = sorted(result_data.keys())

        # 为每个N值绘制percentage[0]随eta的变化曲线
        k = 0
        for N in N_values_to_plot:
            eta_values = np.array(result_data[N]["eta"])
            percentage_0_values = np.array(result_data[N]["percentage"])[
                :, 0
            ]  # 取percentage[0]
            sele_id = percentage_0_values.argmax()
            eta_values = eta_values[0:sele_id]

            eta_values = (eta_values - eta_values[0]) / (eta_values[-1] - eta_values[0])
            percentage_0_values = percentage_0_values[0:sele_id]

            percentage_0_values_new = []
            for i in range(len(eta_values)):
                if i < len(eta_values) - 100:
                    percentage_0_values_new += [
                        percentage_0_values[(i - 100) : (i + 100)].mean()
                    ]
                    old = percentage_0_values_new[-1]
                else:
                    g = len(eta_values) - i
                    new = percentage_0_values[(i - g // 2) : (i + g // 2)]
                    if k < 4:
                        new = new[new >= old * 0.55]
                    else:
                        new = new[new >= old * 0.75]
                    percentage_0_values_new += [new.mean()]
                    old = percentage_0_values_new[-1]

            # 如果点数不足，直接绘制原始数据点
            ax.plot(
                eta_values,
                percentage_0_values_new,
                label=f"$N = {N}$",
                **self.plot_params["line_styles"]["data_points"],
                color=cm.tab10(k),
            )
            k += 1

        # 设置图形属性
        ax.set_xlabel(
            "$({\\eta - \\eta_0})/({\\eta_{max} - \\eta_0})$",
            fontsize=self.plot_params["font_sizes"]["axis_label"],
        )
        ax.set_ylabel(
            "$P_{Icos}$", fontsize=self.plot_params["font_sizes"]["axis_label"]
        )

        # ax.set_title(
        #     "Percentage[0] vs η for different N values",
        #     fontsize=self.plot_params["font_sizes"]["title"],
        # )
        ax.tick_params(**self.plot_params["tick_params"])
        ax.legend(
            loc=2, frameon=False, fontsize=self.plot_params["font_sizes"]["legend"]
        )
        ax.set_ylim(0, 1.0)

        return ax

    def plot_percentage_vs_eta_for_each_N(
        self,
        result_data: Dict[str, Any] = None,
        save_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2/plots",
    ) -> None:
        """
        为每个N值单独绘制percentage[0]关于eta_middle的变化关系图，并保存到指定文件夹

        Parameters:
        result_data (Dict[str, Any]): 计算结果数据，如果为None则自动计算
        save_directory (str): 保存图像的目录路径
        """
        if result_data is None:
            result_data = self.calculate_result_data()

        # 确保保存目录存在
        os.makedirs(save_directory, exist_ok=True)

        # 为每个N值单独绘制图形
        for N in sorted(result_data.keys()):
            # 创建图形

            fig, ax = plt.subplots(figsize=self.plot_params["figure"]["figsize"])
            from matplotlib.transforms import Bbox

            ax.set_position(
                Bbox(
                    [
                        [0.125, 0.14999999999999999],
                        [0.9, 0.9],
                    ]
                )
            )
            k = 0
            eta_values = np.array(result_data[N]["eta"])
            percentage_0_values = np.array(result_data[N]["percentage"])[
                :, 0
            ]  # 取percentage[0]
            sele_id = (
                percentage_0_values.shape[0] - 10 + percentage_0_values[-10:-1].argmax()
            )
            eta_values = eta_values[0:sele_id]

            eta_values = (eta_values - eta_values[0]) / (eta_values[-1] - eta_values[0])
            percentage_0_values = percentage_0_values[0:sele_id]

            # 对percentage_0_values进行移动平均
            window_size = 5  # 移动平均窗口大小
            if len(percentage_0_values) >= window_size:
                # 使用卷积进行移动平均
                weights = np.ones(window_size) / window_size
                percentage_0_values_smoothed = np.convolve(
                    percentage_0_values, weights, mode="valid"
                )

                # 调整eta_values长度以匹配平滑后的数据
                start_idx = (window_size - 1) // 2
                end_idx = len(eta_values) - (window_size - 1) // 2
                if window_size % 2 == 0:
                    end_idx = len(eta_values) - (window_size - 1) // 2 + 1

                eta_values_smoothed = eta_values[start_idx:end_idx]

                # 使用平滑后的数据替换原始数据
                eta_values = eta_values_smoothed
                percentage_0_values = percentage_0_values_smoothed

            # 如果点数不足，直接绘制原始数据点
            ax.plot(
                eta_values,
                percentage_0_values,
                label=f"$N = {N}$",
                **self.plot_params["line_styles"]["data_points"],
                color=cm.tab10(k),
            )

            # 设置图形属性
            ax.set_xlabel(
                "$\\frac{\\eta - \\eta_0}{\\eta_{max} - \\eta_0}$",
                fontsize=self.plot_params["font_sizes"]["axis_label"],
            )
            ax.set_ylabel(
                "$P_{Icos}$", fontsize=self.plot_params["font_sizes"]["axis_label"]
            )

            Rvalue = np.sqrt(N / np.array(result_data[N]["max_eta"]) / 16)
            ax.set_title(
                "R/a = %.1f" % (Rvalue),
                fontsize=self.plot_params["font_sizes"]["title"],
            )
            ax.tick_params(**self.plot_params["tick_params"])
            ax.legend(
                loc=2, frameon=False, fontsize=self.plot_params["font_sizes"]["legend"]
            )
            ax.set_ylim(0, 1.0)

            # 保存图形
            save_path = os.path.join(save_directory, f"percentage_vs_eta_N{N}.png")
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            plt.close(fig)  # 关闭图形以释放内存

        print(f"已为{len(result_data)}个不同的N值生成并保存了图像到 {save_directory}")

    def plot_max_density_vs_R(
        self,
        tammes_data: Dict[str, Any] = None,
        save_directory: str = "/mnt/h/gaolijuan_data/data/tammes_res2/max_density_plots",
    ) -> None:
        """
        为每个N值绘制max_density关于半径R的变化关系图，其中R=sqrt(N/16*max_density*max_density)

        Parameters:
        tammes_data (Dict[str, Any]): Tammes数据，如果为None则自动加载
        save_directory (str): 保存图像的目录路径
        """
        if tammes_data is None:
            tammes_data = self.load_tammes_data()

        # 确保保存目录存在
        os.makedirs(save_directory, exist_ok=True)

        # 按N值分组数据
        data_by_N = {}
        for key, data in tammes_data.items():
            N = data["N"]
            max_density = data["max_density"]
            if max_density != 0:
                # 计算R值: R = sqrt(N / (16 * max_density^2))
                R = np.sqrt(N / (16 * max_density * max_density))

                if N not in data_by_N:
                    data_by_N[N] = {"R": [], "max_density": []}

                data_by_N[N]["R"].append(R)
                data_by_N[N]["max_density"].append(max_density)

        # 为每个N值创建单独的图
        for N in sorted(data_by_N.keys()):
            # 创建图形
            fig, ax = plt.subplots(
                figsize=self.plot_params["max_density_plot"]["figsize"]
            )

            # 绘制max_density随R的变化
            R_values = np.array(data_by_N[N]["R"])
            max_density_values = np.array(data_by_N[N]["max_density"])

            ax.plot(
                R_values,
                max_density_values,
                marker=self.plot_params["max_density_plot"]["marker"],
                markersize=self.plot_params["max_density_plot"]["markersize"],
                color=self.plot_params["max_density_plot"]["color"],
                linewidth=self.plot_params["max_density_plot"]["linewidth"],
            )

            # 设置图形属性
            ax.set_xlabel("R", fontsize=12)
            ax.set_ylabel("Max Density", fontsize=12)
            ax.set_title(f"Max Density vs R for N = {N}", fontsize=14)
            ax.grid(True, alpha=0.3)

            # 保存图形
            save_path = os.path.join(save_directory, f"max_density_vs_R_N{N}.png")
            fig.savefig(save_path, dpi=300, bbox_inches="tight")
            plt.close(fig)  # 关闭图形以释放内存

        print(
            f"已为{len(data_by_N)}个不同的N值生成并保存了max_density vs R图像到 {save_directory}"
        )

    def plot_all_max_density_vs_R(
        self,
        ax=None,
        tammes_data: Dict[str, Any] = None,
        save_path: str = "/mnt/h/gaolijuan_data/data/tammes_res2/all_max_density_vs_R.png",
    ) -> plt.Figure:
        """
        在同一图中绘制所有N值的max_density关于半径R的变化关系

        Parameters:
        tammes_data (Dict[str, Any]): Tammes数据，如果为None则自动加载
        save_path (str): 保存图像的路径

        Returns:
        plt.Figure: matplotlib图形对象
        """
        if tammes_data is None:
            tammes_data = self.load_tammes_data()
        if ax is None:
            # 创建图形
            fig, ax = plt.subplots(
                figsize=self.plot_params["all_max_density_plot"]["figsize"]
            )
        # 收集所有数据点
        all_R_values = []
        all_max_density_values = []

        # 遍历所有数据
        for key, data in tammes_data.items():
            N = data["N"]
            max_density = data["max_density"]
            if max_density != 0:
                # 计算R值: R = sqrt(N / (16 * max_density^2))
                R = np.sqrt(N / (16 * max_density * max_density))

                all_R_values.append(R)
                all_max_density_values.append(max_density)

        # 转换为numpy数组
        all_R_values = np.array(all_R_values)
        all_max_density_values = np.array(all_max_density_values)

        # 对相近的R值进行分组并计算平均值和标准差
        # 定义R值的分组间隔
        R_bins = np.arange(all_R_values.min() - 0.05, all_R_values.max() + 0.1, 0.5)
        R_centers = (R_bins[:-1] + R_bins[1:]) / 2

        mean_densities = []
        std_densities = []
        mean_R_values = []

        for i in range(len(R_bins) - 1):
            # 找到在当前bin内的点
            mask = (all_R_values >= R_bins[i]) & (all_R_values < R_bins[i + 1])
            if np.sum(mask) > 0:  # 如果有数据点
                mean_R_values.append(np.mean(all_R_values[mask]))
                mean_densities.append(np.mean(all_max_density_values[mask]))
                std_densities.append(np.std(all_max_density_values[mask]))

        # 转换为numpy数组
        mean_R_values = np.array(mean_R_values)
        mean_densities = np.array(mean_densities)
        std_densities = np.array(std_densities)

        # 使用errorbar绘制带误差线的图
        ax.plot(
            mean_R_values,
            mean_densities,
            **self.plot_params["line_styles"]["data_points"],
        )

        # 设置图形属性
        ax.set_xlabel(
            "$R/a$",
            fontsize=self.plot_params["all_max_density_plot"]["axis_label_fontsize"],
        )
        ax.set_ylabel(
            "$\\eta_{max}$",
            fontsize=self.plot_params["all_max_density_plot"]["axis_label_fontsize"],
        )
        ax.tick_params(**self.plot_params["tick_params"])
        return ax


# 使用示例
if __name__ == "__main__":
    # 创建处理器实例
    processor = TammesResultProcessor()

    data_directory = "/mnt/c/data"
    # 计算result数据
    result = processor.calculate_result_data(data_directory="/mnt/c/data")

    # # 为每个N值单独绘制并保存图像
    # processor.plot_percentage_vs_eta_for_each_N(
    #     result,
    #     save_directory="/mnt/c/data/separate_plots",
    # )
    if os.path.exists(data_directory + "/data.json"):
        with open(data_directory + "/data.json", "r") as f:
            tammes_data = json.load(f)
    # # 新增：为每个N值绘制max_density vs R的关系图
    processor.plot_max_density_vs_R(
        tammes_data, save_directory="/mnt/c/data/tammes_res/max_density_separate_plots"
    )

    fig, axs = plt.subplots(1, 1, figsize=(6.4, 4.8), layout="constrained")

    ax = axs
    # 绘制所有N值在同一图中的percentage[0]随eta的变化关系
    processor.plot_percentage_vs_eta(
        ax=ax, result_data=result, N_list=[476 + 12, 770, 1379, 2161, 3128]
    )
    plt.show()
    # 新增：在同一图中绘制所有N值的max_density vs R关系

    # ax = axs[0]
    # processor.plot_all_max_density_vs_R(
    #     ax=ax,
    #     tammes_data=tammes_data,
    #     save_path="/mnt/c/data/all_max_density_vs_R.png",
    # )
    # fig.align_labels()  # same as fig.align_xlabels(); fig.align_ylabels()
    # fig.align_titles()

    save_path = os.path.join("/mnt/c/data/all_max_density_vs_R.png")
    fig.savefig(save_path, dpi=300, bbox_inches="tight")
    plt.close(fig)  # 关闭图形以释放内存
