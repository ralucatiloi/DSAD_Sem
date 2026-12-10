"""Reprezentare oferită: cercul corelațiilor factoriale."""
from pathlib import Path
import matplotlib.pyplot as plt


def cerc_corelatii(L, etichete, destinatie, titlu, afiseaza=False):
    fig, ax = plt.subplots(figsize=(7, 7))
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="steelblue"))
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.axvline(0, color="gray", linewidth=0.8)
    for i, eticheta in enumerate(etichete):
        x, y = L[i, 0], L[i, 1]
        ax.arrow(0, 0, x, y, head_width=0.018, length_includes_head=True,
                 color="tab:blue")
        ax.annotate(str(eticheta), (x, y), xytext=(4, 4),
                    textcoords="offset points", fontsize=9)
    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.set_xlabel("Factor 1")
    ax.set_ylabel("Factor 2")
    ax.set_title(titlu)
    ax.grid(alpha=0.2)
    fig.tight_layout()
    destinatie = Path(destinatie)
    destinatie.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(destinatie, dpi=160)
    if afiseaza:
        plt.show()
    plt.close(fig)
