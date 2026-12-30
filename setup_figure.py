import matplotlib.pyplot as plt

def setup_figure(w,h):
    fig = plt.figure(figsize=(w,h))
    fig.set_size_inches(w,h, forward=True)
    ax = plt.subplot(111)

    # Set axis limits
    ax.set_position([0, 0, 1, 1])
    ax.set_xlim(0,w)
    ax.set_ylim(0,h)

    return fig, ax