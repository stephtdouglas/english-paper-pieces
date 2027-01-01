import matplotlib.pyplot as plt
from matplotlib import patches
import numpy as np

from scale_box import add_scale_box
from setup_figure import setup_figure

# Assume a margin on letter paper
margin = 0.5#inches
w = 8.5 - margin*2 #inches
h = 11 - margin*2 #inches

# Octagons are plotted with one face flat along the x-axis
# so they are equally tall and wide
deg_rotate = (45/2)*np.pi/180

def plot_octagons(a,ax):
    """
    Plot a page of tiled octagons and squares

    Inputs
    ------
    a: float, side-length of each octagon and square in inches

    ax: Matplotlib Axes instance on which to plot the shapes
    """
    # Set line widths based on piece size
    thick = min(a,1)
    thin = max(0.5,thick/2)
    # Set axis limits
    ax.set_xlim(0,w)
    ax.set_ylim(0,h)

    # Dimensions
    full_width = a * (1 + np.sqrt(2))
    # radius for mpl is distance from center to vertices
    r1 = full_width / 2
    r2 = a/2
    radius = np.sqrt(r1**2 + r2**2)

    # Initial positions
    x1 = full_width / 2
    y1 = full_width / 2

    # Tiling offset - using semiregular truncated square tiling
    # Then the tiling offset is just the width/height, 
    # They can stack in rows and columns efficiently
    nrows = int(h // full_width) + 1
    ncols = int(w // full_width) + 1

    for i in range(nrows):
        y = y1 + full_width*i
        for j in range(ncols):
            x = x1 + full_width*j

            octa = patches.RegularPolygon((x,y),8,radius=radius,
                                              facecolor="w",edgecolor="Gray",
                                              orientation=deg_rotate,lw=thick)
            ax.add_patch(octa)


if __name__=="__main__":

    # Generate a bunch of pages for different side lengths
    for a in [0.25,0.5,0.75,1,1.125,1.5,2]:
        ## OCTAGONS
        fig, ax = setup_figure(w,h)
        plot_octagons(a,ax)
        add_scale_box(ax,margin)
        # plt.show()
        # break 
        ax.set_axis_off()
        plt.savefig(f"PDFs/octagons_letter_{a:.3f}in.pdf",format="pdf",
                    pad_inches=margin, bbox_inches=None)
        plt.close()