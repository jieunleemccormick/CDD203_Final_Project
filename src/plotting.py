import matplotlib.pyplot as plt
import seaborn as sns


def heatmap(matrix, title=None, output=None):
    ax = sns.heatmap(matrix, cmap="vlag", center=0)
    if title:
        ax.set_title(title)
    fig = ax.get_figure()
    if output:
        fig.savefig(output, bbox_inches="tight", dpi=200)
    return fig, ax
