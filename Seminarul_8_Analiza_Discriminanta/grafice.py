"""Funcții de desenare oferite studenților."""
from pathlib import Path
import matplotlib.pyplot as plt

def scatter_grupuri(df, x, y, grup, destinatie, afiseaza=False):
    fig, ax = plt.subplots(figsize=(8, 5))
    for eticheta, sub in df.groupby(grup):
        ax.scatter(sub[x], sub[y], label=str(eticheta), alpha=.8)
    ax.set(xlabel=x, ylabel=y, title="Observații pe grupuri")
    ax.legend()
    ax.grid(alpha=.2)
    fig.tight_layout()
    destinatie = Path(destinatie)
    destinatie.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(destinatie, dpi=160)
    if afiseaza: plt.show()
    plt.close(fig)
