# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-12 21:51:55
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 21:44:57
import json
import os
import sys
import zipfile

import matplotlib.pyplot as plt
import numpy as np
from Tammes_result import TammesResultProcessor


def numpy_to_json(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")


if __name__ == "__main__":
    fig = plt.figure(figsize=(20, 12))

    ax = fig.add_subplot(111, position=[0.0, 0.0, 0.65, 1])
    img = plt.imread("Figure5/Figure5a.png")
    img[0:100, :, :] = 255
    ax.imshow(img)

    ax.text(
        60,
        2100,
        "$\\sum_{i<j} |\\mathbf{r}_{ij}|^{-\\alpha}$",
        fontsize=22,
        rotation=90,
    )

    ax.text(553, 590, "$\\alpha = 1$", fontsize=22)
    ax.text(553, 2823, "$\\alpha = \\infty$", fontsize=22)
    ax.axis("off")

    ax2 = fig.add_subplot(111, position=[0.68, 0.08, 0.29, 0.36])

    # 创建处理器实例
    processor = TammesResultProcessor()

    result = json.load(open("Figure5/percentage_vs_eta.json", "r"))
    # 绘制所有N值在同一图中的percentage[0]随eta的变化关系
    processor.plot_percentage_vs_eta(
        ax=ax2, result_data=result, N_list=[476 + 12, 770, 1379, 2161, 3128]
    )

    ax3 = fig.add_subplot(111, position=[0.68, 0.58, 0.29, 0.36])

    with zipfile.ZipFile("Figure5/maxdens_R.zip", "r") as myzip:
        content = myzip.read("maxdens_R.json")
    result = json.loads(content)
    # 新增：为每个N值绘制max_density vs R的关系图
    processor.plot_all_max_density_vs_R(ax=ax3, tammes_data=result)

    ax4 = fig.add_subplot(
        111,
        position=[
            0.85,
            0.6,
            0.11,
            0.11 / 12 * 20,
        ],
    )
    img = plt.imread("/home/zhuguolong/spherical-packing/sphere_packing_3d.png")
    ax4.imshow(img, aspect="auto")
    ax4.axis("off")

    plt.savefig(
        "Figure5/Figure5.png",
        dpi=600,
    )
