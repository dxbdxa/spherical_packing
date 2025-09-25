# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 16:39:36
# @Last Modified by:   Xiaobin Dai
<<<<<<< HEAD
# @Last Modified time: 2025-09-25 16:45:09
=======
# @Last Modified time: 2025-09-25 16:53:32
>>>>>>> develop
import os

import matplotlib.pyplot as plt
import numpy as np


class EntropyContributionPlotter_R16:
<<<<<<< HEAD
    def __init__(self, file_path):
        """
        初始化熵贡献绘图器

        Parameters:
        file_path (str): entropy_contribution文件路径
        """
        self.file_path = os.path.expanduser(file_path)
        self.data = None

    def load_data(self):
        """加载数据"""

        try:
            import json

            self.raw_data = json.load(open("Figure4/Figure4b/entropies_data.txt"))
            self.percentage = np.loadtxt("Figure4/Figure4b/10_1344.txt")

            self.percentage[3] *= 4
            R = 10.0
            self.data = np.zeros((0, 3))
            self.stddata = np.zeros((0, 3))

            i = 0
            for Types in ["Icos", "Asym-A1", "Asym-A2", "Asym-B1", "Asym-B2"]:
                k1 = 1.77 + i * 0.0002
                k2 = -0.8 - i * 0.045
                log_values = np.array(self.raw_data[Types][str(R)]["log_values"])

                range1 = log_values > k1
                range2 = (log_values > k2) & (log_values < k1)
                range3 = log_values < k2

                vibrational_entropy = (
                    log_values[range1].sum() / 1342 / 3200
                    + np.log(self.percentage[i]) / 1344 * range1.sum() / 1342 / 3200
                )
                local_entropy = (
                    log_values[range2].sum() / 1342 / 3200
                    + np.log(self.percentage[i]) / 1344 * range2.sum() / 1342 / 3200
                )
                global_entropy = (
                    log_values[range3].sum() / 1342 / 3200
                    + np.log(self.percentage[i]) / 1344 * range3.sum() / 1342 / 3200
                )

                vibrational_entropy_std = (
                    log_values[range1].std() * range1.sum() / 1342 / 3200
                )
                local_entropy_std = (
                    log_values[range2].sum() * range2.sum() / 1342 / 3200
                )
                global_entropy_std = (
                    log_values[range3].sum() * range3.sum() / 1342 / 3200
                )

                self.data = np.append(
                    self.data,
                    [[global_entropy, local_entropy, vibrational_entropy]],
                    axis=0,
                )
                self.stddata = np.append(
                    self.data,
                    [[global_entropy_std, local_entropy_std, vibrational_entropy_std]],
                    axis=0,
                )
                i += 1
                pass
            self.data = self.data
            self.stddata = self.data
            np.savetxt("Figure4/Figure4f/entropies_data_std.txt", self.data)
            print(f"成功加载数据，共{len(self.data)}行")
            return True
        except Exception as e:
            print(f"加载数据时出错: {e}")
            return False

    def print_statistics(self):
        """打印数据统计信息"""
        if self.data is None:
            print("请先加载数据")
            return

        print("数据统计信息:")
        print(f"数据点总数: {len(self.data)}")
        print("\n各维度统计:")
=======
    def __init__(self):
        """
        Initialize the entropy contribution plotter
        """

        self.data = None

    def load_data(self):
        """Load data"""

        try:
            self.data = np.loadtxt(
                "Figure4/Figure4h/entropies_data.txt",
            )
            print(f"Data loaded successfully, total {len(self.data)} rows")
            return True
        except Exception as e:
            print(f"Error loading data: {e}")
            return False

    def print_statistics(self):
        """Print data statistics"""
        if self.data is None:
            print("Please load data first")
            return

        print("Data Statistics:")
        print(f"Total data points: {len(self.data)}")
        print("\nStatistics for each dimension:")
>>>>>>> develop
        labels = ["X Axis", "Y Axis", "Entropy Contribution"]

        for i in range(3):
            col_data = self.data[:, i]
            print(f"{labels[i]}:")
<<<<<<< HEAD
            print(f"  最小值: {np.min(col_data):.6f}")
            print(f"  最大值: {np.max(col_data):.6f}")
            print(f"  平均值: {np.mean(col_data):.6f}")
            print(f"  标准差: {np.std(col_data):.6f}")
=======
            print(f"  Minimum: {np.min(col_data):.6f}")
            print(f"  Maximum: {np.max(col_data):.6f}")
            print(f"  Mean: {np.mean(col_data):.6f}")
            print(f"  Standard deviation: {np.std(col_data):.6f}")
>>>>>>> develop
            print()

    def plot_entropy_contributions_by_index(self, save_path=None):
        """
<<<<<<< HEAD
        绘制三种熵贡献随索引的变化图

        Parameters:
        save_path (str, optional): 保存图片的路径
        """
        if self.data is None:
            print("请先加载数据")
=======
        Plot three types of entropy contributions varying with index

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
>>>>>>> develop
            return

        fig, ax = plt.subplots(figsize=(12, 6))

<<<<<<< HEAD
        # 获取三种熵贡献数据
=======
        # Get three types of entropy contribution data
>>>>>>> develop
        global_entropy = self.data[:, 0] - self.data[0, 0]  # Global entropy
        local_entropy = self.data[:, 1] - self.data[0, 1]  # Local entropy
        vibrational_entropy = self.data[:, 2] - self.data[0, 2]  # Vibrational entropy

<<<<<<< HEAD
        # 创建索引数组
        indices = np.arange(len(self.data))

        # 绘制三种熵贡献随索引的变化
=======
        # Create index array
        indices = np.arange(len(self.data))

        # Plot three types of entropy contributions varying with index
>>>>>>> develop
        ax.plot(indices, global_entropy, label="Global Entropy", linewidth=1.5)
        ax.plot(indices, local_entropy, label="Local Entropy", linewidth=1.5)
        ax.plot(
            indices, vibrational_entropy, label="Vibrational Entropy", linewidth=1.5
        )

<<<<<<< HEAD
        # 设置图形属性
=======
        # Set graph properties
>>>>>>> develop
        ax.set_xlabel("Index", fontsize=12)
        ax.set_ylabel("Entropy Contribution", fontsize=12)
        ax.set_title("Entropy Contributions vs Index", fontsize=14)
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
<<<<<<< HEAD
            print(f"图表已保存到: {save_path}")
=======
            print(f"Chart saved to: {save_path}")
>>>>>>> develop

        plt.show()

    def plot_entropy_bar_chart(self, save_path=None):
        """
<<<<<<< HEAD
        绘制熵贡献的柱状图，体现三者的微小差异

        Parameters:
        save_path (str, optional): 保存图片的路径
        """
        if self.data is None:
            print("请先加载数据")
            return

        # 计算平均值
=======
        Plot a bar chart of entropy contributions to show the small differences between them

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
            return

        # Calculate mean values
>>>>>>> develop
        global_avg = np.mean(self.data[:, 0])
        local_avg = np.mean(self.data[:, 1])
        vibrational_avg = np.mean(self.data[:, 2])

<<<<<<< HEAD
        # 创建柱状图
        fig, ax = plt.subplots(figsize=(10, 6))

        # 设置柱状图参数
=======
        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6))

        # Set bar chart parameters
>>>>>>> develop
        x = np.arange(3)
        heights = [global_avg, local_avg, vibrational_avg]
        labels = ["Global Entropy", "Local Entropy", "Vibrational Entropy"]
        colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

<<<<<<< HEAD
        # 绘制柱状图
=======
        # Draw bar chart
>>>>>>> develop
        bars = ax.bar(
            x, heights, color=colors, alpha=0.7, edgecolor="black", linewidth=0.5
        )

<<<<<<< HEAD
        # 添加数值标签
=======
        # Add value labels
>>>>>>> develop
        for i, (bar, height) in enumerate(zip(bars, heights)):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + abs(height) * 0.01,
                f"{height:.6f}",
                ha="center",
                va="bottom",
                fontsize=10,
            )

<<<<<<< HEAD
        # 设置图形属性
=======
        # Set graph properties
>>>>>>> develop
        ax.set_xlabel("Entropy Type", fontsize=12)
        ax.set_ylabel("Average Entropy Contribution", fontsize=12)
        ax.set_title("Comparison of Entropy Contributions", fontsize=14)
        ax.grid(True, alpha=0.3, axis="y")

<<<<<<< HEAD
        # 放大y轴以更好地显示差异
=======
        # Zoom in on y-axis to better display differences
>>>>>>> develop
        y_range = max(heights) - min(heights)
        ax.set_ylim(min(heights) - y_range * 0.1, max(heights) + y_range * 0.2)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
<<<<<<< HEAD
            print(f"柱状图已保存到: {save_path}")
=======
            print(f"Bar chart saved to: {save_path}")
>>>>>>> develop

        plt.show()

    def plot_entropy_bar_chart_zoomed(self, save_path=None):
        """
<<<<<<< HEAD
        绘制放大版熵贡献柱状图，更清楚地体现三者的微小差异

        Parameters:
        save_path (str, optional): 保存图片的路径
        """
        if self.data is None:
            print("请先加载数据")
            return

        # 计算平均值
=======
        Plot an enlarged bar chart of entropy contributions to more clearly show the small differences

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
            return

        # Calculate mean values
>>>>>>> develop
        global_avg = np.mean(self.data[:, 0])
        local_avg = np.mean(self.data[:, 1])
        vibrational_avg = np.mean(self.data[:, 2])

<<<<<<< HEAD
        # 计算标准差
=======
        # Calculate standard deviations
>>>>>>> develop
        global_std = np.std(self.data[:, 0])
        local_std = np.std(self.data[:, 1])
        vibrational_std = np.std(self.data[:, 2])

<<<<<<< HEAD
        # 创建柱状图
        fig, ax = plt.subplots(figsize=(10, 6))

        # 设置柱状图参数
=======
        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6))

        # Set bar chart parameters
>>>>>>> develop
        x = np.arange(3)
        heights = [global_avg, local_avg, vibrational_avg]
        errors = [global_std, local_std, vibrational_std]
        labels = ["Global\nEntropy", "Local\nEntropy", "Vibrational\nEntropy"]
        colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

<<<<<<< HEAD
        # 绘制柱状图（带误差条）
=======
        # Draw bar chart (with error bars)
>>>>>>> develop
        bars = ax.bar(
            x,
            heights,
            yerr=errors,
            capsize=5,
            color=colors,
            alpha=0.7,
            edgecolor="black",
            linewidth=0.5,
            error_kw={"elinewidth": 2},
        )

<<<<<<< HEAD
        # 添加数值标签
=======
        # Add value labels
>>>>>>> develop
        for i, (bar, height) in enumerate(zip(bars, heights)):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + errors[i] + abs(height) * 0.01,
                f"{height:.6f}\n±{errors[i]:.6f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )

<<<<<<< HEAD
        # 设置图形属性
=======
        # Set graph properties
>>>>>>> develop
        ax.set_ylabel("Average Entropy Contribution", fontsize=12)
        ax.set_title(
            "Comparison of Entropy Contributions (with error bars)", fontsize=14
        )
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.grid(True, alpha=0.3, axis="y")

<<<<<<< HEAD
        # 计算放大区域：以最小值为中心，显示更小的范围以突出差异
=======
        # Calculate zoom area: center on minimum value, display smaller range to highlight differences
>>>>>>> develop
        min_val = min(heights)
        max_val = max(heights)
        range_val = max_val - min_val
        ax.set_ylim(min_val - range_val * 0.1, max_val + range_val * 0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
<<<<<<< HEAD
            print(f"放大版柱状图已保存到: {save_path}")
=======
            print(f"Enlarged bar chart saved to: {save_path}")
>>>>>>> develop

        plt.show()

    def plot_entropy_bars_per_index(self, save_path=None, max_indices=50, fig=None):
        """
<<<<<<< HEAD
        绘制每个索引一根柱子的柱状图，显示三种熵贡献

        Parameters:
        save_path (str, optional): 保存图片的路径
        max_indices (int): 最大显示索引数，防止图表过于拥挤
        """
        if self.data is None:
            print("请先加载数据")
            return

        # 限制显示的数据量，避免图表过于拥挤
        data_length = min(len(self.data), max_indices)
        indices = np.arange(1, data_length)

        # 获取三种熵贡献数据（相对于初始值）
=======
        Plot a bar chart with one bar per index, showing three types of entropy contributions

        Parameters:
        save_path (str, optional): Path to save the image
        max_indices (int): Maximum number of indices to display, to prevent chart from being too crowded
        """
        if self.data is None:
            print("Please load data first")
            return

        # Limit the amount of data displayed to avoid cluttering the chart
        data_length = min(len(self.data), max_indices)
        indices = np.arange(1, data_length)

        # Get three types of entropy contribution data (relative to initial value)
>>>>>>> develop
        global_entropy = self.data[1:data_length, 0] - self.data[0, 0]
        local_entropy = self.data[1:data_length, 1] - self.data[0, 1]
        vibrational_entropy = self.data[1:data_length, 2] - self.data[0, 2]

        global_entropy *= 1344
        local_entropy *= 1344
        vibrational_entropy *= 1344

        if fig is None:
<<<<<<< HEAD
            # 创建柱状图
=======
            # Create bar chart
>>>>>>> develop
            fig, ax = plt.subplots(figsize=(6, 3))
        else:
            ax = fig.add_subplot(111)
        ax.set_position([0.14, 0.14999999999999999, 0.88, 0.8])
<<<<<<< HEAD
        # 设置柱状图参数
        bar_width = 0.25
        x_positions = np.arange(1, data_length)

        # 绘制三种熵贡献的横向柱状图
=======
        # Set bar chart parameters
        bar_width = 0.25
        x_positions = np.arange(1, data_length)

        # Draw horizontal bar charts for three types of entropy contributions
>>>>>>> develop
        ax.barh(
            x_positions + bar_width,
            global_entropy,
            bar_width,
            label="Global Entropy",
            color="#FDC7C7",
            alpha=0.7,
        )
        ax.barh(
            x_positions,
            local_entropy,
            bar_width,
            label="Local Entropy",
            color="#BFF3BF",
            alpha=0.7,
        )
        ax.barh(
            x_positions - bar_width,
            vibrational_entropy,
            bar_width,
            label="Vibrational Entropy",
            color="#C5C5FC",
            alpha=0.7,
        )
<<<<<<< HEAD
        # 设置图形属性
        ax.set_ylabel("  ", fontsize=18)  # 修改: x轴标签改为y轴标签
        ax.set_xlabel(
            "$(S_{\\beta}- S_\\mathrm{I})(k_B)$", fontsize=18
        )  # 修改: y轴标签改为x轴标签
=======
        # Set graph properties
        ax.set_ylabel("  ", fontsize=18)  # Modified: x-axis label changed to y-axis label
        ax.set_xlabel(
            "$(S_{\\beta}- S_\\mathrm{I})(k_B)$", fontsize=18
        )  # Modified: y-axis label changed to x-axis label
>>>>>>> develop
        # ax.legend()
        # ax.grid(True, alpha=0.3)
        ax.set_yticklabels([])
        ax.tick_params(axis="both", which="major", labelsize=16)
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
<<<<<<< HEAD
            print(f"每索引柱状图已保存到: {save_path}")
=======
            print(f"Per-index bar chart saved to: {save_path}")
>>>>>>> develop
        ax.set_xlim(-1.8, 1.8)
        ax.text(0.4, 0.85 + 0.1, "$R/a = 16.0$", fontsize=16)
        ax.text(0.4, 0.55 + 0.1, "$\eta = 0.840$", fontsize=16)

        ax.annotate(
            "",
            xytext=(-0.72, 3),
            xy=(-1.2, 3),
            arrowprops=dict(
                linewidth=4.5,
                facecolor="#7cfcfc",
                edgecolor="#7cfcfc",
                arrowstyle="-|>,head_length=0.45, head_width=0.3",
                alpha=1.0,
            ),
        )
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
<<<<<<< HEAD
            print(f"每索引柱状图已保存到: {save_path}")


if __name__ == "__main__":
    # 使用示例
=======
            print(f"Per-index bar chart saved to: {save_path}")


if __name__ == "__main__":
    # Usage example
>>>>>>> develop
    plotter = EntropyContributionPlotter_R16(
        "~/spherical-packing/dataproc/draw/release/entropy_contribution"
    )

<<<<<<< HEAD
    # 加载数据
    if plotter.load_data():
        # 打印统计信息
        plotter.print_statistics()
        plotter.plot_entropy_bars_per_index("entropy_contribution.png")
=======
    # Load data
    if plotter.load_data():
        # Print statistics
        plotter.print_statistics()
        plotter.plot_entropy_bars_per_index("entropy_contribution.png")
>>>>>>> develop
