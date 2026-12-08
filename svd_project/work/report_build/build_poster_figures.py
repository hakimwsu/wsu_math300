"""Regenerate the poster figures from the project's prepared push-up frames."""

from pathlib import Path
import runpy
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import numpy as np
from threadpoolctl import threadpool_limits


project = Path(__file__).resolve().parents[2]
script = project / "work" / "practice.py"
output = project / "poster" / "figures"
output.mkdir(parents=True, exist_ok=True)

# Reuse the same data preparation, update routine, and rank experiments.
# This also regenerates the main script's documented files in outputs/.
sys.argv = [str(script), "--no-show"]
with threadpool_limits(limits=1):
    data = runpy.run_path(str(script), run_name="__main__")
plt.close("all")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 29,
    "axes.labelsize": 30,
    "axes.titlesize": 30,
    "xtick.labelsize": 27,
    "ytick.labelsize": 27,
    "legend.fontsize": 27,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})
blue = "#155E75"
orange = "#C45B28"

fig, axes = plt.subplots(1, 4, figsize=(14.5, 3.45))
for axis, index in zip(axes, [0, 26, 46, 85]):
    axis.imshow(
        data["Y"][:, index].reshape(96, 54),
        cmap="gray", vmin=0, vmax=255, interpolation="nearest",
    )
    axis.set_title(f"Frame {index + 1}", pad=12)
    axis.set_axis_off()
fig.subplots_adjust(left=0, right=1, bottom=0, top=0.80, wspace=0.02)
fig.savefig(output / "timeline.pdf")

fig, axes = plt.subplots(2, 4, figsize=(14.5, 12.6))
original = data["Y"][:, data["frame_index"]].reshape(96, 54)
images = [original] + [data["batch_images"][q] for q in data["ranks"]]
images += [original] + [data["incremental_images"][q] for q in data["ranks"]]
titles = ["Original"] + [f"Batch\nrank {q}" for q in data["ranks"]]
titles += ["Original"] + [f"Incremental\nrank {q}" for q in data["ranks"]]
for axis, pixels, title in zip(axes.flat, images, titles):
    axis.imshow(
        pixels, cmap="gray", vmin=0, vmax=255, interpolation="nearest",
    )
    axis.set_title(title, pad=18)
    axis.set_xticks([0, 53])
    axis.set_yticks([0, 95])
    axis.tick_params(labelsize=25)
for axis in axes[:, 0]:
    axis.set_ylabel("Row (pixels)", fontsize=27)
for axis in axes[1, :]:
    axis.set_xlabel("Column\n(pixels)", fontsize=27)
for axis in axes[:, 1:].flat:
    axis.tick_params(labelleft=False)
fig.subplots_adjust(left=0.09, right=0.99, top=0.90, bottom=0.13, wspace=0.30, hspace=0.37)
fig.savefig(output / "reconstructions.pdf")

fig, axis = plt.subplots(figsize=(14.5, 6.3))
comparison = data["comparison"]
axis.plot(data["ranks"], comparison[:, 1], "o-", color=blue,
          linewidth=3, markersize=13, label="Batch")
axis.plot(data["ranks"], comparison[:, 2], "s--", color=orange,
          linewidth=3, markersize=11, markerfacecolor="white", label="Incremental")
axis.set(xlabel="Retained rank q", ylabel="Relative error (%)")
axis.set_xticks(data["ranks"])
axis.yaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
axis.set_ylim(0, 0.30)
axis.grid(alpha=0.22)
axis.legend(frameon=False)
fig.tight_layout(pad=0.7)
fig.savefig(output / "error-vs-rank.pdf")

fig, axis = plt.subplots(figsize=(14.5, 5.1))
indices = np.arange(1, len(data["s"]) + 1)
axis.semilogy(indices, data["s"], color=blue, linewidth=3, label="Batch")
axis.semilogy(indices, data["s_inc"], "--", color=orange,
              linewidth=3, label="Incremental, uncapped")
axis.set(xlabel="Singular-value index", ylabel="Singular value")
axis.set_xticks([1, 20, 40, 60, 80, 92])
axis.grid(alpha=0.22)
axis.legend(frameon=False)
fig.tight_layout(pad=0.7)
fig.savefig(output / "spectrum.pdf")
plt.close("all")
print(f"Saved four poster figures in {output}")
