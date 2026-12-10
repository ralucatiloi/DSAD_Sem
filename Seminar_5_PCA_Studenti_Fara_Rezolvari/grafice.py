"""Funcție proprie pentru reprezentarea scorurilor PCA."""
import matplotlib.pyplot as plt

def grafic_scoruri(tabel, destinatie, afiseaza=True):
    fig, ax = plt.subplots(figsize=(11, 7))
    ax.scatter(tabel["PC1"], tabel["PC2"], alpha=0.8)
    for _, linie in tabel.iterrows():
        ax.annotate(linie["Companie"], (linie["PC1"], linie["PC2"]), fontsize=6)
    ax.axhline(0, color="gray", linewidth=0.7)
    ax.axvline(0, color="gray", linewidth=0.7)
    ax.set(xlabel="PC1", ylabel="PC2", title="Companii - scoruri PCA")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(destinatie, dpi=160)
    if afiseaza:
        plt.show()
    plt.close(fig)
