import os
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Liberation Sans', 'sans-serif']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['mathtext.fontset'] = 'cm'

RESULTS_JSON = "results/comprehensive_eeg_benchmark_results.json"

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

def render_figure_4_eeg_sweep():
    print("Generating Figure 4: EEG Benchmark Sweep with SUBTITLES DOWN...")
    with open(RESULTS_JSON, 'r', encoding='utf-8') as f:
        data = json.load(f)

    metrics_by_snr = data["metrics_by_snr"]
    overall_summary = data["overall_summary"]
    snr_grid = [-10, -8, -6, -4, -2, 0, 2, 4, 6, 8, 10]

    alg_names = [
        "NLMS (fast, mu=0.50)",
        "NLMS (slow, mu=0.08)",
        "Kwong VSS-LMS",
        "Benesty NP-VSS",
        "Convex Combination",
        "MCC-NLMS",
        "RLS (lambda=0.995)",
        "DWT-ANC (BayesShrink)",
        "FastICA-ANC",
        "SPBOA-WANMS (2023)",
        "PSOA-WANMS (2023)",
        "1D-CNN (Yang)",
        "Proposed CCAF-DB",
        "Proposed CW-AF"
    ]

    legend_names = {
        "NLMS (fast, mu=0.50)": "NLMS (fast, $\mu=0.50$)",
        "NLMS (slow, mu=0.08)": "NLMS (slow, $\mu=0.08$)",
        "Kwong VSS-LMS": "Kwong VSS-LMS",
        "Benesty NP-VSS": "Benesty NP-VSS",
        "Convex Combination": "Convex Combination",
        "MCC-NLMS": "MCC-NLMS",
        "RLS (lambda=0.995)": "RLS ($\lambda=0.995$)",
        "DWT-ANC (BayesShrink)": "DWT-ANC (BayesShrink)",
        "FastICA-ANC": "FastICA-ANC",
        "SPBOA-WANMS (2023)": "SPBOA-WANMS (2023)",
        "PSOA-WANMS (2023)": "PSOA-WANMS (2023)",
        "1D-CNN (Yang)": "1D-CNN (Yang 2021)",
        "Proposed CCAF-DB": "Proposed CCAF-DB (Ours)",
        "Proposed CW-AF": "Proposed CW-AF (Ours)"
    }

    display_names = {
        "NLMS (fast, mu=0.50)": "NLMS (fast)",
        "NLMS (slow, mu=0.08)": "NLMS (slow)",
        "Kwong VSS-LMS": "Kwong VSS",
        "Benesty NP-VSS": "Benesty NP-VSS",
        "Convex Combination": "Convex Comb.",
        "MCC-NLMS": "MCC-NLMS",
        "RLS (lambda=0.995)": "RLS",
        "DWT-ANC (BayesShrink)": "DWT-ANC",
        "FastICA-ANC": "FastICA-ANC",
        "SPBOA-WANMS (2023)": "SPBOA-WANMS",
        "PSOA-WANMS (2023)": "PSOA-WANMS",
        "1D-CNN (Yang)": "1D-CNN",
        "Proposed CCAF-DB": "CCAF-DB (Ours)",
        "Proposed CW-AF": "CW-AF (Ours)"
    }

    color_map = {
        "NLMS (fast, mu=0.50)": "#94a3b8",
        "NLMS (slow, mu=0.08)": "#64748b",
        "Kwong VSS-LMS": "#fdba74",
        "Benesty NP-VSS": "#f97316",
        "Convex Combination": "#c2410c",
        "MCC-NLMS": "#a855f7",
        "RLS (lambda=0.995)": "#06b6d4",
        "DWT-ANC (BayesShrink)": "#14b8a6",
        "FastICA-ANC": "#eab308",
        "SPBOA-WANMS (2023)": "#dc2626",
        "PSOA-WANMS (2023)": "#b91c1c",
        "1D-CNN (Yang)": "#475569",
        "Proposed CCAF-DB": "#0284c7",
        "Proposed CW-AF": "#16a34a"
    }

    marker_map = {
        "NLMS (fast, mu=0.50)": "x",
        "NLMS (slow, mu=0.08)": "+",
        "Kwong VSS-LMS": "v",
        "Benesty NP-VSS": "^",
        "Convex Combination": "<",
        "MCC-NLMS": "h",
        "RLS (lambda=0.995)": "d",
        "DWT-ANC (BayesShrink)": "1",
        "FastICA-ANC": "p",
        "SPBOA-WANMS (2023)": "D",
        "PSOA-WANMS (2023)": "s",
        "1D-CNN (Yang)": "o",
        "Proposed CCAF-DB": "o",
        "Proposed CW-AF": "*"
    }

    linestyle_map = {
        "NLMS (fast, mu=0.50)": ":",
        "NLMS (slow, mu=0.08)": ":",
        "Kwong VSS-LMS": "--",
        "Benesty NP-VSS": "--",
        "Convex Combination": "--",
        "MCC-NLMS": "-.",
        "RLS (lambda=0.995)": "-.",
        "DWT-ANC (BayesShrink)": ":",
        "FastICA-ANC": "-.",
        "SPBOA-WANMS (2023)": "-",
        "PSOA-WANMS (2023)": "-",
        "1D-CNN (Yang)": "--",
        "Proposed CCAF-DB": "-",
        "Proposed CW-AF": "-"
    }

    fig = plt.figure(figsize=(15.2, 8.8))
    FS_TITLE = 11.5
    FS_AXLABEL = 10.5
    FS_TICK = 9.5
    FS_LEGEND = 9.2
    FS_BAR = 9.0

    gs_left = fig.add_gridspec(2, 2, left=0.055, right=0.51, wspace=0.28, hspace=0.48, top=0.88, bottom=0.10)
    gs_right = fig.add_gridspec(2, 1, left=0.68, right=0.98, hspace=0.48, top=0.88, bottom=0.10)

    # Panel (a): SNR Improvement
    ax_a = fig.add_subplot(gs_left[0, 0])
    for alg in alg_names:
        y_vals = [np.mean(metrics_by_snr[str(s)][alg]["snr_imp"]) for s in snr_grid]
        is_prop = ("Proposed" in alg or "CCAF" in alg)
        lw = 2.6 if is_prop else 1.7
        ms = 6.5 if is_prop else 5.0
        zo = 6 if is_prop else 3
        ax_a.plot(snr_grid, y_vals, marker=marker_map[alg], linestyle=linestyle_map[alg],
                  label=legend_names[alg], color=color_map[alg], linewidth=lw, markersize=ms, zorder=zo)
    ax_a.set_xlabel("Input SNR (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_a.set_ylabel(r"$\Delta\mathrm{SNR}$ Gain (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_a.text(0.5, -0.28, "(a) SNR Improvement vs. Input SNR", transform=ax_a.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_a.tick_params(labelsize=FS_TICK)
    ax_a.grid(True, linestyle='--', alpha=0.5)

    # Panel (b): Temporal RRMSE
    ax_b = fig.add_subplot(gs_left[0, 1])
    for alg in alg_names:
        y_vals = [np.mean(metrics_by_snr[str(s)][alg]["rrmse_t"]) for s in snr_grid]
        is_prop = ("Proposed" in alg or "CCAF" in alg)
        lw = 2.6 if is_prop else 1.7
        ms = 6.5 if is_prop else 5.0
        zo = 6 if is_prop else 3
        ax_b.plot(snr_grid, y_vals, marker=marker_map[alg], linestyle=linestyle_map[alg],
                  color=color_map[alg], linewidth=lw, markersize=ms, zorder=zo)
    ax_b.set_xlabel("Input SNR (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_b.set_ylabel("Temporal RRMSE", fontsize=FS_AXLABEL, fontweight='bold')
    ax_b.text(0.5, -0.28, "(b) Temporal RRMSE (Lower is Better)", transform=ax_b.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_b.set_ylim(0.05, 2.95)
    ax_b.tick_params(labelsize=FS_TICK)
    ax_b.grid(True, linestyle='--', alpha=0.5)

    # Panel (c): Spectral RRMSE
    ax_c = fig.add_subplot(gs_right[0, 0])
    for alg in alg_names:
        y_vals = [np.mean(metrics_by_snr[str(s)][alg]["rrmse_s"]) for s in snr_grid]
        is_prop = ("Proposed" in alg or "CCAF" in alg)
        lw = 2.6 if is_prop else 1.7
        ms = 6.5 if is_prop else 5.0
        zo = 6 if is_prop else 3
        ax_c.plot(snr_grid, y_vals, marker=marker_map[alg], linestyle=linestyle_map[alg],
                  color=color_map[alg], linewidth=lw, markersize=ms, zorder=zo)
    ax_c.set_xlabel("Input SNR (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_c.set_ylabel("Spectral RRMSE", fontsize=FS_AXLABEL, fontweight='bold')
    ax_c.text(0.5, -0.28, "(c) Spectral RRMSE (Lower is Better)", transform=ax_c.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_c.tick_params(labelsize=FS_TICK)
    ax_c.grid(True, linestyle='--', alpha=0.5)

    # Panel (d): Pearson Correlation
    ax_d = fig.add_subplot(gs_left[1, 0])
    for alg in alg_names:
        y_vals = [np.mean(metrics_by_snr[str(s)][alg]["corr"]) for s in snr_grid]
        is_prop = ("Proposed" in alg or "CCAF" in alg)
        lw = 2.6 if is_prop else 1.7
        ms = 6.5 if is_prop else 5.0
        zo = 6 if is_prop else 3
        ax_d.plot(snr_grid, y_vals, marker=marker_map[alg], linestyle=linestyle_map[alg],
                  color=color_map[alg], linewidth=lw, markersize=ms, zorder=zo)
    ax_d.set_xlabel("Input SNR (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_d.set_ylabel(r"Correlation ($\rho$)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_d.text(0.5, -0.28, r"(d) Pearson Correlation $\rho$ (Higher is Better)", transform=ax_d.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_d.tick_params(labelsize=FS_TICK)
    ax_d.grid(True, linestyle='--', alpha=0.5)

    # Panel (e): Conformal Coverage Calibration
    ax_e = fig.add_subplot(gs_left[1, 1])
    for alg in alg_names:
        y_vals = [np.mean(metrics_by_snr[str(s)][alg]["coverage"]) * 100.0 for s in snr_grid]
        is_prop = ("Proposed" in alg or "CCAF" in alg)
        lw = 2.6 if is_prop else 1.7
        ms = 6.5 if is_prop else 5.0
        zo = 6 if is_prop else 3
        ax_e.plot(snr_grid, y_vals, marker=marker_map[alg], linestyle=linestyle_map[alg],
                  color=color_map[alg], linewidth=lw, markersize=ms, zorder=zo)
    ax_e.axhline(90.0, color='crimson', linestyle=':', linewidth=2.4, label='Nominal 90% Target', zorder=8)
    ax_e.set_xlabel("Input SNR (dB)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_e.set_ylabel("Empirical Coverage (%)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_e.text(0.5, -0.28, "(e) Conformal Coverage Calibration", transform=ax_e.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_e.set_ylim(84.0, 101.0)
    ax_e.set_yticks(np.arange(84, 102, 2))
    ax_e.tick_params(labelsize=FS_TICK)
    ax_e.grid(True, linestyle='--', alpha=0.5)

    # Panel (f): Per-Sample Execution Latency
    ax_f = fig.add_subplot(gs_right[1, 0])
    runtimes = [overall_summary[alg]["mean_runtime_us"] for alg in alg_names]
    y_pos = np.arange(len(alg_names))
    bar_colors = [color_map[alg] for alg in alg_names]
    bars = ax_f.barh(y_pos, [r - 0.01 for r in runtimes], left=0.01,
                     color=bar_colors, alpha=0.88, edgecolor='black', linewidth=0.8)
    ax_f.set_yticks(y_pos)
    ax_f.set_yticklabels([display_names[a] for a in alg_names], fontsize=FS_BAR, fontweight='bold')
    ax_f.set_xscale('log')
    ax_f.set_xlim(0.01, 80000)
    ax_f.set_xlabel(r"Latency ($\mu$s / sample, Log)", fontsize=FS_AXLABEL, fontweight='bold')
    ax_f.text(0.5, -0.28, r"(f) Per-Sample Execution Latency ($\mu$s)", transform=ax_f.transAxes, ha='center', va='top', fontsize=FS_TITLE, fontweight='bold', color='black')
    ax_f.tick_params(labelsize=FS_TICK)
    ax_f.grid(True, linestyle='--', alpha=0.5, which='both')

    for bar in bars:
        val = bar.get_width() + 0.01
        y = bar.get_y() + bar.get_height() / 2
        if val < 0.1:
            txt = f"{val*1000:.0f} ns"
            x_pos = 0.035
        elif val < 1000:
            txt = f"{val:.1f} $\\mu$s"
            x_pos = 10 ** (np.log10(val) + 0.16)
        else:
            txt = f"{val/1000:.2f} ms"
            x_pos = 10 ** (np.log10(val) + 0.16)
        ax_f.text(x_pos, y, txt, va='center', ha='left', fontsize=FS_BAR - 0.5, color='black', fontweight='bold')

    # Legend across top
    handles, labels = ax_a.get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper center', bbox_to_anchor=(0.5, 0.985),
               ncol=7, frameon=True, fontsize=FS_LEGEND, fancybox=True, edgecolor='#cccccc')

    print("Saving Figure 4 across all targets...")
    for folder in TARGET_DIRS:
        out_pdf = os.path.join(folder, "fig_eeg_comprehensive_snr_sweep.pdf")
        fig.savefig(out_pdf, bbox_inches='tight')
    for folder in TARGET_PNG_DIRS:
        out_png = os.path.join(folder, "fig_eeg_comprehensive_snr_sweep.png")
        fig.savefig(out_png, dpi=300, bbox_inches='tight')
    plt.close(fig)
    print("Figure 4 updated successfully!")

if __name__ == '__main__':
    render_figure_4_eeg_sweep()
