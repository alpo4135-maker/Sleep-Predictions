from pathlib import Path
import matplotlib.pyplot as plt

def plot_results(current, improved, values):
    Path('figures').mkdir(exist_ok=True)
    fig, ax = plt.subplots(figsize=(6,4))
    bars = ax.bar(['Current','Improved scenario'], [current,improved])
    ax.bar_label(bars, fmt='%.2f')
    ax.set(ylim=(0,100), ylabel='Sleep quality index (0-100)', title='Lifestyle scenario comparison')
    fig.tight_layout(); fig.savefig('figures/figure1.png',dpi=200,facecolor='white'); plt.close(fig)
    fig, ax = plt.subplots(figsize=(7,4))
    bars = ax.bar(list(values), list(values.values()))
    ax.bar_label(bars, fmt='%.2f')
    ax.set(ylim=(0,100), ylabel='Reported prevalence (%)', title='Group-level poor sleep or insomnia prevalence')
    fig.tight_layout(); fig.savefig('figures/figure2.png',dpi=200,facecolor='white'); plt.close(fig)

