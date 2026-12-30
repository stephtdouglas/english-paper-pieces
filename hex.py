import matplotlib.pyplot as plt
from matplotlib import patches
import numpy as np

from scale_box import add_scale_box

# Assume a margin on letter paper
margin = 0.75#inches
w = 8.5 - margin*2 #inches
h = 11 - margin*2 #inches

# Hexagons are plotted with one face flat along the x-axis
# so they are wider than they are tall
deg30 = 30*np.pi/180

def plot_hexagons(a,ax,mark=None):
    """
    Plot a page of tiled hexagons, with option to sub-divide
    each hexagon into other shapes

    Inputs
    ------
    a: float, side-length of each hexagon in inches

    ax: Matplotlib Axes instance on which to plot the shapes

    mark: string (Optional) additional shape marks to draw. 
        Allowed options: "kite", "kites", or "half" (default=None)
    """
    # Set line widths based on piece size
    thick = min(a,1)
    thin = max(0.5,thick/2)
    # Set axis limits
    ax.set_xlim(0,w)
    ax.set_ylim(0,h)

    # Initial positions
    x1 = a
    y1 = a*np.sqrt(3)/2

    # Tiling geometry
    height_one = np.sqrt(3)*a
    vert_step = height_one
    width_one = 2*a
    width_tiled = width_one + a/2 # width of two tiled columns
    width_two = 2*width_one
    tile_xstep = 3*a/2
    col2_xstep = 3*a
    tile_ystep = a*np.sqrt(3)/2

    nstack = int(h // height_one)
    ncol_pairs = int(w // width_tiled)
    ncol_pairs += 1
    # print(nstack,ncol_pairs)

    # Plot the hexagons themselves
    for j in range(ncol_pairs):
        # First column
        x = x1 + col2_xstep * j
        for i in range(nstack):
            y = y1 + vert_step*i
            hexa = patches.RegularPolygon((x,y),6,radius=a,
                                      facecolor="w",edgecolor="Gray",
                                      orientation=deg30,lw=thick)
            ax.add_patch(hexa)

        # Second, tiled column
        x = x1 + tile_xstep + col2_xstep * j
        for i in range(nstack):
            y = y1 + tile_ystep + vert_step*i
            hexa = patches.RegularPolygon((x,y),6,radius=a,
                                      facecolor="w",edgecolor="Gray",
                                      orientation=deg30,lw=thick)
            ax.add_patch(hexa)

    # If requested, subdivide into other shapes
    if (mark=="kites") or (mark=="kite"):
        m = np.sqrt(3)/3
        # Find the first y-intercept because the hexagons are offset from the y-axis
        # Specifically, my first reference point is at x=a/4,y=a*sqrt(3)/4
        # b = a*np.sqrt(3)/4 - m*(a/4)
        b1pos = a*np.sqrt(3)/4 - m*a/4

        # For the negatively-sloped line
        b1neg = a*3*np.sqrt(3)/4 + m*a/4
        # Find the lowest line that will appear above the x-axis
        # if x=w, y=mx+b -> b=y-mx=0-(m*w)
        min_b = -1*m*w
        n_low = min_b // vert_step
        # Set the lowest y-intercept values appropriately
        blow_pos = b1pos + n_low * vert_step
        yint_pos = np.arange(blow_pos,h,vert_step)
        bhigh_neg = h - n_low * vert_step
        yint_neg = np.arange(b1neg,bhigh_neg,vert_step)
        xvals = np.linspace(0,w,10)
        # Vertical lines
        for j in range(ncol_pairs):
            x = x1 + col2_xstep * j
            ax.axvline(x,color="Gray",lw=thin)
            x = x1 + tile_xstep + col2_xstep * j
            ax.axvline(x,color="Gray",lw=thin)

        # Diagonal lines
        for b in yint_pos:
            yvals = m*xvals + b
            ax.plot(xvals,yvals,color="Gray",lw=thin)
        for b in yint_neg:
            yvals = -1*m*xvals + b
            ax.plot(xvals,yvals,color="Gray",lw=thin)

    elif mark=="half":
        # (asqrt(3)-0)/(3a/2-a/2) = sqrt(3)/(2/2) = sqrt(3)
        m = np.sqrt(3)
        # Find the first y-intercept because the hexagons are offset from the y-axis
        # Specifically, my first reference point is at x=a/2,y=0
        # b = y-mx
        b1 = -0.5*m*a
        # Find the lowest line that will appear above the x-axis
        # if x=w, y=mx+b -> b=y-mx=0-(m*w)
        min_b = -1*m*w
        n_low = min_b // vert_step
        # Set the lowest y-intercept values appropriately
        blow = b1 + n_low * vert_step
        yintercepts = np.arange(blow,h,vert_step)
        xvals = np.linspace(0,w,10)
        for b in yintercepts:
            yvals = m*xvals + b
            ax.plot(xvals,yvals,color="Gray",lw=thin)








if __name__=="__main__":

    # Generate a bunch of pages for different side lengths
    for a in [0.25,0.5,0.75,1,1.125,1.5,2,2.25,2.5,3]:
        ## HEXAGONS
        plt.figure(figsize=(w,h))
        ax = plt.subplot(111)
        plot_hexagons(a,ax)
        add_scale_box(ax,margin)
        ax.set_axis_off()
        # plt.show()
        plt.savefig(f"PDFs/hexagons_letter_{a:.3f}in.pdf",format="pdf",
                    bbox_inches="tight",pad_inches=margin)
        plt.close()

        ## HALF-HEXAGONS
        plt.figure(figsize=(w,h))
        ax = plt.subplot(111)
        plot_hexagons(a,ax,mark="half")
        add_scale_box(ax,margin)
        ax.set_axis_off()
        plt.savefig(f"PDFs/halfhex_letter_{a:.2f}in.pdf",format="pdf",
                    bbox_inches="tight",pad_inches=margin)
        plt.close()

        ## KITES
        ## Crowns: two kites together, only cut half the lines
        plt.figure(figsize=(w,h))
        ax = plt.subplot(111)
        plot_hexagons(a,ax,mark="kite")
        add_scale_box(ax,margin)
        ax.set_axis_off()
        # plt.show()
        plt.savefig(f"PDFs/kites_letter_{a:.3f}in.pdf",format="pdf",
                    bbox_inches="tight",pad_inches=margin)
        plt.close()