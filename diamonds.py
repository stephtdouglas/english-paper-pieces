import matplotlib.pyplot as plt
import numpy as np

from scale_box import add_scale_box
from setup_figure import setup_figure

# Assume a margin on letter paper
margin = 0.5#inches
w = 8.5 - margin*2 #inches
h = 11 - margin*2 #inches

def plot_diamonds_6pt(a,ax,mark=None):
    """
    Plot a page of tiled diamonds, with option to sub-divide
    each diamond into a jewel + a triangle. NOTE: if sub-dividing, 
    the jewels & triangles will be half the size of the diamonds, 
    according to standard EPP measurements. For example, 2-inch 
    diamonds will be divided into 1-inch jewels & triangles.

    Inputs
    ------
    a: float, side-length of each diamond in inches

    ax: Matplotlib Axes instance on which to plot the shapes

    mark: string (Optional) additional shape marks to draw. 
        Allowed options: "jewel" or "jewels" (default=None)
    """
    # Set line widths based on piece size
    thick = min(a,1)
    thin = max(0.5,thick/2)

    # Plot vertical lines
    vsep = a*np.sqrt(3)/2
    vlocs = np.arange(0,w,vsep)
    for vloc in vlocs:
        ax.axvline(vloc,color="Gray",lw=thick)

    # Plot angled lines
    m = 1/np.sqrt(3)
    ncols = 2*h/(3*a)
    # Find the lowest line that will appear above the x-axis
    # if x=w, y=mx+b -> b=y-mx=0-(m*w)
    min_b = -1*m*w
    n_low = min_b // vsep
    blow = (a/2) + n_low * vsep
    yintercepts = np.arange(blow,h,a)
    xvals = np.linspace(0,w,10)
    for b in yintercepts:
        yvals = m*xvals + b
        ax.plot(xvals,yvals,color="Gray",lw=thick)

    # If requested, subdivide into other shapes
    # So far, only jewels/eq triangles are implemented
    # Chopping off one end of each diamond to make a jewel at half the size
    if (mark=="jewel") or (mark=="jewels"):
        print(f"NOTE: jewels and equilateral triangles printed at {a/2:.3f}in, which is half of the requested a value of {a:.3f}in")
        m = -1/np.sqrt(3)
        # Find the highest line needed
        # if x=w, y=mx+b -> b=y-mx=0-(m*w)
        b1 = a/2
        yintercepts = np.arange(b1,h+ncols*a,a*2)
        xvals = np.linspace(0,w,10)
        for b in yintercepts:
            yvals = m*xvals + b
            ax.plot(xvals,yvals,color="Gray",lw=thin)

def plot_diamonds_npt(a,ax,n=8,p=None):
    """
    Plot a page of tiled diamonds. 

    Inputs
    ------
    a: float, side-length of each diamond in inches

    ax: Matplotlib Axes instance on which to plot the shapes

    n: integer, number of diamonds that make a complete shape when their
                points are tiled together. (Default=8)
    
    p: float (optional), angle of the diamond's narrow point in degrees. 
                If p is provided, any value for n will be ignored

    """
    # Calculate the diamond point size
    if p is None:
        p = 360 / n # degrees
    else:
        n = 360 / p 
    prad = p * np.pi / 180 # radians
    print(f"{n} points and {p:.1f} degrees at the point")
    # print(n,p,prad)

    # Set line widths based on piece size
    thick = min(a,1)
    thin = max(0.5,thick/2)

    ### Calculate slope of angled lines
    rise = np.cos(prad) # times a, but it will cancel out
    run = np.sin(prad) # times a, but it will cancel out
    m = rise / run
    piece_height = rise + a
    piece_width = run * a
    ncols = int(h // piece_height) + 1

    # Find the lowest line that will appear above the x-axis
    # if x=w, y=mx+b -> b=y-mx=0-(m*w)
    min_b = -1*m*w
    n_low = min_b // piece_width
    blow = rise * a + n_low * piece_width
    yintercepts = np.arange(blow,h,a)

    # Plot vertical lines
    vlocs = np.arange(0,w,piece_width)
    for vloc in vlocs:
        ax.axvline(vloc,color="Gray",lw=thick)

    # Plot angled lines
    xvals = np.linspace(0,w,10)
    for b in yintercepts:
        yvals = m*xvals + b
        ax.plot(xvals,yvals,color="Gray",lw=thick)



if __name__=="__main__":
    # Generate a bunch of pages for different side lengths
    for a in [0.25,0.5,0.75,1,1.125,1.5,2]:
        ## 8-POINT DIAMONDS
        fig, ax = setup_figure(w,h)
        plot_diamonds_npt(a,ax,n=8)
        add_scale_box(ax,margin)
        ax.set_axis_off()
        plt.savefig(f"PDFs/diamonds_8pt_letter_{a:.3f}in.pdf",format="pdf",
                    pad_inches=margin, bbox_inches=None)
        plt.close()

        ## 6-POINT DIAMONDS
        fig, ax = setup_figure(w,h)
        plot_diamonds_6pt(a,ax)
        add_scale_box(ax,margin)
        ax.set_axis_off()
        plt.savefig(f"PDFs/diamonds_6pt_letter_{a:.3f}in.pdf",format="pdf",
                    pad_inches=margin, bbox_inches=None)
        plt.close()

        ## JEWELS
        fig, ax = setup_figure(w,h)
        # To get a jewel of the desired size, need to start with
        # diamonds that are 2x as large as desired
        plot_diamonds_6pt(a*2,ax,mark="jewel")
        add_scale_box(ax,margin)
        ax.set_axis_off()
        plt.savefig(f"PDFs/jewels_letter_{a:.3f}in.pdf",format="pdf",
                    pad_inches=margin, bbox_inches=None)
        plt.close()