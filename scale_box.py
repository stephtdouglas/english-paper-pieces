import matplotlib.pyplot as plt 
from matplotlib import patches

def add_scale_box(ax,margin=0.75):
    w = 8.5 - margin*2 #inches
    h = 11 - margin*2 #inches
    bwh = 1.5#inches
    bx = w-bwh
    by = h-bwh
    buffer = patches.Rectangle((bx,by),width=bwh,height=bwh,
                               edgecolor=None,facecolor="w",
                               zorder=55)

    swh = 1#inch
    pad_lb = (bwh-swh)/4
    pad_ur = 3*pad_lb
    sx = bx+pad_lb
    sy = by+pad_lb
    scale_box = patches.Rectangle((sx,sy),width=swh,height=swh,
                                  edgecolor="k",facecolor="w",zorder=56)
    ax.add_patch(buffer)
    ax.add_patch(scale_box)

    tx = sx + swh/2
    ty = sy + swh/2
    ax.text(tx,ty,"1 Inch",color="k",zorder=60,horizontalalignment="center",
            verticalalignment="center",fontsize=10)

    # Now plot my username in that border region for folks who just use the PDFs
    tx2 = tx
    ty2 = h-pad_ur/2
    ax.text(tx2,ty2,"@StephTDouglas",color="k",zorder=60,horizontalalignment="center",
            verticalalignment="center",fontsize=6)
    tx3 = w-pad_ur/2
    ty3 = h-pad_ur/2
    ax.text(tx3,ty3,"@AScientistSewing (IG)",color="k",zorder=60,horizontalalignment="center",
            verticalalignment="top",fontsize=6,rotation=270)