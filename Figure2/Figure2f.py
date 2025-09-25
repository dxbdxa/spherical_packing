# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-09-25 20:10:45
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 21:28:43


# -*- coding: utf-8 -*-
# @Author: Xiaobin Dai
# @Date:   2025-08-03 11:18:03
# @Last Modified by:   Xiaobin Dai
# @Last Modified time: 2025-09-25 20:08:52
import json
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from scipy.interpolate import griddata, interp1d
from scipy.ndimage import gaussian_filter

sys.path.append(".")
from utils.phase_diagram import Phase_Diagram


class IsomorphPhaseDiagram_Figure2:
    def __init__(self):
        """
        Initialize the Isomorph phase diagram drawing class

        Parameters:
        data_path (str): Path to the processed data
        """
        self.data_path = None
        self.edp = None
        self.reduced_data_df = None
        self.phase_diagram = None
        self.fig = None
        self.ax = None

    def load_data(self):
        """Load processed data"""

        pass

    def load_boundary(self):
        # Import new boundary line data from CSV file
        boundary_data = pd.read_csv("Figure2/rawdata/boundary_IA.csv")
        # Create interpolation function for new boundary line

        self.boundary_func_new1 = interp1d(
            boundary_data["eta"],
            boundary_data["R"],
            kind="linear",
            fill_value="extrapolate",
        )

        # Import new boundary line data from CSV file
        boundary_data = pd.read_csv("Figure2/rawdata/boundary_AB.csv")

        self.boundary_func_new2 = interp1d(
            boundary_data["eta"],
            boundary_data["R"],
            kind="linear",
            fill_value="extrapolate",
        )

        # Import new boundary line data from CSV file
        boundary_data = pd.read_csv("Figure2/rawdata/boundary_A1A2.csv")

        self.boundary_func_new3 = interp1d(
            boundary_data["R"],
            boundary_data["eta"],
            kind="linear",
            fill_value="extrapolate",
        )

        # Import new boundary line data from CSV file
        boundary_data = pd.read_csv("Figure2/rawdata/boundary_B1B2.csv")

        self.boundary_func_new4 = interp1d(
            boundary_data["eta"],
            boundary_data["R"],
            kind="linear",
            fill_value="extrapolate",
        )

    def find_dominant_state(self, row):
        """

        Determine the dominant state based on the values of isomorph_type_percentage_0 - isomorph_type_percentage_1

        Parameters:
        row (pandas.Series): A row of data

        Returns:
        str: Dominant state name
        """

        R = row["R"]
        eta = row["eta"]

        if R < self.boundary_func_new1(eta):
            return 0
        else:
            if R < self.boundary_func_new2(eta):
                if eta < self.boundary_func_new3(R):
                    return 1
                else:
                    return 2
            else:
                if R < self.boundary_func_new4(eta):
                    return 3
                else:
                    return 4

    def process_data(self):
        """Process data to prepare for phase diagram plotting"""
        phase_data = json.load(open("Figure2/rawdata/phase_data.json", "r"))
        # Create phase diagram instance
        self.phase_diagram = Phase_Diagram(phase_data)

    def setup_plot_style(self):
        """Set plot style parameters"""
        # Custom scatter plot parameters (set different colors for different isomorph states)
        scatter_params = {
            "Rs0": {
                "color": "#07685B",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Icosahedron",
                "marker": "o",
                "s": 68,
            },
            "Rs1": {
                "color": "#0462C7",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Asym-A",
                "marker": "^",
                "s": 80,
            },
            "Rs2": {
                "color": "#02B0AA",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Other",
                "marker": "^",
                "s": 80,
            },
            "Rs3": {
                "color": "#FA6501",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Asym-B",
                "marker": "D",
                "s": 50,
            },
            "Rs4": {
                "color": "#CA0505",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Random",
                "marker": "D",
                "s": 50,
            },
            "Rs5": {
                "color": "#C6C6C2",
                "edgecolors": "k",
                "linewidths": 0.4,
                "zorder": 10,
                "label": "Random",
                "marker": "s",
                "s": 60,
            },
        }
        self.phase_diagram.set_scatter_params(scatter_params)

    def create_plot(self):
        """Create phase diagram"""
        # Plot phase diagram
        self.fig = self.phase_diagram.plot()
        self.ax = self.fig.get_axes()[0]

    def draw_boundary(self):
        eta1 = np.linspace(0.776, 0.84, 100)
        R1 = self.boundary_func_new1(eta1)

        # Additional plot boundary line imported from file
        self.ax.plot(
            R1,
            eta1,
            "#234fda",
            linewidth=self.phase_diagram.default_params["linewidth"],
            linestyle="--",
            label="Boundary IA",
        )

        R3 = np.linspace(15, 19, 100)
        eta3 = self.boundary_func_new3(R3)

        # Additional plot boundary line imported from file
        self.ax.plot(
            R3,
            eta3,
            "#0babd7",
            linewidth=self.phase_diagram.default_params["linewidth"],
            linestyle="--",
            label="Boundary A1A2",
        )

        eta2 = np.linspace(0.774, 0.84, 100)
        R2 = self.boundary_func_new2(eta2)

        # Additional plot boundary line imported from file
        self.ax.plot(
            R2,
            eta2,
            "#234fda",
            linewidth=self.phase_diagram.default_params["linewidth"],
            linestyle="--",
            label="Boundary AB",
        )

        eta4 = np.linspace(0.82, 0.84, 100)
        R4 = self.boundary_func_new4(eta4)

        # Additional plot boundary line imported from file
        self.ax.plot(
            R4,
            eta4,
            "#0babd7",
            linewidth=self.phase_diagram.default_params["linewidth"],
            linestyle="--",
            label="Boundary B1B2",
        )

    def add_gradient_background0(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        eta_boundary1 = np.ones_like(R_mesh) * 0.70
        eta_boundary2 = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep area between two boundary lines
        mask = (eta_mesh >= eta_boundary1) & (eta_mesh <= eta_boundary2)

        # Create gradient background
        # Use proportion of distance to boundary1 to create gradient effect
        distance_range = eta_boundary2 - eta_boundary1
        distance_from_inter = np.abs(eta_mesh - eta_boundary1)
        # Normalize distance for color gradient
        normalized_distance = np.where(
            distance_range > 0, distance_from_inter / distance_range, 0
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        # boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # # Create mask, only keep part above boundary
        # mask = eta_mesh >= boundary_values
        # gradient_colors = np.where(mask, gradient_colors, np.nan)

        newcmap = LinearSegmentedColormap.from_list(
            "Region_edge",
            ["#D6D6D6"] * 1 + ["#ffffff"],
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=1,  # Transparency
            zorder=-10,
        )

    def add_gradient_background1(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        R_boundary1 = np.zeros_like(eta_mesh)
        R_boundary2 = self.boundary_func_new1(eta_mesh)
        R_boundary2[R_boundary2 > 20.0] = 20.0
        # Create mask, only keep area between two boundary lines
        mask = (R_mesh >= R_boundary1) & (R_mesh <= R_boundary2)

        # Create gradient background
        # Use proportion of distance to boundary1 to create gradient effect
        distance_range = R_boundary2 - R_boundary1
        distance_from_inter = np.abs(R_mesh - (R_boundary1 + R_boundary2) / 2)
        # Normalize distance for color gradient
        normalized_distance = np.where(
            distance_range > 0, distance_from_inter / distance_range, 0
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep part above boundary
        mask = eta_mesh >= boundary_values
        gradient_colors = np.where(mask, gradient_colors, np.nan)

        top = mpl.colormaps["Greens_r"].resampled(128)
        bottom = mpl.colormaps["Blues"].resampled(128)

        newcolors = np.vstack(
            (top(np.linspace(0, 1, 128)), bottom(np.linspace(0, 1, 128)))
        )
        newcmap = LinearSegmentedColormap.from_list(
            "RegionI",
            ["#e9f2ee"] * 10 + ["#ffffff7a"],
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=1,  # Transparency
            zorder=-10,
        )

    def add_gradient_background2(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        R_boundary1 = self.boundary_func_new1(eta_mesh)
        R_boundary2 = self.boundary_func_new2(eta_mesh)

        eta_boundary1 = self.boundary_func_new3(R_mesh)
        eta_boundary2 = np.ones_like(eta_mesh) * 0.84

        R_boundary2[R_boundary2 > 20.0] = 20.0
        # Create mask, only keep area between two boundary lines
        mask = (R_mesh >= R_boundary1) & (R_mesh <= R_boundary2)
        mask = mask & (eta_mesh >= eta_boundary1) & (eta_mesh <= eta_boundary2)

        # Create gradient background

        distance_range1 = R_boundary2 - R_boundary1
        distance_from_inter1 = np.abs(2 * R_mesh - (R_boundary1 + R_boundary2))
        g1 = distance_from_inter1 / distance_range1

        distance_range2 = eta_boundary2 - eta_boundary1
        distance_from_inter2 = np.abs(2 * eta_mesh - (eta_boundary1 + eta_boundary2))
        g2 = distance_from_inter2 / distance_range2

        # Normalize distance for color gradient
        normalized_distance1 = np.where(distance_range1 > 0, g1, 0)
        normalized_distance2 = np.where(distance_range2 > 0, g2, 0)
        normalized_distance = np.where(
            normalized_distance1 < normalized_distance1,
            normalized_distance2,
            normalized_distance1,
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep part above boundary
        mask = eta_mesh >= boundary_values
        gradient_colors = np.where(mask, gradient_colors, np.nan)

        top = mpl.colormaps["Greens_r"].resampled(128)
        bottom = mpl.colormaps["Blues"].resampled(128)

        newcolors = np.vstack(
            (top(np.linspace(0, 1, 128)), bottom(np.linspace(0, 1, 128)))
        )
        newcmap = LinearSegmentedColormap.from_list(
            "RegionII",
            ["#ddf5f4"] * 4 + ["#ffffff"],
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=0.8,  # Transparency
            zorder=1,
        )

    def add_gradient_background3(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        R_boundary1 = self.boundary_func_new1(eta_mesh)
        R_boundary2 = self.boundary_func_new2(eta_mesh)

        eta_boundary1 = np.ones_like(eta_mesh) * 0.74
        eta_boundary2 = self.boundary_func_new3(R_mesh)

        R_boundary2[R_boundary2 > 20.0] = 20.0
        # Create mask, only keep area between two boundary lines
        mask = (R_mesh >= R_boundary1) & (R_mesh <= R_boundary2)
        mask = mask & (eta_mesh >= eta_boundary1) & (eta_mesh <= eta_boundary2)

        # Create gradient background

        distance_range1 = R_boundary2 - R_boundary1
        distance_from_inter1 = np.abs(2 * R_mesh - (R_boundary1 + R_boundary2))
        g1 = distance_from_inter1 / distance_range1

        distance_range2 = eta_boundary2 - eta_boundary1
        distance_from_inter2 = np.abs(2 * eta_mesh - (eta_boundary1 + eta_boundary2))
        g2 = distance_from_inter2 / distance_range2

        # Normalize distance for color gradient
        normalized_distance1 = np.where(distance_range1 > 0, g1, 0)
        normalized_distance2 = np.where(distance_range2 > 0, g2, 0)
        normalized_distance = np.where(
            normalized_distance1 < normalized_distance1,
            normalized_distance2,
            normalized_distance1,
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep part above boundary
        mask = eta_mesh >= boundary_values
        gradient_colors = np.where(mask, gradient_colors, np.nan)

        top = mpl.colormaps["Greens_r"].resampled(128)
        bottom = mpl.colormaps["Blues"].resampled(128)

        newcolors = np.vstack(
            (top(np.linspace(0, 1, 128)), bottom(np.linspace(0, 1, 128)))
        )
        newcmap = LinearSegmentedColormap.from_list(
            "RegionIII",
            ["#dde9f7"] * 4 + ["#ffffff"],
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=0.8,  # Transparency
            zorder=1,
            rasterized=True,
        )

    def add_gradient_background4(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        R_boundary1 = self.boundary_func_new2(eta_mesh)
        R_boundary2 = self.boundary_func_new4(eta_mesh)
        R_boundary2[R_boundary2 > 20.0] = 20.0
        # Create mask, only keep area between two boundary lines
        mask = (R_mesh >= R_boundary1) & (R_mesh <= R_boundary2)

        # Create gradient background
        # Use proportion of distance to boundary1 to create gradient effect
        distance_range = R_boundary2 - R_boundary1
        distance_from_inter = np.abs(R_mesh - (R_boundary1 + R_boundary2) / 2)
        # Normalize distance for color gradient
        normalized_distance = np.where(
            distance_range > 0, distance_from_inter / distance_range, 0
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep part above boundary
        mask = eta_mesh >= boundary_values
        gradient_colors = np.where(mask, gradient_colors, np.nan)

        top = mpl.colormaps["Greens_r"].resampled(128)
        bottom = mpl.colormaps["Blues"].resampled(128)

        newcolors = np.vstack(
            (top(np.linspace(0, 1, 128)), bottom(np.linspace(0, 1, 128)))
        )
        newcmap = LinearSegmentedColormap.from_list(
            "RegionIV",
            ["#feeadd"] * 1 + ["#ffffff7a"],
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=1,  # Transparency
            zorder=-10,
            rasterized=True,
        )

    def add_gradient_background5(self):
        """
        Add gradient background between boundary_func_new1 and boundary_func_new2
        """
        # Create mesh grid
        R_vals = np.linspace(5, 20, 200)
        eta_vals = np.linspace(0.76, 0.84, 200)
        R_mesh, eta_mesh = np.meshgrid(R_vals, eta_vals)

        # Calculate distance of each mesh point to two boundary lines
        # For each R value, calculate corresponding eta value
        R_boundary1 = self.boundary_func_new4(eta_mesh)
        R_boundary2 = np.ones_like(eta_mesh) * 20.0
        R_boundary2[R_boundary2 > 20.0] = 20.0
        # Create mask, only keep area between two boundary lines
        mask = (R_mesh >= R_boundary1) & (R_mesh <= R_boundary2)

        # Create gradient background
        # Use proportion of distance to boundary1 to create gradient effect
        distance_range = R_boundary2 - R_boundary1
        distance_from_inter = R_mesh - R_boundary2
        # Normalize distance for color gradient
        normalized_distance = np.where(
            distance_range > 0, distance_from_inter / distance_range, 0
        )

        # Apply mask
        gradient_colors = np.where(mask, normalized_distance, np.nan)

        # Calculate boundary function values
        boundary_values = self.phase_diagram.boundary_func(R_mesh)

        # Create mask, only keep part above boundary
        mask = eta_mesh >= boundary_values
        gradient_colors = np.where(mask, gradient_colors, np.nan)
        newcmap = LinearSegmentedColormap.from_list(
            "RegionIV",
            ["#ffffff7a"] + ["#f9e3e3"] * 3,
        )

        # Draw gradient background
        self.ax.contourf(
            R_mesh,
            eta_mesh,
            gradient_colors,
            levels=10000,
            cmap=newcmap,  # Color map can be changed as needed
            alpha=1,  # Transparency
            zorder=-10,
        )

    def add_subboundary(self, phase_data):
        self.phase_diagram.init_sub_boundary()

        xval = phase_data["R"]

        yval = phase_data["eta"]
        boundary = yval - self.phase_diagram.boundary_func(xval)
        phase_data["states"] = np.array(phase_data["states"])
        phase_data["states"][boundary < 0] = 5
        return phase_data

    def plot_sub_boundary(self):
        phase_data = self.phase_diagram.data
        xval = np.array(phase_data["R"])
        x1 = np.linspace(xval.min(), xval.max(), 100)
        y1 = self.phase_diagram.boundary_func(x1)
        self.ax.plot(
            x1,
            y1,
            "#949494",
            linewidth=self.phase_diagram.default_params["linewidth"],
            linestyle="--",
            label="Boundary B1B2",
        )

    def add_legend(self):
        """Add legend"""
        handles = []
        labels = []
        scatter_params = self.phase_diagram.default_params["scatter_params"]
        idx = np.unique(self.phase_diagram.data["states"]).tolist()
        for i in idx:
            handles.append(
                plt.Line2D(
                    [0],
                    [0],
                    marker="o",
                    color="w",
                    markerfacecolor=scatter_params[f"Rs{i}"]["color"],
                    markersize=8,
                )
            )
            labels.append(scatter_params[f"Rs{i}"]["label"])
        # self.ax.legend(handles, labels, loc="upper right", title="Dominant Isomorph")

    def set_limits(self):
        """Set axis limits"""
        self.ax.set_xlim(5.0, 20.0)
        self.ax.set_ylim(0.76, 0.84)

    def plot(self):
        """Plot the complete phase diagram"""
        # Execute all steps
        self.load_data()
        self.process_data()
        self.setup_plot_style()
        self.phase_diagram.data = self.add_subboundary(self.phase_diagram.data)
        self.create_plot()
        self.plot_sub_boundary()
        self.draw_boundary()
        self.add_gradient_background0()
        self.add_gradient_background1()
        self.add_gradient_background2()
        self.add_gradient_background3()
        self.add_gradient_background4()
        self.add_gradient_background5()
        self.add_legend()
        self.set_limits()

        x_label = "R/a"
        y_label = "η"
        FONT_SIZES = self.phase_diagram.default_params["FONT_SIZES"]
        self.ax.set_xlabel(
            x_label, fontsize=FONT_SIZES["axis_label"], weight="bold", style="italic"
        )
        self.ax.set_ylabel(
            y_label, fontsize=FONT_SIZES["axis_label"], weight="bold", style="italic"
        )

        self.ax.set_xticklabels(
            [" ", 6, 8, 10, 12, 14, 16, 18, 20],
            fontsize=FONT_SIZES["tick_label"],
            weight="bold",
        )
        self.ax.set_yticks([0.76, 0.78, 0.80, 0.82, 0.84])
        self.ax.set_yticklabels(
            ["0.76", "0.78", "0.80", "0.82", "0.84"],
            fontsize=FONT_SIZES["tick_label"],
            weight="bold",
        )
        self.ax.set_rasterized(True)
        return self.fig

    def save_figure(self, filename="isomer_phase_diagram.png", dpi=300):
        """Save figure"""
        if self.fig is not None:
            self.fig.savefig(filename, dpi=dpi, bbox_inches="tight")


# Main execution part
if __name__ == "__main__":
    # Create phase diagram instance and plot
    diagram = IsomorphPhaseDiagram_Figure2()
    diagram.load_boundary()
    diagram.plot()

    # Optional: Save figure
    diagram.save_figure("Figure2/Figure2f.png")