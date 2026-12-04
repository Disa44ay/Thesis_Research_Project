"""
generate_thesis_figures.py
Generates publication-quality vector PDF figures for the thesis and paper draft.
Uses verified experimental numbers from Thesis_Project/29_results_and_evidence/.
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Ensure output directory exists
out_dir = Path("Thesis_Project/10_writing/figures")
out_dir.mkdir(parents=True, exist_ok=True)

# Set publication styling
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "figure.titlesize": 14,
    "grid.alpha": 0.4,
    "grid.linestyle": "--"
})

def plot_figure_1():
    """FIGURE 1: Modality Perturbation Response (Zeroing vs Shuffling)"""
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=300)
    
    models = ['B1 (Visual)', 'B2 (State)', 'B3 (Fusion)', 'B4 (+Flat Rel)', 'B5 (+GNN Rel)']
    zero_state = [0.0, -9.8, -7.5, -4.7, -5.5]
    zero_visual = [-4.5, 0.0, -15.6, -0.3, -9.4]
    shuffle_state = [0.0, 0.0, -14.3, -10.7, -12.8]
    shuffle_visual = [0.0, 0.0, -0.8, -0.1, 1.6]
    
    x = np.arange(len(models))
    width = 0.2
    
    ax.bar(x - 1.5*width, zero_state, width, label='Zero State', color='#2b5c8f')
    ax.bar(x - 0.5*width, shuffle_state, width, label='Shuffle State (Permuted)', color='#4682b4')
    ax.bar(x + 0.5*width, zero_visual, width, label='Zero Visual', color='#d95f02')
    ax.bar(x + 1.5*width, shuffle_visual, width, label='Shuffle Visual (Permuted)', color='#fdae61')
    
    ax.axhline(0, color='black', linewidth=0.8)
    ax.set_ylabel('% Delta in mAP10 from Baseline')
    ax.set_title('Causal Modality Perturbation: Visual vs. State Sensitivity')
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.legend(frameon=True, loc='lower left')
    ax.grid(axis='y')
    ax.set_ylim(-18, 5)
    
    # Annotate the key asymmetry
    ax.annotate('Visual Shuffle: -0.8%\n(Near zero sensitivity)', 
                xy=(2 + 1.5*width, -0.8), xytext=(2.2, 2.5),
                arrowprops=dict(facecolor='black', arrowstyle='->', lw=0.8),
                fontsize=9, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", lw=0.5))
    
    ax.annotate('State Shuffle: -14.3%\n(Severe collapse)', 
                xy=(2 - 0.5*width, -14.3), xytext=(0.8, -16.5),
                arrowprops=dict(facecolor='black', arrowstyle='->', lw=0.8),
                fontsize=9, fontweight='bold', bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="gray", lw=0.5))
    
    plt.tight_layout()
    output_path = out_dir / "fig1_modality_perturbation.pdf"
    plt.savefig(output_path)
    print(f"Saved: {output_path}")
    plt.close()

def plot_figure_2():
    """FIGURE 2: State-Perturbation Dose-Response Curve"""
    fig, ax = plt.subplots(figsize=(6.5, 4), dpi=300)
    
    corruption_doses = [0.0, 0.25, 0.5, 0.75, 1.0]
    b1_visual_control = [0.1270, 0.1270, 0.1270, 0.1270, 0.1270]
    b2_state_only = [0.1350, 0.1365, 0.1361, 0.1284, 0.1210]
    b3_fusion = [0.1334, 0.1324, 0.1326, 0.1280, 0.1234]
    
    ax.plot(corruption_doses, b1_visual_control, 'k--', label='B1 Visual Control (Flat, no state)', linewidth=1.5)
    ax.plot(corruption_doses, b2_state_only, 's-', color='#2b5c8f', label='B2 State Only', linewidth=2, markersize=6)
    ax.plot(corruption_doses, b3_fusion, 'o-', color='#d95f02', label='B3 Multimodal Fusion', linewidth=2, markersize=6)
    
    ax.set_xlabel('State Corruption Fraction (Noise Dose)')
    ax.set_ylabel('Mean mAP10')
    ax.set_title('Causal Dose-Response: Graceful Degradation under State Corruption')
    ax.set_xticks(corruption_doses)
    ax.set_xticklabels(['0% (Clean)', '25%', '50%', '75%', '100% (Destroyed)'])
    ax.grid(True)
    ax.legend(frameon=True, loc='upper right')
    ax.set_ylim(0.115, 0.142)
    
    plt.tight_layout()
    output_path = out_dir / "fig2_dose_response.pdf"
    plt.savefig(output_path)
    print(f"Saved: {output_path}")
    plt.close()

def plot_figure_3():
    """FIGURE 3: Relational Regression and Regularization Recovery"""
    fig, ax = plt.subplots(figsize=(6.5, 4.2), dpi=300)
    
    configs = ['B3 (No Rel)', 'B4 (Naive Flat Rel)', 'B5 (Graph Rel)', 'B4 + Dropout (p=0.4)']
    scores = [0.1347, 0.1229, 0.1410, 0.1497]
    stds = [0.0090, 0.0156, 0.0128, 0.0085]
    colors = ['#7570b3', '#e7298a', '#1b9e77', '#d95f02']
    
    ax.bar(configs, scores, yerr=stds, capsize=5, color=colors, alpha=0.85, width=0.55, edgecolor='black', linewidth=0.8)
    
    ax.set_ylabel('mAP10 (Leave-One-Match-Out, n=9)')
    ax.set_title('Resolving the Relational Trap: The Impact of Branch Regularization')
    ax.set_ylim(0.10, 0.165)
    ax.grid(axis='y')
    
    ax.annotate('Statistically Significant\nRegression (p = 0.019)', 
                xy=(1, 0.1229), xytext=(0.5, 0.105),
                arrowprops=dict(facecolor='black', arrowstyle='->', lw=0.8),
                fontsize=8.5, ha='center', bbox=dict(boxstyle="round,pad=0.3", fc="#ffcccc", ec="red", lw=0.5))
    
    ax.annotate('Regularization Recovery\n(+0.0376 mAP10)', 
                xy=(3, 0.1497), xytext=(2.6, 0.158),
                arrowprops=dict(facecolor='black', arrowstyle='->', lw=0.8),
                fontsize=8.5, ha='center', bbox=dict(boxstyle="round,pad=0.3", fc="#e6f5d0", ec="green", lw=0.5))
    
    plt.tight_layout()
    output_path = out_dir / "fig3_relational_regularization.pdf"
    plt.savefig(output_path)
    print(f"Saved: {output_path}")
    plt.close()

if __name__ == '__main__':
    plot_figure_1()
    plot_figure_2()
    plot_figure_3()
    print("All thesis figures successfully generated in Thesis_Project/10_writing/figures/!")
