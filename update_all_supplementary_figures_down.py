import os
import re

# Update render_perfect_air_benchmark.py
air_file = "render_perfect_air_benchmark.py"
if os.path.exists(air_file):
    with open(air_file, "r", encoding="utf-8") as f:
        code = f.read()
    
    code = code.replace(
        'ax.set_title("(a) Acoustic Echo Cancellation: AIR Database Tracking", fontsize=FS_TITLE, fontweight=\'bold\', pad=8)',
        'ax.text(0.5, -0.22, "(a) Acoustic Echo Cancellation: AIR Database Tracking", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=FS_TITLE*0.85, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax.set_title("(b) CCAF Step-Size Control Reaction to Room Perturbation", fontsize=FS_TITLE, fontweight=\'bold\', pad=8)',
        'ax.text(0.5, -0.22, "(b) CCAF Step-Size Control Reaction to Room Perturbation", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=FS_TITLE*0.85, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax.set_title("(c) Conformal Coverage under Acoustic Room Dynamics ($W = 500$)", fontsize=FS_TITLE, fontweight=\'bold\', pad=8)',
        'ax.text(0.5, -0.32, "(c) Conformal Coverage under Acoustic Room Dynamics ($W = 500$)", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=FS_TITLE*0.85, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace('plt.subplots_adjust(top=0.94, bottom=0.08, hspace=0.32)', 'plt.subplots_adjust(top=0.96, bottom=0.12, hspace=0.52)')

    # Add all sync folders
    sync_folders = '''    sync_dirs = [
        "Submission_main/figures", "supplementary_main/figures",
        "IEEE Signal processing/Submission_main/figures", "IEEE Signal processing/supplementary_main/figures",
        "IEEE Signal processing/figures", "paper_latex/figures", "results", "supplementary/figures_pdf"
    ]
    for folder in sync_dirs:
        os.makedirs(folder, exist_ok=True)
        out_pdf = os.path.join(folder, "air_database_aec_benchmark.pdf")
        out_png = os.path.join(folder, "air_database_aec_benchmark.png")
        fig.savefig(out_pdf, bbox_inches='tight')
        fig.savefig(out_png, dpi=300, bbox_inches='tight')'''
    
    code = re.sub(r'for folder in \[PAPER_LATEX_DIR, RESULTS_DIR, IEEE_DIR\]:.*?fig\.savefig\(out_png, dpi=300, bbox_inches=\x27tight\x27\)', sync_folders, code, flags=re.DOTALL)

    with open(air_file, "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated render_perfect_air_benchmark.py")

# Update src/experiments/enhance_ecg_plot.py
ecg_file = "src/experiments/enhance_ecg_plot.py"
if os.path.exists(ecg_file):
    with open(ecg_file, "r", encoding="utf-8") as f:
        code = f.read()

    code = code.replace(
        'ax0.set_title("(a) Macro View: MIT-BIH Record 118 with Calibrated Electrode Motion (EM) Noise", fontsize=11, fontweight=\'bold\', loc=\'left\')',
        'ax0.text(0.5, -0.24, "(a) Macro View: MIT-BIH Record 118 with Calibrated Electrode Motion (EM) Noise", transform=ax0.transAxes, ha=\'center\', va=\'top\', fontsize=10.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax1.set_title("(b) Morphological Detail: QRS Peak Preservation & Distribution-Free Confidence Envelope", fontsize=11, fontweight=\'bold\', loc=\'left\')',
        'ax1.text(0.5, -0.24, "(b) Morphological Detail: QRS Peak Preservation & Distribution-Free Confidence Envelope", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=10.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(c) Denoising Error Residual (Lower is Better)", fontsize=11, fontweight=\'bold\', loc=\'left\')',
        'ax2.text(0.5, -0.24, "(c) Denoising Error Residual (Lower is Better)", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=10.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title(f"(d) Finite-Sample Empirical Coverage Calibration (Sliding Window W = 250, Empirical = {cov_pct:.1f}%)", fontsize=11, fontweight=\'bold\', loc=\'left\')',
        'ax3.text(0.5, -0.32, f"(d) Finite-Sample Empirical Coverage Calibration (Sliding Window W = 250, Empirical = {cov_pct:.1f}%)", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=10.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace('hspace=0.32', 'hspace=0.52')

    sync_ecg = '''    sync_dirs = [
        "Submission_main/figures", "supplementary_main/figures",
        "IEEE Signal processing/Submission_main/figures", "IEEE Signal processing/supplementary_main/figures",
        "IEEE Signal processing/figures", "paper_latex/figures", "results", "supplementary/figures_pdf"
    ]
    for d in sync_dirs:
        os.makedirs(d, exist_ok=True)
        plt.savefig(os.path.join(d, "s7_ecg_validation.pdf"), bbox_inches='tight')
        plt.savefig(os.path.join(d, "s7_ecg_validation.png"), dpi=300, bbox_inches='tight')
    print("  [SAVED ALL] s7_ecg_validation to all sync directories.")'''

    code = re.sub(r'plt\.savefig\(out_path, dpi=300, bbox_inches=\x27tight\x27\).*?plt\.savefig\(os\.path\.abspath\(\"paper_latex/figures/s7_ecg_validation\.png\"\), dpi=300, bbox_inches=\x27tight\x27\)', sync_ecg, code, flags=re.DOTALL)

    with open(ecg_file, "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated src/experiments/enhance_ecg_plot.py")

# Update render_enlarged_supplementary_figures.py
supp_file = "render_enlarged_supplementary_figures.py"
if os.path.exists(supp_file):
    with open(supp_file, "r", encoding="utf-8") as f:
        code = f.read()

    # Fig 2: Acoustic RIR
    code = code.replace(
        'ax1.set_title("(a) Binaural RIR vs. Tap Weights", fontsize=16.5, fontweight=\'bold\')',
        'ax1.text(0.5, -0.28, "(a) Binaural RIR vs. Tap Weights", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=15.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(b) Schroeder Energy Decay Profile", fontsize=16.5, fontweight=\'bold\')',
        'ax2.text(0.5, -0.28, "(b) Schroeder Energy Decay Profile", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=15.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title("(c) Dynamic Quantile Envelopes & Tracking", fontsize=16.5, fontweight=\'bold\')',
        'ax3.text(0.5, -0.28, "(c) Dynamic Quantile Envelopes & Tracking", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=15.5, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 4: EEG Tracking
    code = code.replace(
        'axes[0].set_title(\'(a) Clinical Signal Contamination: Ocular Saccade & Myogenic EMG Burst\', fontsize=16.5, fontweight=\'bold\')',
        'axes[0].text(0.5, -0.22, \'(a) Clinical Signal Contamination: Ocular Saccade & Myogenic EMG Burst\', transform=axes[0].transAxes, ha=\'center\', va=\'top\', fontsize=15.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'axes[1].set_title(\'(b) Real-Time Denoising Trajectory & Distortion Suppression\', fontsize=16.5, fontweight=\'bold\')',
        'axes[1].text(0.5, -0.22, \'(b) Real-Time Denoising Trajectory & Distortion Suppression\', transform=axes[1].transAxes, ha=\'center\', va=\'top\', fontsize=15.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'axes[2].set_title(f\'(c) Distribution-Free Uncertainty Quantification (Empirical Coverage = {cov_ex:.1f}%, Target = 90%)\', fontsize=16.5, fontweight=\'bold\')',
        'axes[2].text(0.5, -0.32, f\'(c) Distribution-Free Uncertainty Quantification (Empirical Coverage = {cov_ex:.1f}%, Target = 90%)\', transform=axes[2].transAxes, ha=\'center\', va=\'top\', fontsize=15.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 7: Metaheuristic
    code = code.replace(
        'axes[0].set_title("(a) Performance Metrics", fontweight=\'bold\', fontsize=15.0)',
        'axes[0].text(0.5, -0.28, "(a) Performance Metrics", transform=axes[0].transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'axes[1].set_title("(b) UQ Frontier", fontweight=\'bold\', fontsize=15.0)',
        'axes[1].text(0.5, -0.28, "(b) UQ Frontier", transform=axes[1].transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'axes[2].set_title("(c) Embedded Latency", fontweight=\'bold\', fontsize=15.0)',
        'axes[2].text(0.5, -0.28, "(c) Embedded Latency", transform=axes[2].transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 9: Phase Portrait
    code = code.replace(
        'ax1.set_title(r"(a) Phase Portrait", fontsize=15.0, fontweight=\'bold\')',
        'ax1.text(0.5, -0.28, r"(a) Phase Portrait", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(b) Scoring Boundary", fontsize=15.0, fontweight=\'bold\')',
        'ax2.text(0.5, -0.28, "(b) Scoring Boundary", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title("(c) Residence Density", fontsize=15.0, fontweight=\'bold\')',
        'ax3.text(0.5, -0.28, "(c) Residence Density", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 10: Calibration
    code = code.replace(
        'ax1.set_title("(a) Reliability Curves", fontsize=15.0, fontweight=\'bold\')',
        'ax1.text(0.5, -0.28, "(a) Reliability Curves", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title(f"(b) Local Stability ($W={W_local}$)", fontsize=15.0, fontweight=\'bold\')',
        'ax2.text(0.5, -0.28, f"(b) Local Stability ($W={W_local}$)", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title("(c) Sharpness Frontier", fontsize=15.0, fontweight=\'bold\')',
        'ax3.text(0.5, -0.28, "(c) Sharpness Frontier", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 11: Nomogram
    code = code.replace(
        'ax1.set_title("(a) False-Alarm Map", fontsize=15.0, fontweight=\'bold\')',
        'ax1.text(0.5, -0.28, "(a) False-Alarm Map", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(b) Recovery Delay Map", fontsize=15.0, fontweight=\'bold\')',
        'ax2.text(0.5, -0.28, "(b) Recovery Delay Map", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title("(c) Design Corridor", fontsize=15.0, fontweight=\'bold\')',
        'ax3.text(0.5, -0.28, "(c) Design Corridor", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 12: Ablations
    code = code.replace(
        'ax1.set_title("(a) Sensitivity to Rate $\\gamma$", fontsize=15.0, fontweight=\'bold\', pad=8)',
        'ax1.text(0.5, -0.28, "(a) Sensitivity to Rate $\\gamma$", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(b) Sensitivity to Exponent $p$", fontsize=15.0, fontweight=\'bold\', pad=8)',
        'ax2.text(0.5, -0.28, "(b) Sensitivity to Exponent $p$", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=14.0, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 14: Complexity
    code = code.replace(
        'ax1.set_title("(a) Arithmetic Complexity", fontsize=14.5, fontweight=\'bold\')',
        'ax1.text(0.5, -0.28, "(a) Arithmetic Complexity", transform=ax1.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax2.set_title("(b) Latency Headroom", fontsize=14.5, fontweight=\'bold\')',
        'ax2.text(0.5, -0.28, "(b) Latency Headroom", transform=ax2.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax3.set_title("(c) Pareto Frontier", fontsize=14.5, fontweight=\'bold\')',
        'ax3.text(0.5, -0.28, "(c) Pareto Frontier", transform=ax3.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )

    # Fig 15: Comparative
    code = code.replace(
        'ax.set_title("(a) Steady-State EMSE vs. SNR", fontsize=14.5, fontweight=\'bold\', pad=6)',
        'ax.text(0.5, -0.28, "(a) Steady-State EMSE vs. SNR", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax.set_title("(b) Recovery Delay vs. SNR", fontsize=14.5, fontweight=\'bold\', pad=6)',
        'ax.text(0.5, -0.28, "(b) Recovery Delay vs. SNR", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax.set_title("(c) Robustness to Outliers", fontsize=14.5, fontweight=\'bold\', pad=6)',
        'ax.text(0.5, -0.28, "(c) Robustness to Outliers", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )
    code = code.replace(
        'ax.set_title("(d) Winkler Sharpness Score", fontsize=14.5, fontweight=\'bold\', pad=6)',
        'ax.text(0.5, -0.28, "(d) Winkler Sharpness Score", transform=ax.transAxes, ha=\'center\', va=\'top\', fontsize=13.5, fontweight=\'bold\', color=\'black\')'
    )

    with open(supp_file, "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated render_enlarged_supplementary_figures.py")

