# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 16:39:36
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 16:53:35
import os

import matplotlib.pyplot as plt
import numpy as np


class EntropyContributionPlotter_R20:
    def __init__(self):
        """
        Initialize the entropy contribution plotter
        """

        self.data = None

    def load_data(self):
        """Load data"""

        try:
            self.data = np.loadtxt(
                "Figure4/Figure4i/entropies_data.txt",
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
        labels = ["X Axis", "Y Axis", "Entropy Contribution"]

        for i in range(3):
            col_data = self.data[:, i]
            print(f"{labels[i]}:")
            print(f"  Minimum: {np.min(col_data):.6f}")
            print(f"  Maximum: {np.max(col_data):.6f}")
            print(f"  Mean: {np.mean(col_data):.6f}")
            print(f"  Standard deviation: {np.std(col_data):.6f}")
            print()

    def plot_entropy_contributions_by_index(self, save_path=None):
        """
        Plot three types of entropy contributions varying with index

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
            return

        fig, ax = plt.subplots(figsize=(12, 6))

        # Get three types of entropy contribution data
        global_entropy = self.data[:, 0] - self.data[0, 0]  # Global entropy
        local_entropy = self.data[:, 1] - self.data[0, 1]  # Local entropy
        vibrational_entropy = self.data[:, 2] - self.data[0, 2]  # Vibrational entropy

        # Create index array
        indices = np.arange(len(self.data))

        # Plot three types of entropy contributions varying with index
        ax.plot(indices, global_entropy, label="Global Entropy", linewidth=1.5)
        ax.plot(indices, local_entropy, label="Local Entropy", linewidth=1.5)
        ax.plot(
            indices, vibrational_entropy, label="Vibrational Entropy", linewidth=1.5
        )

        # Set graph properties
        ax.set_xlabel("Index", fontsize=12)
        ax.set_ylabel("Entropy Contribution", fontsize=12)
        ax.set_title("Entropy Contributions vs Index", fontsize=14)
        ax.legend()
        ax.grid(True, alpha=0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Chart saved to: {save_path}")

        plt.show()

    def plot_entropy_bar_chart(self, save_path=None):
        """
        Plot a bar chart of entropy contributions to show the small differences between them

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
            return

        # Calculate mean values
        global_avg = np.mean(self.data[:, 0])
        local_avg = np.mean(self.data[:, 1])
        vibrational_avg = np.mean(self.data[:, 2])

        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6))

        # Set bar chart parameters
        x = np.arange(3)
        heights = [global_avg, local_avg, vibrational_avg]
        labels = ["Global Entropy", "Local Entropy", "Vibrational Entropy"]
        colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

        # Draw bar chart
        bars = ax.bar(
            x, heights, color=colors, alpha=0.7, edgecolor="black", linewidth=0.5
        )

        # Add value labels
        for i, (bar, height) in enumerate(zip(bars, heights)):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + abs(height) * 0.01,
                f"{height:.6f}",
                ha="center",
                va="bottom",
                fontsize=10,
            )

        # Set graph properties
        ax.set_xlabel("Entropy Type", fontsize=12)
        ax.set_ylabel("Average Entropy Contribution", fontsize=12)
        ax.set_title("Comparison of Entropy Contributions", fontsize=14)
        ax.grid(True, alpha=0.3, axis="y")

        # Zoom in on y-axis to better display differences
        y_range = max(heights) - min(heights)
        ax.set_ylim(min(heights) - y_range * 0.1, max(heights) + y_range * 0.2)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Bar chart saved to: {save_path}")

        plt.show()

    def plot_entropy_bar_chart_zoomed(self, save_path=None):
        """
        Plot an enlarged bar chart of entropy contributions to more clearly show the small differences

        Parameters:
        save_path (str, optional): Path to save the image
        """
        if self.data is None:
            print("Please load data first")
            return

        # Calculate mean values
        global_avg = np.mean(self.data[:, 0])
        local_avg = np.mean(self.data[:, 1])
        vibrational_avg = np.mean(self.data[:, 2])

        # Calculate standard deviations
        global_std = np.std(self.data[:, 0])
        local_std = np.std(self.data[:, 1])
        vibrational_std = np.std(self.data[:, 2])

        # Create bar chart
        fig, ax = plt.subplots(figsize=(10, 6))

        # Set bar chart parameters
        x = np.arange(3)
        heights = [global_avg, local_avg, vibrational_avg]
        errors = [global_std, local_std, vibrational_std]
        labels = ["Global\nEntropy", "Local\nEntropy", "Vibrational\nEntropy"]
        colors = ["#1f77b4", "#ff7f0e", "#2ca02c"]

        # Draw bar chart (with error bars)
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

        # Add value labels
        for i, (bar, height) in enumerate(zip(bars, heights)):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                height + errors[i] + abs(height) * 0.01,
                f"{height:.6f}\n±{errors[i]:.6f}",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        # Set graph properties
        ax.set_ylabel("Average Entropy Contribution", fontsize=12)
        ax.set_title(
            "Comparison of Entropy Contributions (with error bars)", fontsize=14
        )
        ax.set_xticks(x)
        ax.set_xticklabels(labels)
        ax.grid(True, alpha=0.3, axis="y")

        # Calculate zoom area: center on minimum value, display smaller range to highlight differences
        min_val = min(heights)
        max_val = max(heights)
        range_val = max_val - min_val
        ax.set_ylim(min_val - range_val * 0.1, max_val + range_val * 0.3)

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Enlarged bar chart saved to: {save_path}")

        plt.show()

    def plot_entropy_bars_per_index(self, save_path=None, max_indices=50, fig=None):
        """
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
        global_entropy = self.data[1:data_length, 0] - self.data[0, 0]
        local_entropy = self.data[1:data_length, 1] - self.data[0, 1]
        vibrational_entropy = self.data[1:data_length, 2] - self.data[0, 2]

        global_entropy *= 5376
        local_entropy *= 5376
        vibrational_entropy *= 5376

        if fig is None:
            # Create bar chart
            fig, ax = plt.subplots(figsize=(6, 3))
        else:
            ax = fig.add_subplot(111)
        ax.set_position([0.14, 0.14999999999999999, 0.88, 0.8])
        # Set bar chart parameters
        bar_width = 0.25
        x_positions = np.arange(1, data_length)

        # Draw horizontal bar charts for three types of entropy contributions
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
        # Set graph properties
        ax.set_ylabel(
            "  ", fontsize=18
        )  # Modified: x-axis label changed to y-axis label
        ax.set_xlabel(
            "$(S_{\\beta}- S_\\mathrm{I})(k_B)$", fontsize=18
        )  # Modified: y-axis label changed to x-axis label
        # ax.legend()
        # ax.grid(True, alpha=0.3)
        ax.set_yticklabels([])
        ax.tick_params(axis="both", which="major", labelsize=16)
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches="tight")
            print(f"Per-index bar chart saved to: {save_path}")
        ax.set_xlim(-1.8, 1.8)
        ax.text(0.4, 0.85 + 0.1, "$R/a = 20.0$", fontsize=16)
        ax.text(0.4, 0.55 + 0.1, "$\eta = 0.840$", fontsize=16)
        ax.annotate(
            "",
            xy=(-1.72, 4),
            xytext=(-1.2, 4),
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
            print(f"Per-index bar chart saved to: {save_path}")


if __name__ == "__main__":
    # Usage example
    plotter = EntropyContributionPlotter_R20(
        "~/spherical-packing/dataproc/draw/release/entropy_contribution"
    )

    # Load data
    if plotter.load_data():
        # Print statistics
        plotter.print_statistics()
        plotter.plot_entropy_bars_per_index("entropy_contribution_20.0.png")
