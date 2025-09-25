# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 15:05:11
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:13:16
import os

import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial.distance import pdist, squareform


class GeoPairCorr:
    def __init__(self, xyz_file=None):
        """
        初始化GeoPairCorr类

        Parameters:
        xyz_file (str): .xyz文件路径
        """
        self.positions = None
        self.defect_particles = None
        self.voronoi_vertices = None
        self.voronoi_regions = None
        self.voronoi_ridge_points = None
        self._distance_matrix = None  # 缓存距离矩阵
        self.scheme_img_path = (
            "/home/zhuguolong/spherical-packing/project/Experiment/scheme_figure1c.bmp"
        )
        if xyz_file is not None:
            self.load_xyz(xyz_file)

    def load_xyz(self, xyz_file):
        """
        读取.xyz文件中的粒子位置信息

        Parameters:
        xyz_file (str): .xyz文件路径
        """
        if not isinstance(xyz_file, str):
            raise TypeError("xyz_file must be a string.")
        if not os.path.exists(xyz_file):
            raise FileNotFoundError(f"File not found: {xyz_file}")

        try:
            with open(xyz_file, "r") as f:
                lines = f.readlines()
        except Exception as e:
            raise IOError(f"Error reading file {xyz_file}: {e}")

        # 跳过前两行(粒子数和注释)
        data_lines = lines[2:]

        positions = []
        for line in data_lines:
            parts = line.strip().split()
            if len(parts) >= 4:  # 格式: type x y z
                try:
                    x, y, z = float(parts[1]), float(parts[2]), float(parts[3])
                    positions.append([x, y, z])
                except ValueError:
                    continue  # 跳过无效行

        self.positions = np.array(positions)
        if self.positions.size == 0:
            raise ValueError("No valid particle data found in the file.")

        # 确保粒子在单位球面上
        norms = np.linalg.norm(self.positions, axis=1)
        self.positions = self.positions / norms[:, np.newaxis]
        self._distance_matrix = None  # 清除缓存

    def voronoi_analysis(self):
        """
        计算球面上粒子的Voronoi邻接关系

        :param positions: 粒子位置 (n_particles, 3)
        :return: 邻接列表
        """
        positions = self.positions
        try:
            from scipy.spatial import SphericalVoronoi
        except ImportError:
            raise ImportError("需要安装scipy库来计算Voronoi分解")

        # 使用SphericalVoronoi计算球面Voronoi图
        sv = SphericalVoronoi(positions, radius=np.linalg.norm(positions[0]))
        sv.sort_vertices_of_regions()

        # 构建邻接关系
        neighbors = {}
        for i in range(len(positions)):
            neighbors[i] = []

        # 根据共享Voronoi区域边界的粒子建立邻接关系
        for i, region in enumerate(sv.regions):
            for j in range(len(region)):
                vertex_idx1 = region[j]
                vertex_idx2 = region[(j + 1) % len(region)]

                # 找到共享这条边的两个区域
                for k in range(i + 1, len(sv.regions)):
                    other_region = sv.regions[k]
                    if vertex_idx1 in other_region and vertex_idx2 in other_region:
                        # 粒子i和k是邻居
                        if k not in neighbors[i]:
                            neighbors[i].append(k)
                        if i not in neighbors[k]:
                            neighbors[k].append(i)
                        break

        # 计算每个粒子的配位数
        coordination_numbers = np.zeros(len(self.positions))

        # 统计每个粒子作为Voronoi区域顶点的次数
        for i in neighbors:
            coordination_numbers[i] = len(neighbors[i])

        # 识别配位数不为6的缺陷粒子
        self.defect_particles = np.where(coordination_numbers != 6)[0]

        return coordination_numbers

    def geodesic_distance(self, pos1, pos2):
        """
        计算两个单位球面上点之间的测地线距离

        Parameters:
        pos1, pos2 (array): 两个点的坐标

        Returns:
        float: 测地线距离
        """
        # 计算夹角
        dot_product = np.dot(pos1, pos2)
        # 限制在[-1, 1]范围内以避免数值误差
        dot_product = np.clip(dot_product, -1.0, 1.0)
        angle = np.arccos(dot_product)
        return angle

    def compute_geodesic_distances(self):
        """
        计算所有粒子对之间的测地线距离矩阵

        Returns:
        ndarray: 测地线距离矩阵
        """
        if self._distance_matrix is not None:
            return self._distance_matrix

        n_particles = len(self.positions)
        if n_particles == 0:
            raise ValueError("No particle positions loaded.")

        # 使用pdist进行向量化计算
        def spherical_distance(u, v):
            dot = np.dot(u, v)
            dot = np.clip(dot, -1.0, 1.0)
            return np.arccos(dot)

        distances = pdist(self.positions, metric=spherical_distance)
        distance_matrix = squareform(distances)
        self._distance_matrix = distance_matrix
        return distance_matrix

    def geodesic_pair_correlation(self, bin_count=20, max_distance=None):
        """
        计算测地线对关联函数

        Parameters:
        bin_count (int): 直方图bins数量
        max_distance (float): 最大距离(默认为π，即球面直径)

        Returns:
        tuple: (r_values, g_r) 分别为距离值和关联函数值
        """
        if not isinstance(bin_count, int) or bin_count <= 0:
            raise ValueError("bin_count must be a positive integer.")

        if max_distance is None:
            max_distance = np.pi
        elif not isinstance(max_distance, (int, float)) or max_distance <= 0:
            raise ValueError("max_distance must be a positive number.")

        # 计算所有粒子对之间的测地线距离
        distance_matrix = self.compute_geodesic_distances()

        # 获取上三角矩阵(排除对角线)
        distances = distance_matrix[np.triu_indices_from(distance_matrix, k=1)]

        # 计算直方图
        hist, bin_edges = np.histogram(
            distances, bins=bin_count, range=(0, max_distance)
        )

        # 计算每个bin的中点
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

        # 计算理想气体在球面上的分布
        # 对于二维球面，面积元素为 sin(θ)dθdφ
        # 在测地线距离r下，对应的面积为 2π*sin(r)
        shell_volumes = 2 * np.pi * np.sin(bin_centers) * (bin_edges[1] - bin_edges[0])

        # 归一化
        # 总对数
        total_pairs = len(distances)
        # 平均密度(在单位球面上)
        density = len(self.positions) / (4 * np.pi)

        # 计算g(r)
        g_r = (hist / total_pairs) / shell_volumes * bin_count / 2 / 2

        return bin_centers, g_r

    def defect_geodesic_pair_correlation(self, bin_count=20, max_distance=None):
        """
        计算缺陷粒子的测地线对关联函数

        Parameters:
        bin_count (int): 直方图bins数量
        max_distance (float): 最大距离(默认为π，即球面直径)

        Returns:
        tuple: (r_values, g_r) 分别为距离值和关联函数值
        """
        if not isinstance(bin_count, int) or bin_count <= 0:
            raise ValueError("bin_count must be a positive integer.")

        if max_distance is None:
            max_distance = np.pi
        elif not isinstance(max_distance, (int, float)) or max_distance <= 0:
            raise ValueError("max_distance must be a positive number.")

        # 首先进行Voronoi分析以识别缺陷粒子
        self.voronoi_analysis()

        # 如果没有缺陷粒子，返回None或抛出异常
        if len(self.defect_particles) == 0:
            raise ValueError("No defect particles found.")

        # 只计算缺陷粒子之间的距离
        defect_positions = self.positions[self.defect_particles]

        # 计算缺陷粒子间的测地线距离
        def spherical_distance(u, v):
            dot = np.dot(u, v)
            dot = np.clip(dot, -1.0, 1.0)
            return np.arccos(dot)

        distances = pdist(defect_positions, metric=spherical_distance)

        # 只考虑缺陷粒子对，排除同一粒子的距离(对角线)
        if len(defect_positions) > 1:
            # 计算直方图
            hist, bin_edges = np.histogram(
                distances, bins=bin_count, range=(0, max_distance)
            )
        else:
            # 如果只有一个缺陷粒子，则没有粒子对
            hist, bin_edges = np.histogram([], bins=bin_count, range=(0, max_distance))

        # 计算每个bin的中点
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

        # 计算理想气体在球面上的分布
        # 对于二维球面，面积元素为 sin(θ)dθdφ
        # 在测地线距离r下，对应的面积为 2π*sin(r)
        shell_volumes = 2 * np.pi * np.sin(bin_centers) * (bin_edges[1] - bin_edges[0])

        # 归一化
        # 总对数
        total_pairs = len(distances)
        # 缺陷粒子的平均密度(在单位球面上)
        defect_density = len(defect_positions)

        # 计算g(r)
        # 避免除以零的情况
        if defect_density > 0 and np.any(shell_volumes > 0):
            g_r = (hist / total_pairs) / shell_volumes * bin_count / 2 / 2
        else:
            g_r = np.zeros_like(bin_centers)

        return bin_centers, g_r

    def batch_geodesic_pair_correlation(
        self, xyz_files, bin_count=20, max_distance=None
    ):
        """
        批量处理多个.xyz文件并计算每个文件的测地线对关联函数

        Parameters:
        xyz_files (list): .xyz文件路径列表
        bin_count (int): 直方图bins数量
        max_distance (float): 最大距离

        Returns:
        tuple: (r_values, g_r_list, filenames) 距离值、关联函数列表和文件名列表
        """
        if not isinstance(xyz_files, list) or not all(
            isinstance(f, str) for f in xyz_files
        ):
            raise TypeError("xyz_files must be a list of strings.")

        all_g_r = []
        r_values = None
        filenames = []

        for xyz_file in xyz_files:
            # 加载数据
            self.load_xyz(xyz_file)

            # 计算对关联函数
            r_vals, g_r = self.geodesic_pair_correlation(bin_count, max_distance)

            if r_values is None:
                r_values = r_vals

            all_g_r.append(g_r)
            filenames.append(os.path.basename(xyz_file))

        return r_values, all_g_r, filenames

    def batch_defect_geodesic_pair_correlation(
        self, xyz_files, bin_count=20, max_distance=None
    ):
        """
        批量处理多个.xyz文件并计算每个文件的缺陷粒子测地线对关联函数

        Parameters:
        xyz_files (list): .xyz文件路径列表
        bin_count (int): 直方图bins数量
        max_distance (float): 最大距离

        Returns:
        tuple: (r_values, g_r_list, filenames) 距离值、关联函数列表和文件名列表
        """
        if not isinstance(xyz_files, list) or not all(
            isinstance(f, str) for f in xyz_files
        ):
            raise TypeError("xyz_files must be a list of strings.")

        all_g_r = []
        r_values = None
        filenames = []

        for xyz_file in xyz_files:
            # 加载数据
            self.load_xyz(xyz_file)

            # 计算缺陷粒子对关联函数
            r_vals, g_r = self.defect_geodesic_pair_correlation(bin_count, max_distance)

            if r_values is None:
                r_values = r_vals

            all_g_r.append(g_r)
            filenames.append(os.path.basename(xyz_file))

        return r_values, all_g_r, filenames

    def plot_geodesic_pair_correlation(
        self,
        r_values,
        g_r_data,
        filenames=None,
        title="Geodesic Pair Correlation Function",
        save_path=None,
    ):
        """
        绘制测地线对关联函数（支持多个样本）

        Parameters:
        r_values (ndarray): 距离值
        g_r_data (ndarray or list): 关联函数值（单个数组或数组列表）
        filenames (list): 文件名列表（可选）
        title (str): 图标题
        save_path (str): 保存路径(可选)
        """
        plt.figure(figsize=(10, 6))
        labels = ["Icosahedron", "Asym-A1", "Asym-A2", "Asym-B1", "Asym-B2"]
        # 如果g_r_data是列表，说明有多个样本
        if isinstance(g_r_data, list):
            for i, g_r in enumerate(g_r_data):
                label = labels[i]
                plt.plot(r_values, g_r, "o-", linewidth=2, label=label)
            plt.legend(frameon=False, fontsize=14)
        else:
            # 单个样本的情况
            plt.plot(r_values, g_r_data, "o-", linewidth=2)

        plt.xlabel("Geodesic Distance")
        plt.ylabel("$g_dd(\\theta)$")
        plt.title(title)
        plt.grid(True)

        if save_path:
            plt.savefig(save_path)
        plt.show()

    def plot_defect_geodesic_pair_correlation(
        self, r_values, g_r_data, ax=None, fig=None
    ):
        from scipy.interpolate import make_interp_spline

        """
        绘制缺陷粒子测地线对关联函数（支持多个样本）

        Parameters:
        r_values (ndarray): 距离值
        g_r_data (ndarray or list): 关联函数值（单个数组或数组列表）
        filenames (list): 文件名列表（可选）
        title (str): 图标题
        save_path (str): 保存路径(可选)
        """
        labels = ["Icosahedron", "Asym-A1", "Asym-A2", "Asym-B1", "Asym-B2"]
        labelcolors = [
            "#07685b",
            "#0462c7",
            "#02b0aa",
            "#fa6501",
            "#ca0505",
        ]

        if ax is None:
            if fig is None:
                # 创建图形和两个子图，水平排列
                fig = plt.figure(figsize=(12, 8))
                ax = fig.add_subplot()

            else:
                ax = fig.add_subplot()

        # 如果g_r_data是列表，说明有多个样本
        if isinstance(g_r_data, list):
            for i, g_r in enumerate(g_r_data):
                # 移除NaN值
                valid_indices = ~np.isnan(g_r)
                if np.sum(valid_indices) > 1:  # 至少需要2个点进行插值
                    r_valid = r_values[valid_indices]
                    g_r_valid = g_r[valid_indices]
                    # 创建样条插值函数
                    spline = make_interp_spline(r_valid, g_r_valid, k=3)
                    # # 生成平滑曲线
                    r_smooth = np.linspace(r_valid.min(), r_valid.max(), 200)
                    g_r_smooth = spline(r_smooth)
                    # 绘制平滑曲线
                    ax.plot(r_smooth, g_r_smooth, linewidth=2, color=labelcolors[i])
                    # 使用scatter绘制原始数据点，使用不同标记
                    ax.scatter(
                        r_values,
                        g_r,
                        marker="o",
                        s=30,
                        color=labelcolors[i],
                        alpha=0.7,
                        label=labels[i],
                    )
                else:
                    ax.plot(r_values, g_r, linewidth=2, color=plt.cm.tab10(i))
                    ax.scatter(
                        r_values,
                        g_r,
                        marker="o",
                        s=30,
                        color=plt.cm.tab10(i),
                        alpha=0.7,
                        label=labels[i],
                    )
            leg = ax.legend(frameon=False, fontsize=16)
            for text, color in zip(leg.get_texts(), labelcolors):
                text.set_color(color)

        else:
            # 单个样本的情况
            from scipy.interpolate import UnivariateSpline

            # 移除NaN值
            valid_indices = ~np.isnan(g_r_data)
            if np.sum(valid_indices) > 1:  # 至少需要2个点进行插值
                r_valid = r_values[valid_indices]
                g_r_valid = g_r_data[valid_indices]
                # 创建样条插值函数
                spline = UnivariateSpline(r_valid, g_r_valid, s=0.5)
                # 生成平滑曲线
                r_smooth = np.linspace(r_valid.min(), r_valid.max(), 200)
                g_r_smooth = spline(r_smooth)
                # 绘制平滑曲线
                ax.plot(r_smooth, g_r_smooth, linewidth=2, color="red")
                # 使用scatter绘制原始数据点
                ax.scatter(r_values, g_r_data, marker="o", s=30, color="red", alpha=0.7)
            else:
                ax.plot(r_values, g_r_data, linewidth=2, color="red")
                ax.scatter(r_values, g_r_data, marker="o", s=30, color="red", alpha=0.7)

        ax.vlines(
            np.pi * 0.35, 0, 1.5, color="#49a942", linewidth=1, linestyles="dashed"
        )
        ax.vlines(
            np.pi * 0.65, 0, 1.5, color="#1ea7d4", linewidth=1, linestyles="dashed"
        )
        ax.vlines(np.pi, 0, 1.5, color="#ee2b2b", linewidth=1, linestyles="dashed")
        ax.set_xlim(0, np.pi)
        ax.set_ylim(0.05, 1.32)
        ax.tick_params(axis="both", which="major", labelsize=16)
        ax.set_xticks(
            [0, np.pi / 4, np.pi / 2, np.pi / 4 * 3, np.pi],
            ["0", "$\\pi/4$", "$\\pi/2$", "$3\\pi/4$", "$\\pi$"],
        )
        ax.set_xlabel("$\\theta$(rad)", fontsize=20)
        ax.set_ylabel("$g_\mathrm{dd}(\\theta)$", fontsize=20)
        ax.set_position([0.1, 0.15, 0.82, 0.8])
        ax.text(np.pi * 0.35 - 0.05, 1.35, "$\\~{\\theta}_1$", fontsize=18)
        ax.text(np.pi * 0.65 - 0.05, 1.35, "$\\~{\\theta}_2$", fontsize=18)
        ax.text(np.pi - 0.05, 1.35, "$\\~{\\theta}_3$", fontsize=18)
        ax2 = fig.add_subplot(111, position=[0.15, 0.65, 0.27, 0.27])
        ax2.imshow(plt.imread(self.scheme_img_path))
        ax2.axis("off")
