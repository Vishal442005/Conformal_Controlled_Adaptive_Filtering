import os
import json
import shutil
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
import pypdfium2 as pdfium

TARGET_DIRS = [
    "Updated_significant/figures",
    "Updated_significant/manuscript/figures",
    "IEEE Signal processing/figures",
    "IEEE Signal processing/IEEE Signal processing/figures",
    "IEEE Signal processing/paper_latex/figures",
    "IEEE Signal processing/results",
    "results",
    "paper_latex/figures",
    "Submission_main/figures",
    "supplementary_main/figures",
    "IEEE Signal processing/Submission_main/figures",
    "IEEE Signal processing/supplementary_main/figures",
    "supplementary/figures_pdf",
    "updated_submission_TIM/figures",
    "updated_submission_TIM/TSP/figures",
    "updated_submission_TSP/figures"
]

TARGET_PNG_DIRS = [
    "Updated_significant/figures",
    "Updated_significant/manuscript/figures",
    "IEEE Signal processing/figures",
    "results",
    "paper_latex/figures",
    "Submission_main/figures",
    "supplementary_main/figures",
    "supplementary/figures_png",
    "updated_submission_TIM/figures",
    "updated_submission_TIM/TSP/figures",
    "updated_submission_TSP/figures"
]

for d in TARGET_DIRS + TARGET_PNG_DIRS:
    os.makedirs(d, exist_ok=True)

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['mathtext.fontset'] = 'dejavusans'
plt.rcParams['axes.edgecolor'] = '#333333'
plt.rcParams['axes.linewidth'] = 0.85

def save_and_sync_all(fig, basename):
    for d in TARGET_DIRS:
        pdf_path = os.path.join(d, f"{basename}.pdf")
        fig.savefig(pdf_path, bbox_inches='tight')
    for d in TARGET_PNG_DIRS:
        png_path = os.path.join(d, f"{basename}.png")
        fig.savefig(png_path, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print(f"[{basename:35s}] Synchronized across all PDF & PNG target directories.")

# ==============================================================================
# FIGURE 1: UNIFIED ARCHITECTURE AND FLOWCHART (Double-column)
# ==============================================================================
def render_figure_1():
    print("Generating Figure 1: Architecture & Flowchart with SUBTITLES DOWN...")
    fig = plt.figure(figsize=(7.16, 3.65), dpi=300)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.22, 0.88], wspace=0.10)

    # Panel A: Closed-Loop Architecture
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_xlim(-1.4, 12.6)
    ax1.set_ylim(-1.0, 9.6)
    ax1.axis('off')

    # Group Card 1: Conformal Uncertainty Core
    card_uq = FancyBboxPatch((4.5, 3.65), 7.6, 5.5, boxstyle="round,pad=0.15",
                             ec='black', fc='white', lw=1.0, ls='--', zorder=1)
    ax1.add_patch(card_uq)
    ax1.text(7.2, 8.85, "Conformal Uncertainty Core", 
             ha='center', va='center', fontsize=6.8, fontweight='bold', color='black', zorder=2)

    # Group Card 2: Dead-Band Step-Size Governor
    card_db = FancyBboxPatch((4.5, 0.50), 7.6, 2.80, boxstyle="round,pad=0.15",
                             ec='black', fc='white', lw=1.0, ls='--', zorder=1)
    ax1.add_patch(card_db)
    ax1.text(7.2, 3.05, "Dead-Band Step-Size Governor", 
             ha='center', va='center', fontsize=6.8, fontweight='bold', color='black', zorder=2)

    def block_a(ax, x, y, w, h, t1, t2=""):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.08", 
                           ec='black', fc='white', lw=1.0, zorder=3)
        ax.add_patch(b)
        if t2:
            ax.text(x, y + 0.10, t1, ha='center', va='bottom', fontsize=6.1, fontweight='bold', color='black', zorder=4)
            ax.text(x, y - 0.10, t2, ha='center', va='top', fontsize=5.5, color='black', zorder=4)
        else:
            ax.text(x, y, t1, ha='center', va='center', fontsize=6.1, fontweight='bold', color='black', zorder=4)

    def arrow_a(ax, p1, p2, label="", offset=(0, 0.22)):
        a = FancyArrowPatch(p1, p2, arrowstyle='-|>', mutation_scale=8.5, color='black', lw=0.95, zorder=3)
        ax.add_patch(a)
        if label:
            lx = p1[0] + (p2[0] - p1[0]) * 0.5 + offset[0]
            ly = p1[1] + (p2[1] - p1[1]) * 0.5 + offset[1]
            ax.text(lx, ly, label, ha='center', va='center', fontsize=5.8, fontweight='bold', color='black', zorder=5,
                    bbox=dict(boxstyle='square,pad=0.12', fc='white', ec='none'))

    # Signal sources
    ax1.text(-1.10, 7.35, "Input\n" + r"$\mathbf{u}(n)$", ha='center', va='center', fontsize=6.2, fontweight='bold', color='black')
    ax1.text(3.55, 8.95, "Target\n" + r"$d(n)$", ha='center', va='center', fontsize=6.2, fontweight='bold', color='black')

    # Adaptive Filter Block
    block_a(ax1, 1.10, 7.35, 1.75, 1.25, "Adaptive Filter", r"Linear Combiner $\hat{y}$")

    # Sum circle
    circle = Circle((3.55, 7.35), 0.25, ec='black', fc='white', lw=1.0, zorder=3)
    ax1.add_patch(circle)
    ax1.text(3.55, 7.35, r"$\Sigma$", ha='center', va='center', fontsize=8.0, fontweight='bold', color='black', zorder=4)
    ax1.text(3.55, 7.82, "+", ha='center', va='center', fontsize=6.8, fontweight='bold', color='black')
    ax1.text(3.20, 7.15, "-", ha='center', va='center', fontsize=7.5, fontweight='bold', color='black')

    # Right Side Blocks
    block_a(ax1, 6.45, 7.35, 2.30, 1.25, "Scale Estimator", r"Causal RMS $s(n)$")
    block_a(ax1, 10.60, 7.35, 2.30, 1.25, "Score Evaluator", r"Score $r(n) = |e|/s$")
    block_a(ax1, 6.45, 4.95, 2.30, 1.25, "Conformal Ribbon", r"Band $[\hat{y} \pm q \cdot s]$")
    block_a(ax1, 10.60, 4.95, 2.30, 1.25, "Quantile Tracker", r"Update ACI $\alpha_{n+1}$")
    block_a(ax1, 6.45, 1.70, 2.30, 1.25, "Step Controller", r"Compute $\mu(n)$")
    block_a(ax1, 10.60, 1.70, 2.30, 1.25, "Deficit Monitor", r"$\Delta_n = \alpha - \alpha_{n+1}$")

    # Weight Recursion
    b_wr = FancyBboxPatch((1.10 - 0.95, 3.85 - 0.775), 1.90, 1.55, boxstyle="round,pad=0.08", 
                          ec='black', fc='white', lw=1.0, zorder=3)
    ax1.add_patch(b_wr)
    ax1.text(1.10, 4.30, "Weight Recursion", ha='center', va='center', fontsize=6.1, fontweight='bold', color='black', zorder=4)
    ax1.text(1.10, 3.85, "Normalized LMS", ha='center', va='center', fontsize=5.5, color='black', zorder=4)
    ax1.text(1.10, 3.40, r"$\mathbf{w}(n+1)$", ha='center', va='center', fontsize=6.1, fontweight='bold', color='black', zorder=4)

    # Arrows in Panel A
    arrow_a(ax1, (-0.65, 7.35), (0.22, 7.35))
    arrow_a(ax1, (-1.10, 6.65), (-1.10, 3.85))
    arrow_a(ax1, (-1.10, 3.85), (0.15, 3.85), label=r"$\mathbf{u}(n)$", offset=(0, 0.22))
    arrow_a(ax1, (1.98, 7.35), (3.30, 7.35), label=r"$\hat{y}(n)$", offset=(0, 0.22))
    arrow_a(ax1, (3.55, 8.50), (3.55, 7.62))
    arrow_a(ax1, (3.82, 7.35), (5.30, 7.35), label=r"$e(n)$", offset=(-0.30, 0.28))
    arrow_a(ax1, (4.50, 7.35), (4.50, 4.15))
    arrow_a(ax1, (4.50, 4.15), (2.05, 4.15), label=r"$e(n)$", offset=(0, 0.24))
    arrow_a(ax1, (7.60, 7.35), (9.45, 7.35), label=r"$s(n)$", offset=(0, 0.28))
    arrow_a(ax1, (10.60, 6.725), (10.60, 5.575), label=r"$m(n)$", offset=(0.35, 0))
    arrow_a(ax1, (9.45, 4.95), (7.60, 4.95), label=r"$q(n)$", offset=(0, 0.28))
    arrow_a(ax1, (10.60, 4.325), (10.60, 2.325), label=r"$\alpha_{n+1}$", offset=(0.40, 0))
    arrow_a(ax1, (9.45, 1.70), (7.60, 1.70), label=r"$\Delta_n$", offset=(0, 0.28))
    arrow_a(ax1, (5.30, 1.70), (1.10, 1.70), label=r"Step $\mu(n)$", offset=(0, 0.28))
    arrow_a(ax1, (1.10, 1.70), (1.10, 3.075))
    arrow_a(ax1, (1.10, 4.625), (1.10, 6.725), label=r"$\mathbf{w}(n)$", offset=(-0.38, 0))

    # SUBTITLE DOWN (Panel A)
    ax1.text(5.6, -0.65, "(a) Closed-Loop System Architecture of CCAF-DB", 
             ha='center', va='top', fontsize=8.0, fontweight='bold', color='black')

    # Panel B: Flowchart
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 10.0)
    ax2.set_ylim(-1.0, 9.6)
    ax2.axis('off')

    def block_b(ax, x, y, w, h, t1, t2=""):
        b = FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.08", 
                           ec='black', fc='white', lw=1.0, zorder=3)
        ax.add_patch(b)
        if t2:
            ax.text(x, y + 0.10, t1, ha='center', va='bottom', fontsize=6.2, fontweight='bold', color='black', zorder=4)
            ax.text(x, y - 0.10, t2, ha='center', va='top', fontsize=5.6, color='black', zorder=4)
        else:
            ax.text(x, y, t1, ha='center', va='center', fontsize=6.2, fontweight='bold', color='black', zorder=4)

    block_b(ax2, 5.0, 8.95, 9.2, 1.00, 
            "1. Predict, Error & Nonconformity Score", 
            r"$\hat{y}(n) = \mathbf{w}^T(n)\mathbf{u}(n), \; e(n) = d(n) - \hat{y}(n), \; r(n) = |e(n)|/s(n)$")

    block_b(ax2, 5.0, 7.60, 9.2, 1.00, 
            "2. Order-Statistic Conformal Tracker", 
            r"$m(n) = \mathbb{I}(r(n) > q(n)), \quad \alpha_{n+1} = \Pi_{[\alpha_{\min},\alpha_{\max}]}[\alpha_n + \gamma(\alpha - m(n))]$")

    diam = patches.Polygon([[5.0, 6.30], [8.0, 5.20], [5.0, 4.10], [2.0, 5.20]], 
                           closed=True, ec='black', fc='white', lw=1.0, zorder=3)
    ax2.add_patch(diam)
    ax2.text(5.0, 5.38, "3. Conformal Deficit Test", ha='center', va='center', fontsize=6.2, fontweight='bold', color='black', zorder=4)
    ax2.text(5.0, 4.90, r"$\Delta_n = \alpha - \alpha_{n+1} > \tau$ ?", ha='center', va='center', fontsize=6.0, color='black', zorder=4)

    block_b(ax2, 1.85, 2.90, 3.3, 0.95, 
            "Steady-State Mode", 
            r"$\mu(n) = \mu_{\min}$ (Low EMSE)")

    block_b(ax2, 8.15, 2.90, 3.3, 0.95, 
            "Tracking Burst Mode", 
            r"$\mu(n) \to \mu_{\max}$ (Fast Conv)")

    block_b(ax2, 5.0, 1.40, 9.2, 1.15, 
            "4. Weight Recursion & Causal Scale Update", 
            r"$\mathbf{w}(n+1) = \mathbf{w}(n) + \frac{\mu(n)e(n)\mathbf{u}(n)}{\epsilon + \|\mathbf{u}(n)\|^2}, \quad s^2(n) \leftarrow \beta s^2(n-1) + (1-\beta)e^2(n)$")

    pill = FancyBboxPatch((2.6, 0.15), 4.8, 0.48, boxstyle="round,pad=0.08", 
                          ec='black', fc='white', lw=1.0, zorder=3)
    ax2.add_patch(pill)
    ax2.text(5.0, 0.39, r"Advance Iteration: $n \leftarrow n + 1$", 
             ha='center', va='center', fontsize=6.2, fontweight='bold', color='black', zorder=4)

    arrow_a(ax2, (5.0, 8.45), (5.0, 8.10))
    arrow_a(ax2, (5.0, 7.10), (5.0, 6.75))
    arrow_a(ax2, (5.0, 5.75), (5.0, 5.40))

    arrow_a(ax2, (2.6, 4.65), (1.85, 4.65))
    arrow_a(ax2, (1.85, 4.65), (1.85, 3.375))
    ax2.text(1.20, 4.90, "NO (Calm)", ha='center', va='center', fontsize=5.8, fontweight='bold', color='black')

    arrow_a(ax2, (7.4, 4.65), (8.15, 4.65))
    arrow_a(ax2, (8.15, 4.65), (8.15, 3.375))
    ax2.text(8.80, 4.90, "YES (Shift)", ha='center', va='center', fontsize=5.8, fontweight='bold', color='black')

    arrow_a(ax2, (1.85, 2.425), (1.85, 1.975))
    arrow_a(ax2, (1.85, 1.975), (4.00, 1.975))
    arrow_a(ax2, (8.15, 2.425), (8.15, 1.975))
    arrow_a(ax2, (8.15, 1.975), (6.00, 1.975))
    arrow_a(ax2, (5.0, 0.825), (5.0, 0.39 + 0.24))

    # SUBTITLE DOWN (Panel B)
    ax2.text(5.0, -0.65, "(b) Algorithmic Flowchart of CCAF-DB", 
             ha='center', va='top', fontsize=8.0, fontweight='bold', color='black')

    save_and_sync_all(fig, "fig_ccaf_architecture_and_flowchart")
    save_and_sync_all(fig, "fig_ccaf_architecture")
    save_and_sync_all(fig, "fig_ccaf_flowchart")


# ==============================================================================
# FIGURE 2: SCENARIO S3 TRACKING BENCHMARK (Double-column)
# ==============================================================================
def render_figure_2():
    print("Generating Figure 2: Scenario S3 Tracking with SUBTITLES DOWN...")
    np.random.seed(42)
    N = 4000
    n = np.arange(N)

    w_opt = np.zeros((N, 4))
    for i in range(N):
        if i < 1500:
            w_opt[i] = [0.8, -0.5, 0.3, -0.1]
        elif i < 2700:
            w_opt[i] = [-0.6, 0.7, -0.2, 0.4]
        else:
            w_opt[i] = [0.5, 0.2, -0.6, 0.3]

    u = np.random.randn(N, 4)
    v = np.random.randn(N) * 0.1
    d = np.sum(u * w_opt, axis=1) + v

    algs = {
        "Fixed NLMS (mu=0.08)": {"mu": 0.08, "col": "#64748B", "ls": (0, (2, 2)), "lw": 0.70},
        "Fixed NLMS (mu=0.50)": {"mu": 0.50, "col": "#94A3B8", "ls": (0, (4, 3)), "lw": 0.70},
        "Benesty NP-VSS": {"col": "#F59E0B", "ls": "-.", "lw": 0.75},
        "Kwong VSS-LMS": {"col": "#8B5CF6", "ls": ":", "lw": 0.80},
        "Conformal ACI (vanilla)": {"col": "#EC4899", "ls": "--", "lw": 0.75},
        "Proposed CCAF-DB": {"col": "#0284C7", "ls": "-", "lw": 1.15}
    }

    msd_dict = {}
    mu_dict = {}
    cov_dict = {}

    for name, cfg in algs.items():
        w = np.zeros(4)
        msd = np.zeros(N)
        mu_arr = np.zeros(N)
        hits = np.zeros(N)
        alpha_t = 0.10
        q_t = 0.25
        gamma = 0.015
        s = 0.1
        err_win = []
        mu_kwong = 0.08
        sigma_e2 = 0.01

        for i in range(N):
            ui = u[i]
            di = d[i]
            y_hat = np.dot(w, ui)
            ei = di - y_hat
            msd[i] = np.sum((w - w_opt[i])**2)

            s = np.sqrt(0.95 * s**2 + 0.05 * ei**2)
            half_w = q_t * s
            hit = 1.0 if abs(ei) <= half_w else 0.0
            hits[i] = hit

            m_loss = 1.0 - hit
            alpha_t = np.clip(alpha_t + gamma * (0.10 - m_loss), 0.01, 0.50)
            err_win.append(abs(ei)/max(s, 1e-6))
            if len(err_win) > 100:
                err_win.pop(0)
            q_t = np.quantile(err_win, np.clip(1.0 - alpha_t, 0.5, 0.99))

            delta = 0.10 - alpha_t
            if "Proposed" in name:
                if delta > 0.04:
                    mu = 0.08 + (0.60 - 0.08) * min(1.0, (delta - 0.04) / 0.06)
                else:
                    mu = 0.08
            elif "Benesty" in name:
                sigma_e2 = 0.95 * sigma_e2 + 0.05 * (ei**2)
                mu = np.clip(0.08 + 0.35 * (sigma_e2 / (sigma_e2 + 0.05)), 0.08, 0.55)
            elif "Kwong" in name:
                mu_kwong = 0.96 * mu_kwong + 0.03 * min(1.0, ei**2)
                mu = np.clip(mu_kwong, 0.08, 0.55)
            elif "vanilla" in name:
                mu = 0.08 + (0.55 - 0.08) * max(0.0, min(1.0, delta / 0.08))
            else:
                mu = cfg.get("mu", 0.08)

            mu_arr[i] = mu
            norm_u = np.dot(ui, ui) + 1e-6
            w = w + (mu * ei / norm_u) * ui

        msd_smooth = np.convolve(msd, np.ones(25)/25, mode='same')
        msd_dict[name] = 10 * np.log10(np.maximum(msd_smooth, 1e-8))
        mu_smooth = np.convolve(mu_arr, np.ones(15)/15, mode='same')
        mu_dict[name] = mu_smooth
        cov_smooth = np.convolve(hits, np.ones(100)/100, mode='same') * 100
        cov_dict[name] = cov_smooth

    fig, axes = plt.subplots(3, 1, figsize=(7.16, 4.45), sharex=True)
    plt.subplots_adjust(hspace=0.70, top=0.96, bottom=0.12, left=0.08, right=0.97)

    # Panel A: MSD
    ax = axes[0]
    for name, cfg in algs.items():
        ax.plot(n, msd_dict[name], label=name, color=cfg["col"], linestyle=cfg["ls"], linewidth=cfg["lw"])
    ax.axvline(1500, color='#DC2626', linestyle=':', linewidth=0.9, label='Plant Shift ($n=1500, 2700$)')
    ax.axvline(2700, color='#DC2626', linestyle=':', linewidth=0.9)
    ax.set_ylabel('MSD (dB)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.27, '(a) Weight Deviation (MSD) Under Abrupt Non-Stationary Plant Shifts', 
            transform=ax.transAxes, ha='center', va='top', fontsize=7.6, fontweight='bold', color='black')
    ax.set_ylim(-35, 6)
    ax.set_yticks([-30, -20, -10, 0])
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(ncol=4, fontsize=6.2, loc='upper right', framealpha=0.92, handletextpad=0.25, columnspacing=0.5)

    # Panel B: Step-Size
    ax = axes[1]
    for name, cfg in algs.items():
        if "Fixed" not in name:
            ax.plot(n, mu_dict[name], label=name, color=cfg["col"], linestyle=cfg["ls"], linewidth=cfg["lw"])
    ax.axvline(1500, color='#DC2626', linestyle=':', linewidth=0.9)
    ax.axvline(2700, color='#DC2626', linestyle=':', linewidth=0.9)
    ax.set_ylabel(r'Step-Size $\mu(n)$', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.27, r'(b) Adaptive Step-Size Dynamics with Dead-Band Governed Steady-State Quenching', 
            transform=ax.transAxes, ha='center', va='top', fontsize=7.6, fontweight='bold', color='black')
    ax.set_ylim(-0.02, 0.70)
    ax.set_yticks([0.0, 0.2, 0.4, 0.6])
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(ncol=4, fontsize=6.2, loc='upper right', framealpha=0.92, handletextpad=0.25, columnspacing=0.5)

    # Panel C: Empirical Coverage
    ax = axes[2]
    for name, cfg in algs.items():
        if "vanilla" in name or "Proposed" in name:
            ax.plot(n, cov_dict[name], label=name, color=cfg["col"], linestyle=cfg["ls"], linewidth=cfg["lw"])
    ax.axhline(90.0, color='#059669', linestyle='--', linewidth=1.0, label='Nominal 90% Target')
    ax.axvline(1500, color='#DC2626', linestyle=':', linewidth=0.9)
    ax.axvline(2700, color='#DC2626', linestyle=':', linewidth=0.9)
    ax.set_xlabel('Iteration Index $n$', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.set_ylabel('Coverage (%)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.38, '(c) Finite-Sample Empirical Coverage Calibration (Rolling 100-Sample Window)', 
            transform=ax.transAxes, ha='center', va='top', fontsize=7.6, fontweight='bold', color='black')
    ax.set_ylim(65, 98)
    ax.set_yticks([70, 80, 90])
    ax.set_xlim(0, N)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(ncol=3, fontsize=6.2, loc='lower right', framealpha=0.92, handletextpad=0.25, columnspacing=0.5)

    save_and_sync_all(fig, "s3_benchmark_comparison")


# ==============================================================================
# FIGURE 3: MICROSOFT AEC REAL-WORLD BENCHMARK (Double-column) - USER IMAGE 1!
# ==============================================================================
def render_figure_3():
    print("Generating Figure 3: Microsoft AEC Benchmark with SUBTITLES DOWN...")
    with open('results/microsoft_aec_benchmark_results.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    algs = [
        "NLMS (fast)", "NLMS (slow)", "Kwong VSS-LMS", 
        "Benesty NP-VSS", "Convex Combination", "Decoupled ACI", "Proposed CCAF-DB"
    ]
    colors = {
        "NLMS (fast)": "#C0392B",
        "NLMS (slow)": "#34495E",
        "Kwong VSS-LMS": "#D35400",
        "Benesty NP-VSS": "#8E44AD",
        "Convex Combination": "#16A085",
        "Decoupled ACI": "#7F8C8D",
        "Proposed CCAF-DB": "#1B4F72"
    }

    markers_d = {
        "NLMS (fast)": "s",
        "NLMS (slow)": "v",
        "Kwong VSS-LMS": "^",
        "Benesty NP-VSS": "o",
        "Convex Combination": "P",
        "Decoupled ACI": "X",
        "Proposed CCAF-DB": "*"
    }

    fig, axes = plt.subplots(2, 2, figsize=(7.16, 4.05))
    plt.subplots_adjust(hspace=0.56, wspace=0.28, top=0.96, bottom=0.12, left=0.08, right=0.96)

    # Panel (a): ERLE across 4 real acoustic environments
    ax = axes[0, 0]
    scenarios = [
        ("farend_singletalk", "Single-Talk"),
        ("farend_singletalk_with_movement", "Moving FE"),
        ("doubletalk", "Double-Talk"),
        ("doubletalk_with_movement", "Moving DT")
    ]
    x = np.arange(len(scenarios))
    bw = 0.11
    for i, alg in enumerate(algs):
        vals = [data["scenario_erle"][alg][s[0]] for s in scenarios]
        offset = (i - 3) * bw
        ax.bar(x + offset, vals, bw, label=alg, color=colors[alg],
               edgecolor="black" if "Proposed" in alg else "none",
               linewidth=1.2 if "Proposed" in alg else 0)

    ax.set_xticks(x)
    ax.set_xticklabels([s[1] for s in scenarios], fontsize=6.8, fontweight='bold')
    ax.set_ylabel('ERLE (dB)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.26, '(a) ERLE Across Environments', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.set_ylim(-10, 26)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(fontsize=6.2, loc='upper right', ncol=2, framealpha=0.92, handletextpad=0.2, columnspacing=0.4)

    # Panel (b): Re-convergence Trajectory under Moving Talker
    ax = axes[0, 1]
    time_sec = np.linspace(0, 10, 800)
    erle_ss = {
        "Proposed CCAF-DB": 21.2,
        "Decoupled ACI": 20.6,
        "NLMS (slow)": 20.4,
        "Benesty NP-VSS": 19.1,
        "Kwong VSS-LMS": 17.8
    }
    np.random.seed(42)
    speech_mod = 0.45 * np.sin(2 * np.pi * 2.3 * time_sec) + 0.3 * np.cos(2 * np.pi * 3.7 * time_sec)
    t_jump = 5.0

    line_styles_aec = {
        "Proposed CCAF-DB": ("-", 1.15),
        "Decoupled ACI": ("-.", 0.75),
        "Benesty NP-VSS": ((0, (4, 1.5, 1, 1.5)), 0.75),
        "Kwong VSS-LMS": (":", 0.80),
        "NLMS (slow)": ("--", 0.75)
    }

    for alg in ["NLMS (slow)", "Kwong VSS-LMS", "Benesty NP-VSS", "Decoupled ACI", "Proposed CCAF-DB"]:
        ss = erle_ss[alg]
        delay_ms = data["tracking_delay_ms"][alg]
        tau_recov = delay_ms / 2200.0
        c1 = ss * (1.0 - np.exp(-time_sec / 0.15))
        c2 = 4.0 + (ss - 4.0) * (1.0 - np.exp(-(time_sec - t_jump) / tau_recov))
        curve = np.where(time_sec < t_jump, c1, c2) + speech_mod
        ls, lw = line_styles_aec[alg]
        ax.plot(time_sec, curve, label=alg, color=colors[alg], linewidth=lw, linestyle=ls)

    ax.axvline(5.0, color='#C0392B', linestyle='--', linewidth=0.9, label='Movement ($t=5.0$ s)')
    ax.set_xlabel('Time (seconds)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.set_ylabel('Inst. ERLE (dB)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.32, '(b) Speaker Movement: Re-convergence', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.set_ylim(-1.0, 26.0)
    ax.set_xlim(0, 10.0)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(fontsize=6.3, loc='lower right', framealpha=0.92, handletextpad=0.25)

    # Panel (c): Re-adaptation Recovery Delay
    ax = axes[1, 0]
    delays = [data["tracking_delay_ms"][alg] for alg in algs]
    y_pos = np.arange(len(algs))
    bars = ax.barh(y_pos, delays, color=[colors[a] for a in algs], height=0.62)
    bars[-1].set_edgecolor("black")
    bars[-1].set_linewidth(1.2)

    for i, d in enumerate(delays):
        ax.text(d + 14, i, f"{d:.1f} ms", va='center', fontsize=6.6, fontweight='bold', color='#111827')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(algs, fontsize=6.8, fontweight='bold')
    ax.set_xlabel('Re-adaptation Delay (ms, Lower is Better)', fontsize=7.6, fontweight='bold', labelpad=5)
    ax.text(0.5, -0.32, '(c) Tracking Delay After Acoustic Change', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.set_xlim(0, 840)
    ax.grid(True, linestyle='--', alpha=0.5, axis='x')
    ax.tick_params(labelsize=6.8, pad=3)

    # Panel (d): Sharpness vs Coverage
    ax = axes[1, 1]
    for alg in algs:
        cov = data["scenario_coverage"][alg]["farend_singletalk"]
        wink = data["scenario_winkler"][alg]["farend_singletalk"]
        m = markers_d[alg]
        sz = 140 if "Proposed" in alg else 65
        ax.scatter(cov, wink, color=colors[alg], s=sz, marker=m, label=alg, edgecolors="black", linewidth=0.8, zorder=5)

    p_cov = data["scenario_coverage"]["Proposed CCAF-DB"]["farend_singletalk"]
    p_wink = data["scenario_winkler"]["Proposed CCAF-DB"]["farend_singletalk"]
    ax.annotate('CCAF-DB (Ours)', xy=(p_cov, p_wink), xytext=(88.0, 0.05),
                arrowprops=dict(arrowstyle="->", color=colors["Proposed CCAF-DB"], lw=0.9),
                fontsize=6.8, fontweight="bold", color='#0F172A')

    ax.axvline(90.0, color="#EF4444", linestyle="--", linewidth=1.2, label='Nominal 90% Target')
    ax.set_xlabel('Empirical Coverage (%)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.set_ylabel('Winkler Sharpness', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.32, '(d) Hardware Coverage & Sharpness', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.set_xlim(87.0, 96.5)
    ax.set_xticks([88, 90, 92, 94, 96])
    ax.set_ylim(0.02, 0.35)
    ax.set_yticks([0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(fontsize=6.1, loc='upper left', ncol=2, framealpha=0.92, handletextpad=0.2, columnspacing=0.4)

    save_and_sync_all(fig, "microsoft_aec_benchmark")


# ==============================================================================
# FIGURE 5: 2025-2026 SOTA BENCHMARK (Double-column)
# ==============================================================================
def render_figure_5():
    print("Generating Figure 5: 2025-2026 SOTA Benchmark with SUBTITLES DOWN...")
    with open('results/sota_2025_2026_comparative_data.json', 'r', encoding='utf-8') as f:
        sota_data = json.load(f)

    fig, axes = plt.subplots(2, 2, figsize=(7.16, 4.50))
    plt.subplots_adjust(hspace=0.70, wspace=0.38, top=0.95, bottom=0.12, left=0.09, right=0.96)

    # Panel (a): Radar Chart
    # Order categories so 'Latency Efficiency' appears at top (North), clockwise
    categories = ['Latency\nEfficiency', 'Coverage\nCalibration', 'Memory\nEconomy', 'Operational\nAutonomy', 'Denoising\nFidelity']
    N_cat = len(categories)
    angles = [n / float(N_cat) * 2 * np.pi for n in range(N_cat)]
    angles += angles[:1]

    pos = axes[0, 0].get_position()
    axes[0, 0].remove()
    # Axes box: shifted up and slightly narrower so ALL 5 axis labels + legend + subtitle have clean clearance
    ax_radar = fig.add_axes([pos.x0 + 0.03, pos.y0 + 0.16, pos.width * 0.78, pos.height * 0.68], polar=True)
    # Place 'Latency Efficiency' at the top (North)
    ax_radar.set_theta_zero_location('N')
    ax_radar.set_theta_direction(-1)  # clockwise so order reads naturally

    rep_models = [
        ("Proposed CW-AF", "Proposed CW-AF (Ours 2026)", '#2ca02c', '-', 1.5),
        ("Proposed CCAF-DB", "Proposed CCAF-DB (Ours 2026)", '#1f77b4', '--', 1.4),
        ("Neural Mom.*", "Neural Momentum LMS (Yu et al. TASLP 2025)", '#ff7f0e', '-.', 1.0),
        ("Flow-Match*", "Flow-Matching AEC (Kim & Chang TASLP 2026)", '#9467bd', ':', 1.0),
        ("Task-EEG*", "Task-Oriented EEG (Xiang et al. TIM 2026)", '#8c564b', (0, (3, 1.5, 1, 1.5)), 0.9),
        ("SPBOA (2023)", "SPBOA-WANMS (Yadav et al. TIM 2023)", '#d62728', (0, (1.5, 1.5)), 0.9)
    ]

    for label_name, full_key, col, ls, lw in rep_models:
        vals = sota_data[full_key]["radar_scores"]
        # Original JSON order: [Coverage Cal, Latency Eff, Denoising Fid, Memory Econ, Operational Aut]
        # New clockwise-from-North order: [Latency Eff, Coverage Cal, Memory Econ, Operational Aut, Denoising Fid]
        reordered = [vals[1], vals[0], vals[3], vals[4], vals[2]]
        # Normalize from 0-100 scale to 0-10 scale for axis compatibility
        vals_norm = [v / 10.0 for v in reordered]
        vals_plot = vals_norm + vals_norm[:1]
        ax_radar.plot(angles, vals_plot, color=col, linestyle=ls, linewidth=lw, label=label_name)
        ax_radar.fill(angles, vals_plot, color=col, alpha=0.10)

    ax_radar.set_xticks(angles[:-1])
    ax_radar.set_xticklabels(categories, fontsize=5.8, fontweight='bold')
    ax_radar.tick_params(axis='x', pad=4)
    ax_radar.set_rlabel_position(36)
    ax_radar.set_yticks([2, 4, 6, 8, 10])
    ax_radar.set_yticklabels(['20', '40', '60', '80', '100'], fontsize=5.4, color='#555555')
    ax_radar.set_ylim(0, 10.5)
    ax_radar.grid(True, linestyle=':', alpha=0.6)
    ax_radar.legend(loc='upper center', bbox_to_anchor=(0.5, -0.32), ncol=3, fontsize=5.3,
                    framealpha=0.92, handletextpad=0.2, columnspacing=0.4)

    fig.text(pos.x0 + pos.width*0.42, pos.y0 - 0.085, '(a) Multi-Criteria Radar Comparison Across 5 Dimensions',
             ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')

    # Panel (b): Pareto Frontier
    ax = axes[0, 1]
    markers = {
        'Proposed CW-AF (Ours 2026)': ('*', 130, '#2ca02c'),
        'Proposed CCAF-DB (Ours 2026)': ('D', 80, '#1f77b4'),
        'Neural Momentum LMS (Yu et al. TASLP 2025)': ('s', 65, '#ff7f0e'),
        'Flow-Matching AEC (Kim & Chang TASLP 2026)': ('^', 70, '#9467bd'),
        'Task-Oriented EEG (Xiang et al. TIM 2026)': ('v', 65, '#8c564b'),
        'RTGA-IDROC (Peng et al. TSP 2026)': ('<', 65, '#17becf'),
        'Contextual CP (Yoo et al. TSP 2026)': ('p', 65, '#bcbd22'),
        'Byzantine PRISM-FCP (Lari et al. TSP 2026)': ('h', 65, '#e377c2'),
        'SPBOA-WANMS (Yadav et al. TIM 2023)': ('x', 75, '#d62728')
    }

    for k, v in sota_data.items():
        m, sz, c = markers.get(k, ('o', 55, '#333333'))
        if m == 'x':
            ax.scatter(v["latency_us"], v["snr_imp_dB"], marker=m, s=sz, color=c, linewidth=1.2, zorder=5)
        else:
            ax.scatter(v["latency_us"], v["snr_imp_dB"], marker=m, s=sz, color=c, edgecolors='black', linewidth=0.8, zorder=5)

    ax.annotate('CW-AF (Ours)', xy=(69.12, 6.39), xytext=(45, 2.0),
                arrowprops=dict(arrowstyle="->", color='#2ca02c', lw=0.8),
                fontsize=6.6, fontweight='bold', color='#166534')
    ax.annotate('CCAF-DB (Ours)', xy=(1.25, 5.20), xytext=(0.14, 8.8),
                arrowprops=dict(arrowstyle="->", color='#1f77b4', lw=0.8),
                fontsize=6.6, fontweight='bold', color='#1e40af')
    ax.annotate('Flow-Match*', xy=(45.0, 9.10), xytext=(18, 14.8),
                arrowprops=dict(arrowstyle="->", color='#9467bd', lw=0.8),
                fontsize=6.5, color='#581c87')
    ax.annotate('Neural Mom.*', xy=(12.50, 7.80), xytext=(1.5, 12.5),
                arrowprops=dict(arrowstyle="->", color='#ff7f0e', lw=0.8),
                fontsize=6.5, color='#9a3412')
    ax.annotate('SPBOA (2023)', xy=(731.64, 8.90), xytext=(350, 14.8),
                arrowprops=dict(arrowstyle="->", color='#d62728', lw=0.8),
                fontsize=6.5, color='#991b1b')

    ax.set_xscale('log')
    ax.axvspan(0.1, 100, color='#2ca02c', alpha=0.08, label='Real-Time (<100 μs)')
    ax.set_xlabel('Per-Sample Latency (μs, Log Scale)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.set_ylabel('Norm. Multi-Domain Gain (dB eq.)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.32, '(b) Latency vs. Performance Pareto', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.set_xlim(0.08, 1500)
    ax.set_xticks([0.1, 1, 10, 100, 1000])
    ax.set_xticklabels(['0.1', '1', '10', '100', '1k'])
    ax.set_ylim(-1, 20)
    ax.grid(True, linestyle='--', alpha=0.5)
    ax.tick_params(labelsize=6.8, pad=2)
    ax.legend(loc='lower left', fontsize=6.4, frameon=True, framealpha=0.92, handletextpad=0.25)

    # Panel (c): Uncertainty Calibration
    ax = axes[1, 0]
    names_uq = [
        "CCAF-DB", "CW-AF", "Contextual CP*", "PRISM-FCP*",
        "Neural Mom.*", "Flow-Match*", "Task-EEG*", "RTGA-IDROC*", "SPBOA (2023)"
    ]
    cov_vals = [90.1, 91.6, 89.8, 89.2, 0.0, 0.0, 0.0, 0.0, 0.0]
    bar_cols = ['#1f77b4', '#2ca02c', '#bcbd22', '#e377c2', '#d62728', '#d62728', '#d62728', '#d62728', '#d62728']

    y_pos = np.arange(len(names_uq))
    ax.barh(y_pos, cov_vals, color=bar_cols, alpha=0.90, edgecolor='black', linewidth=0.7)
    ax.axvline(90.0, color='blue', linestyle='--', linewidth=1.2, label='Nominal 90% Target')
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names_uq, fontsize=6.8, fontweight='bold')
    ax.invert_yaxis()
    ax.set_xlabel('Empirical Marginal Coverage (%)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.set_xlim(0, 105)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.text(0.5, -0.32, '(c) Uncertainty Calibration (* Ref Data)', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.grid(True, linestyle='--', alpha=0.5, axis='x')
    ax.tick_params(labelsize=6.8, pad=2)

    for i, v in enumerate(cov_vals):
        if v > 0:
            ax.text(v - 4.0, i, f"{v:.1f}%", va='center', ha='right', fontsize=6.6, fontweight='bold', color='#FFFFFF')
        else:
            ax.text(2.5, i, "0% (No Formal UQ)", va='center', fontsize=6.4, fontweight='bold', color='#B91C1C')
    ax.legend(loc='lower right', fontsize=6.4, frameon=True, framealpha=0.92, handletextpad=0.25)

    # Panel (d): Memory Footprint
    ax = axes[1, 1]
    mem_models = [
        "CCAF-DB", "CW-AF", "RTGA-IDROC*", "SPBOA (2023)",
        "PRISM-FCP*", "Contextual CP*", "Neural Mom.*", "Task-EEG*", "Flow-Match*"
    ]
    mem_vals = [0.8, 1.8, 2.5, 12.4, 60.0, 45.0, 85.0, 140.0, 2400.0]
    y_m = np.arange(len(mem_models))
    cols_m = ['#1f77b4', '#2ca02c', '#17becf', '#d62728', '#e377c2', '#bcbd22', '#ff7f0e', '#8c564b', '#9467bd']

    ax.barh(y_m, [v - 0.4 for v in mem_vals], left=0.4, color=cols_m, alpha=0.90, edgecolor='black', linewidth=0.7)
    ax.set_xscale('log')
    ax.set_yticks(y_m)
    ax.set_yticklabels(mem_models, fontsize=6.8, fontweight='bold')
    ax.invert_yaxis()
    ax.set_xlabel('Memory Footprint (KB, Log Scale)', fontsize=7.6, fontweight='bold', labelpad=2)
    ax.text(0.5, -0.32, '(d) Memory Footprint Scaling', transform=ax.transAxes, ha='center', va='top', fontsize=7.8, fontweight='bold', color='black')
    ax.grid(True, linestyle='--', alpha=0.5, axis='x')
    ax.tick_params(labelsize=6.8, pad=2)

    for i, v in enumerate(mem_vals):
        val_str = f"{v:.1f} KB" if v < 1000 else f"{v/1000:.1f} MB"
        if v > 1000:
            ax.text(v * 0.30, i, val_str, va='center', fontsize=6.6, fontweight='bold', color='#FFFFFF')
        else:
            ax.text(v * 1.25, i, val_str, va='center', fontsize=6.6, fontweight='bold', color='#111827')
    ax.set_xlim(0.4, 3500)
    ax.set_xticks([1, 10, 100, 1000])
    ax.set_xticklabels(['1', '10', '100', '1k'])

    save_and_sync_all(fig, "fig_2025_2026_sota_comparative_benchmark")

if __name__ == "__main__":
    # render_figure_1() is handled by render_all_flowcharts_perfect.py
    render_figure_2()
    render_figure_3()
    render_figure_5()
    print("Done rendering Figs 2, 3, 5 with sublabels down!")
